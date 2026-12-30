---
title: sbsh · Persistent terminal sessions, defined in YAML
description: Define reproducible shell environments in YAML with sbsh. Start a persistent terminal, disconnect, and reattach or share the same shell on Linux, macOS, or FreeBSD.
template: home.html
---

<section class="landing-hero" aria-labelledby="landing-title">
  <div class="landing-width hero-grid">
    <div class="hero-copy">
      <p class="landing-label"><span class="label-line"></span> Terminal-as-Code</p>
      <h1 id="landing-title" tabindex="-1">The terminal<br> keeps <em>running.</em></h1>
      <p class="hero-lead">Define your shell in YAML. Disconnect mid-command, reconnect to the same terminal, or attach a second client to work together.</p>
      <div class="hero-install">
        <div class="install-line">
          <span class="install-prompt" aria-hidden="true">$</span>
          <code id="hero-installer">curl -fsSL https://sbsh.io/install.sh | bash</code>
          <button type="button" data-sbsh-copy="#hero-installer" data-install-location="hero" aria-label="Copy installation command" hidden>Copy</button>
        </div>
        <p class="platforms">Linux · macOS · FreeBSD <span>amd64 / arm64</span></p>
        <p class="requirements">Bash, curl and a writable install directory or sudo. <a href="install/prerequisites/">Requirements</a></p>
      </div>
      <div class="landing-actions">
        <a class="landing-button primary-button" href="getting-started/" data-sbsh-docs="hero">Read the docs <span aria-hidden="true">→</span></a>
        <a class="landing-button secondary-button" href="https://github.com/eminwux/sbsh" target="_blank" rel="noopener noreferrer" aria-label="Star sbsh on GitHub, opens in a new tab" data-sbsh-star>
          <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="m12 2.5 2.9 6 6.6.9-4.8 4.7 1.2 6.5-5.9-3.1-5.9 3.1 1.2-6.5-4.8-4.7 6.6-.9z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>
          Star on GitHub
        </a>
      </div>
    </div>
    <figure class="signal-panel" aria-labelledby="demo-title" data-demo data-client-a="true" data-client-b="false">
      <div class="panel-heading">
        <span class="panel-rivet" aria-hidden="true"></span>
        <figcaption id="demo-title">Terminal signal panel</figcaption>
        <span class="panel-live"><i aria-hidden="true"></i> PTY live</span>
        <span class="panel-rivet" aria-hidden="true"></span>
      </div>
      <div class="panel-diagram">
        <svg class="track-diagram" viewBox="0 0 560 218" aria-hidden="true">
          <defs>
            <pattern id="signal-grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#293538" stroke-width="1"/></pattern>
          </defs>
          <rect width="560" height="218" fill="url(#signal-grid)"/>
          <path class="rail-end" d="M27 101v26m506-26v26"/>
          <path class="main-rail-underlay" d="M34 114h492"/>
          <path class="main-rail" d="M34 114h492"/>
          <path class="rail-ties" d="M52 105h453"/>
          <path class="rail-ties" d="M52 123h453"/>
          <path class="branch-underlay" d="M91 114h66l55-55h77m-6 55h46l55 55h85"/>
          <path class="rail-a" d="M91 114h66l55-55h77"/>
          <path class="rail-b" d="M283 114h46l55 55h85"/>
          <g class="rail-junction"><circle cx="157" cy="114" r="5"/><circle cx="329" cy="114" r="5"/></g>
          <g class="signal-a"><circle cx="289" cy="59" r="9"/><circle cx="289" cy="59" r="3"/></g>
          <g class="signal-b"><circle cx="469" cy="169" r="9"/><circle cx="469" cy="169" r="3"/></g>
          <circle class="track-lamp" cx="504" cy="114" r="5"/>
        </svg>
        <div class="diagram-label diagram-terminal"><strong>signal-yard</strong><span>TERMINAL PROCESS</span></div>
        <div class="diagram-label diagram-client-a"><strong>CLIENT A</strong><span data-status-a>Attached</span></div>
        <div class="diagram-label diagram-client-b"><strong>CLIENT B</strong><span data-status-b>Standby</span></div>
      </div>
      <div class="panel-console">
        <div class="console-heading"><span data-demo-view>Client A · local shell</span><span>SIMULATION</span></div>
        <pre><code data-demo-output>$ sbsh --terminal-name signal-yard
