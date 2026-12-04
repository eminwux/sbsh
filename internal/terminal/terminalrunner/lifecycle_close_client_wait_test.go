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

package terminalrunner

import (
	"bytes"
	"errors"
	"log/slog"
	"strings"
	"sync"
	"testing"
	"time"

	"github.com/eminwux/sbsh/pkg/api"
)

// logBuffer is a bytes.Buffer safe for the logger and the test to share.
type logBuffer struct {
	mu  sync.Mutex
	buf bytes.Buffer
}

func (b *logBuffer) Write(p []byte) (int, error) {
	b.mu.Lock()
	defer b.mu.Unlock()
	return b.buf.Write(p)
}

func (b *logBuffer) String() string {
	b.mu.Lock()
	defer b.mu.Unlock()
	return b.buf.String()
}

// A client cleanup that never finishes must not hang Close: after
// clientCleanupTimeout it logs a WARN naming the terminal and returns
// normally. See #480.
func TestExecClose_ClientCleanupTimeoutWarnsAndReturns(t *testing.T) {
	prev := clientCleanupTimeout
	clientCleanupTimeout = 50 * time.Millisecond
	t.Cleanup(func() { clientCleanupTimeout = prev })

	sr := newCloseRaceExec(t)
	logs := &logBuffer{}
	sr.logger = slog.New(slog.NewTextHandler(logs, nil))

	// A tracked client whose handleClient goroutine never returns.
	stuck := newDummyClient(0)
	if !sr.trackClient(stuck) {
		t.Fatal("trackClient refused a client before Close")
	}
	t.Cleanup(func() { sr.finishClient(stuck) })

	done := make(chan error, 1)
	go func() { done <- sr.Close(nil) }()
	select {
	case err := <-done:
		if err != nil {
			t.Fatalf("Close returned error: %v", err)
		}
	case <-time.After(5 * time.Second):
		t.Fatal("Close hung on a client cleanup that never finishes")
	}

	var warned bool
	for _, line := range strings.Split(logs.String(), "\n") {
		if strings.Contains(line, "level=WARN") &&
			strings.Contains(line, "client cleanup did not finish") &&
			strings.Contains(line, "id=race-test") {
			warned = true
		}
	}
	if !warned {
		t.Errorf("no WARN naming the terminal id for the cleanup timeout; logs:\n%s", logs.String())
	}
}

// Once Close has torn the clients down, a late attach is refused instead of
// starting a handleClient goroutine that Close no longer waits for.
func TestExecCreateClient_RefusedAfterClose(t *testing.T) {
	sr := newWiredExec(t)
	if err := sr.Close(nil); err != nil {
		t.Fatalf("Close returned error: %v", err)
	}

	id := api.ID("late")
	fd, err := sr.CreateNewClient(&id, false, false)
	if !errors.Is(err, errTerminalClosing) {
		t.Fatalf("CreateNewClient after Close: fd=%d err=%v, want errTerminalClosing", fd, err)
	}
	if _, ok := sr.getClient(id); ok {
		t.Error("late client registered after Close")
	}
}
