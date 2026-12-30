(function () {
  "use strict";

  const root = document.querySelector(".sbsh-landing");
  if (!root) {
    return;
  }

  // Clipboard access can be absent on HTTP or denied by the browser.
  async function copyCommand(button) {
    const code = document.getElementById(button.dataset.sbshCopy.slice(1));
    const status = root.querySelector("[data-copy-status]");
    const originalLabel = button.getAttribute("aria-label");
    if (!code) {
      return;
    }
    try {
      await navigator.clipboard.writeText(code.textContent);
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(code);
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = "Selected";
      status.textContent = "Command selected. Use your copy shortcut.";
      return;
    }
    button.textContent = "Copied";
    status.textContent = originalLabel === "Copy installation command"
      ? "Installation command copied."
      : "Terminal commands copied.";
  }

  root.querySelectorAll("[data-sbsh-copy]").forEach((button) => {
    button.hidden = false;
    button.addEventListener("click", () => copyCommand(button));
    button.addEventListener("blur", () => { button.textContent = "Copy"; });
  });

  const profiles = root.querySelector("[data-profiles]");
  const profileButtons = profiles.querySelectorAll("[data-profile-choice]");
  const profileExamples = profiles.querySelectorAll("[data-profile]");
  profiles.querySelector("[data-profile-controls]").hidden = false;
  profiles.addEventListener("click", (event) => {
    const choice = event.target.closest("button[data-profile-choice]")?.dataset.profileChoice;
    if (choice) {
      profileButtons.forEach((button) => {
        button.setAttribute("aria-pressed", String(button.dataset.profileChoice === choice));
      });
      profileExamples.forEach((example) => { example.hidden = example.dataset.profile !== choice; });
    }
  });

  const demo = root.querySelector("[data-demo]");
  const steps = demo.querySelectorAll("[data-demo-step]");
  const output = demo.querySelector("[data-demo-output]");
  const view = demo.querySelector("[data-demo-view]");
  const caption = demo.querySelector("[data-demo-caption]");
  const announcement = demo.querySelector("[data-demo-announcement]");
  const clientA = demo.querySelector("[data-status-a]");
  const clientB = demo.querySelector("[data-status-b]");
  const play = demo.querySelector("[data-demo-play]");
  const motion = window.matchMedia("(prefers-reduced-motion: reduce)");

  const prompt = "(sbsh-8c42fa19) demo@host:~$";
  const job = `${prompt} for n in {1..6}; do
>   sleep 5; echo "Check $n/6"
> done`;
  const detachHint = "To detach, press ^] twice";
  const finished = `Check 4/6\nCheck 5/6\nCheck 6/6\n${prompt}`;
  const frames = [
    {
      a: "Attached",
      b: "Standby",
      view: "Client A · local shell",
      caption: "A terminal starts, with Client A attached.",
      output: output.textContent,
    },
    {
      a: "Attached",
      b: "Standby",
      view: "Client A · attached",
      caption: "A command starts inside the terminal.",
      output: `${job}\nCheck 1/6`,
    },
    {
      a: "Detached",
      b: "Standby",
      view: "Client A · local shell",
      caption: "Ctrl-] twice detaches A. The PTY stays live.",
      output: `${job}\nCheck 1/6\nDetached\n$`,
    },
    {
      a: "Detached",
      b: "Standby",
      view: "Client A · local shell",
      caption: "No clients are attached. The job is still running.",
      output: "$ sb get terminals\nNAME          PROFILE  TTY         CREATED\nsignal-yard   default  /dev/pts/4  23s",
    },
    {
      a: "Attached",
      b: "Standby",
      view: "Client A · reattached",
      caption: "Client A reconnects to signal-yard and sees the live screen.",
      output: `$ sb attach signal-yard\n${detachHint}\nCheck 2/6\nCheck 3/6\nCheck 4/6`,
    },
    {
      a: "Attached",
      b: "Attached",
      view: "Client B · attached",
      caption: "Client B joins the same PTY. Both clients see the output.",
      output: `$ sb attach signal-yard\n${detachHint}\n${finished}`,
    },
  ];

  let index = 0;
  let timer;
  let playing = !motion.matches;
  let inView = !("IntersectionObserver" in window);

  function paint(next, announce) {
    index = next;
    const frame = frames[index];
    demo.dataset.clientA = String(frame.a === "Attached");
    demo.dataset.clientB = String(frame.b === "Attached");
    clientA.textContent = frame.a;
    clientB.textContent = frame.b;
    view.textContent = frame.view;
    caption.textContent = frame.caption;
    output.textContent = frame.output;
    steps.forEach((button, step) => { button.setAttribute("aria-pressed", String(step === index)); });
    if (announce) {
      announcement.textContent = frame.caption;
    }
  }

  function schedule() {
    window.clearTimeout(timer);
    play.textContent = playing ? "Pause" : "Play";
    if (playing && inView && !document.hidden) {
      timer = window.setTimeout(() => {
        paint(index + 1, false);
        playing = index < frames.length - 1;
        schedule();
      }, 6000);
    }
  }

  paint(0, false);
  demo.querySelector("[data-demo-controls]").hidden = false;
  play.hidden = motion.matches;
  demo.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) {
      return;
    }
    if (button.hasAttribute("data-demo-step")) {
      playing = false;
      paint(Number(button.dataset.demoStep), true);
    } else if (button.hasAttribute("data-demo-replay")) {
      playing = !motion.matches;
      paint(0, true);
    } else if (button === play) {
      playing = !playing;
      if (playing && index === frames.length - 1) {
        paint(0, true);
      }
    } else {
      return;
    }
    schedule();
  });

  motion.addEventListener("change", () => {
    play.hidden = motion.matches;
    if (motion.matches) {
      playing = false;
    }
    schedule();
  });
  document.addEventListener("visibilitychange", schedule);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(([entry]) => {
      inView = entry.isIntersecting;
      schedule();
    }, { threshold: 0.2 }).observe(demo);
  }
  schedule();
})();