To detach, press ^] twice
(sbsh-8c42fa19) demo@host:~$</code></pre>
      </div>
      <div class="panel-controls" data-demo-controls hidden>
        <div class="panel-steps" role="group" aria-label="Terminal lifecycle">
          <button type="button" data-demo-step="0" data-sbsh-demo="start" aria-pressed="true">Start</button>
          <button type="button" data-demo-step="1" data-sbsh-demo="run" aria-pressed="false">Run</button>
          <button type="button" data-demo-step="2" data-sbsh-demo="detach" aria-pressed="false">Detach</button>
          <button type="button" data-demo-step="3" data-sbsh-demo="continue" aria-pressed="false">Keep running</button>
          <button type="button" data-demo-step="4" data-sbsh-demo="reattach" aria-pressed="false">Reattach</button>
          <button type="button" data-demo-step="5" data-sbsh-demo="multi_attach" aria-pressed="false">Share</button>
        </div>
        <div class="panel-playback" role="group" aria-label="Demo playback">
          <button type="button" data-demo-play>Pause</button>
          <button type="button" data-demo-replay data-sbsh-demo="replay">Replay <span aria-hidden="true">↻</span></button>
        </div>
      </div>
      <div class="panel-plate">
        <p data-demo-caption>Clients can leave or join while the terminal keeps running.</p>
        <a href="https://eminwux.com" rel="author" data-sbsh-author="hero">built by @eminwux</a>
      </div>
      <p class="landing-visually-hidden" data-demo-announcement role="status"></p>
    </figure>
  </div>
</section>

<div class="landing-content">
  <section class="landing-width landing-section intro-section" id="how-it-works" aria-labelledby="what-is-sbsh">
    <div class="section-intro">
      <p class="landing-label"><span class="label-line"></span> How it works</p>
      <h2 id="what-is-sbsh">One terminal. Many ways back in.</h2>
      <p>sbsh makes a shell environment something you can keep in Git and run on demand. If you already use SSH, Bash, tmux or GNU Screen, the idea is familiar. The shell keeps its own lifetime, and you connect to it when you need it.</p>
    </div>
    <div class="lifecycle-line">
      <div>
        <h3>Profile</h3>
        <p>A <a href="concepts/profiles/">YAML profile</a> declares what starts, where it starts, and which environment and hooks it uses.</p>
      </div>
      <div>
        <h3>Terminal</h3>
        <p>The <a href="concepts/terminals/">terminal process</a> owns the pseudo-terminal (PTY) and runs your shell or command on the host.</p>
      </div>
      <div>
        <h3>Client</h3>
        <p>A <a href="concepts/client/">client</a> carries input and output. Zero, one, or several clients can be connected to a running terminal.</p>
      </div>
    </div>
  </section>
  <section class="landing-width landing-section profile-section" id="profiles" aria-labelledby="define-terminal">
    <div class="section-intro">
      <p class="landing-label"><span class="label-line"></span> Declarative profiles</p>
      <h2 id="define-terminal">Put your shell in version control.</h2>
      <p>Define your terminal in YAML. Choose the startup command, working directory and environment. Give each profile a prompt you can recognize at a glance.</p>
      <p>Save a profile under <code>~/.sbsh/profiles.d/</code> and make sure its working directory exists. <code>onInit</code> and <code>postAttach</code> send commands into the live terminal at startup and on attach, respectively.</p>
      <p><a href="tutorials/create-your-first-profile/">Create your first profile →</a></p>
    </div>
    <div class="profile-board" data-profiles>
      <div class="profile-selector" role="group" aria-label="Example environments" data-profile-controls hidden>
        <button type="button" data-profile-choice="dev" aria-controls="profile-dev" aria-pressed="true">Development</button>
        <button type="button" data-profile-choice="staging" aria-controls="profile-staging" aria-pressed="false">Staging</button>
        <button type="button" data-profile-choice="prod" aria-controls="profile-prod" aria-pressed="false">Production</button>
      </div>
      <div class="profile-example" id="profile-dev" data-profile="dev">
        <div class="example-file">dev.yaml</div>
        <pre><code><span>apiVersion:</span> sbsh/v1beta1
<span>kind:</span> TerminalProfile
<span>metadata:</span>
  <span>name:</span> dev
