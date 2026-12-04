// Copyright 2025 Emiliano Spinella (eminwux)
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.
//
// SPDX-License-Identifier: Apache-2.0

package server_test

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"

	"github.com/eminwux/sbsh/pkg/api"
)

// closeSettleWindow is how long the test watches the metadata dir after
// Serve returns for a late write.
const closeSettleWindow = 300 * time.Millisecond

func readMetadataDoc(t *testing.T, dir string) ([]byte, api.TerminalDoc) {
	t.Helper()
	raw, err := os.ReadFile(filepath.Join(dir, "metadata.json"))
	if err != nil {
		t.Fatalf("read metadata.json: %v", err)
	}
	var doc api.TerminalDoc
	if err = json.Unmarshal(raw, &doc); err != nil {
		t.Fatalf("parse metadata.json: %v", err)
	}
	return raw, doc
}

func assertNoMetadataTemps(t *testing.T, dir string) {
	t.Helper()
	entries, err := os.ReadDir(dir)
	if err != nil {
		t.Fatalf("read metadata dir: %v", err)
	}
	for _, e := range entries {
		if strings.HasPrefix(e.Name(), ".meta-") && strings.HasSuffix(e.Name(), ".tmp") {
			t.Errorf("metadata temp file %s present after Serve returned", e.Name())
		}
	}
}

// TestServer_StopWithAttachedClients_NoMetadataWriteAfterServe is the
// regression for #480: Close used to return while the attached clients'
// cleanupClient calls were still rewriting metadata.json, so an embedder
// removing the metadata dir after Serve returned raced those writes.
// Now Serve returns only after every client cleanup has finished, and the
// final document is Exited with no attachers.
func TestServer_StopWithAttachedClients_NoMetadataWriteAfterServe(t *testing.T) {
	ctx, cancel := context.WithTimeout(context.Background(), 30*time.Second)
	defer cancel()

	h := startTestServer(ctx, t)

	attachOverlayClient(ctx, t, h, &api.AttachRequest{ClientID: "first"})
	attachOverlayClient(ctx, t, h, &api.AttachRequest{ClientID: "second"})
	eventually(t, "both clients listed", func() bool { return len(h.srv.Clients()) == 2 })
	eventually(t, "both attachers persisted", func() bool {
		_, doc := readMetadataDoc(t, h.metadataDir)
		return len(doc.Status.Attachers) == 2
	})

	if err := h.srv.Stop(errors.New("stop with clients attached")); err != nil {
		t.Fatalf("Stop: %v", err)
	}
	select {
	case <-h.serveErrCh:
	case <-time.After(10 * time.Second):
		t.Fatal("Serve did not return within 10s of Stop")
	}

	assertNoMetadataTemps(t, h.metadataDir)
	before, doc := readMetadataDoc(t, h.metadataDir)
	if doc.Status.State != api.Exited {
		t.Errorf("final status.state = %v, want %v", doc.Status.State, api.Exited)
	}
	if len(doc.Status.Attachers) != 0 {
		t.Errorf("final status.attachers = %v, want empty", doc.Status.Attachers)
	}

	time.Sleep(closeSettleWindow)

	assertNoMetadataTemps(t, h.metadataDir)
	after, _ := readMetadataDoc(t, h.metadataDir)
	if !bytes.Equal(before, after) {
		t.Errorf("metadata.json changed after Serve returned:\nbefore: %s\nafter: %s", before, after)
	}
}