<span>spec:</span>
  <span>shell:</span>
    <span>cwd:</span> ~/work/dev
    <span>cmd:</span> /bin/bash
    <span>cmdArgs:</span> [--noprofile, --norc]
    <span>env:</span>
      <span>APP_ENV:</span> dev
    <span>prompt:</span> '"[dev] \w\$ "'
  <span>stages:</span>
    <span>onInit:</span>
      - <span>script:</span> echo "Development shell"</code></pre>
        <div class="example-result"><pre><code>$ sbsh -p dev
[dev] ~/work/dev$ echo "Development shell"
Development shell
[dev] ~/work/dev$</code></pre></div>
      </div>
      <div class="profile-example" id="profile-staging" data-profile="staging" hidden>
        <div class="example-file">staging.yaml</div>
        <pre><code><span>apiVersion:</span> sbsh/v1beta1
<span>kind:</span> TerminalProfile
<span>metadata:</span>
  <span>name:</span> staging
<span>spec:</span>
  <span>shell:</span>
    <span>cwd:</span> ~/work/staging
    <span>cmd:</span> /bin/bash
    <span>cmdArgs:</span> [--noprofile, --norc]
    <span>env:</span>
      <span>APP_ENV:</span> staging
    <span>prompt:</span> '"[staging] \w\$ "'
  <span>stages:</span>
    <span>postAttach:</span>
      - <span>script:</span> echo "Check staging context"</code></pre>
        <div class="example-result"><pre><code>$ sbsh -p staging
[staging] ~/work/staging$ echo "Check staging context"
Check staging context
[staging] ~/work/staging$</code></pre></div>
      </div>
      <div class="profile-example" id="profile-prod" data-profile="prod" hidden>
        <div class="example-file">production.yaml</div>
        <pre><code><span>apiVersion:</span> sbsh/v1beta1
<span>kind:</span> TerminalProfile
<span>metadata:</span>
  <span>name:</span> prod
<span>spec:</span>
  <span>shell:</span>
    <span>cwd:</span> ~/work/prod
    <span>cmd:</span> /bin/bash
    <span>cmdArgs:</span> [--noprofile, --norc, -i]
    <span>env:</span>
      <span>APP_ENV:</span> production
    <span>prompt:</span> '"[prod] \w\$ "'
  <span>stages:</span>
    <span>onInit:</span>
      - <span>script:</span> echo "Production context"</code></pre>
        <div class="example-result"><pre><code>$ sbsh -p prod
[prod] ~/work/prod$ echo "Production context"
Production context
[prod] ~/work/prod$</code></pre></div>
      </div>
    </div>
  </section>
  <section class="landing-band" aria-labelledby="persistence">
    <div class="landing-width landing-section persistence-grid">
      <div class="section-intro">
        <p class="landing-label"><span class="label-line"></span> Persistence &amp; multi-attach</p>
        <h2 id="persistence">Leave the session. Come back to the work.</h2>
        <p>Press <kbd>Ctrl</kbd>+<kbd>]</kbd> twice to detach. If your SSH connection drops, log back into the terminal host, find the session and attach again. The live shell and its foreground command can keep running as long as the host and terminal process stay up.</p>
        <p><a href="concepts/terminals/">Read about terminal lifecycle →</a></p>
      </div>
      <div class="sharing-example">
        <div class="example-file"><span class="small-lamp" aria-hidden="true"></span> Same host · same terminal</div>
        <pre><code><span># Client A reconnects.</span>
sb get terminals
sb attach signal-yard&#10;
<span># Client B joins from another shell.</span>
sb attach signal-yard</code></pre>
        <div class="sharing-copy">
          <h3>Share a running terminal</h3>
          <p>Attach twice to pair or debug together. Both clients see the same output and can type into the shell. Access depends on the host’s Unix socket and filesystem permissions. Coordinate who types, since input goes to the same PTY.</p>
          <p><a href="concepts/multi-attach/">Read the multi-attach guide →</a></p>
        </div>
      </div>
    </div>
  </section>
  <section class="landing-width landing-section workflows-section" aria-labelledby="workflows">
    <div class="section-intro">
      <p class="landing-label"><span class="label-line"></span> Workflows</p>
      <h2 id="workflows">Put it to work.</h2>
      <p>Start with the shell you already use. Give recurring work a profile or a terminal you can come back to.</p>
    </div>
    <ul class="workflow-list">
      <li><a href="guides/profiles/#4-terraform-prd-terraform-production-workspace"><strong>Terraform</strong><span>Set workspace variables and prepare the working directory.</span><b aria-hidden="true">→</b></a></li>
      <li><a href="guides/profiles/#3-k8s-default-kubernetes-development-terminal"><strong>Kubernetes</strong><span>Give cluster administration its own context and prompt.</span><b aria-hidden="true">→</b></a></li>
      <li><a href="architecture/process-model/"><strong>SSH &amp; jump hosts</strong><span>Run sbsh on the host you return to after an SSH disconnect.</span><b aria-hidden="true">→</b></a></li>
      <li><a href="concepts/terminals/"><strong>Long-running commands</strong><span>Leave a build or log tail running while you step away.</span><b aria-hidden="true">→</b></a></li>
      <li><a href="tutorials/share-a-terminal/"><strong>Pair programming</strong><span>Open two clients on the same permitted terminal.</span><b aria-hidden="true">→</b></a></li>
      <li><a href="tutorials/create-your-first-profile/"><strong>Development</strong><span>Check in the startup routine and reuse it across checkouts.</span><b aria-hidden="true">→</b></a></li>
      <li><a href="guides/cicd/"><strong>Automation &amp; CI/CD</strong><span>Use profiles and the CLI in scripted terminal workflows.</span><b aria-hidden="true">→</b></a></li>
      <li><a href="concepts/multi-attach/#output-flow-control"><strong>AI coding agents</strong><span>Run a terminal-based agent as a command and observe its terminal output.</span><b aria-hidden="true">→</b></a></li>
    </ul>
  </section>
  <section class="landing-width landing-section details-grid" aria-label="How sbsh fits your toolchain">
    <div class="section-intro">
      <p class="landing-label"><span class="label-line"></span> Terminal tools</p>
      <h2>sbsh, tmux and GNU Screen</h2>
      <p>All three let you detach and return to a session. tmux and GNU Screen are multiplexer choices when you want to organize work in windows or panes. Choose sbsh when you want reusable YAML profiles, per-terminal lifecycle hooks and independently discoverable terminal processes.</p>
      <p><a href="guides/comparison/">Read the comparison guide →</a></p>
    </div>
    <div class="section-intro">
      <p class="landing-label"><span class="label-line"></span> Unix architecture</p>
      <h2>One binary, two commands.</h2>
      <p>The installer puts down one Go executable and a hard link. Use <code>sbsh</code> to launch a terminal and <code>sb</code> to discover, attach to or manage terminals and clients. Each terminal owns its PTY and serves clients over a Unix-domain socket. There’s no central daemon managing every terminal.</p>
      <p><a href="architecture/overview/">Explore the architecture →</a></p>
    </div>
  </section>
</div>

<section class="landing-start" id="quick-start" aria-labelledby="start-title">
  <div class="landing-width landing-section start-grid">
    <div class="section-intro">
      <p class="landing-label"><span class="label-line"></span> Quick start</p>
      <h2 id="start-title">Take it for a run.</h2>
      <p>Install sbsh, start a named terminal, and try detaching before you attach again. Run each command in order, using the detach shortcut before discovery.</p>
    </div>
    <div class="start-console">
      <div class="install-line">
        <span class="install-prompt" aria-hidden="true">$</span>
        <code id="quick-installer">curl -fsSL https://sbsh.io/install.sh | bash</code>
        <button type="button" data-sbsh-copy="#quick-installer" data-install-location="quick_start" aria-label="Copy installation command" hidden>Copy</button>
      </div>
      <div class="start-sequence">
        <pre><code id="quick-sequence">sbsh --terminal-name signal-yard
# Press Ctrl-] twice to detach.
sb get terminals
sb attach signal-yard</code></pre>
        <button type="button" data-sbsh-copy="#quick-sequence" aria-label="Copy terminal commands" hidden>Copy</button>
      </div>
    </div>
    <div class="start-links">
      <a class="landing-button primary-button" href="getting-started/" data-sbsh-docs="quick_start">Read the docs <span aria-hidden="true">→</span></a>
      <a href="install/install-linux/">Installation instructions</a>
      <a href="install/verify/">Release verification</a>
      <a href="getting-started/#manual-installation">Manual installation</a>
    </div>
  </div>
  <p class="landing-visually-hidden" data-copy-status role="status"></p>
</section>
