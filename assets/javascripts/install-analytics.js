(function () {
  "use strict";

  const installerURL = /(?:^|[\s"'=])https:\/\/sbsh\.io\/install\.sh(?=$|[\s"'|;&])/;
  const demoActions = new Set(["start", "run", "detach", "continue", "reattach", "multi_attach", "replay"]);

  // Match Material and Kukeon's queue format and let Material own initialization.
  function gtag() {
    if (Array.isArray(window.dataLayer)) {
      window.dataLayer.push(arguments);
    }
  }

  function trackLink(link) {
    if (link.hasAttribute("data-sbsh-star")) {
      gtag("event", "github_star_click", {
        repository: "eminwux/sbsh",
        link_url: link.href,
        cta_location: "hero",
      });
    } else if (link.dataset.sbshDocs) {
      gtag("event", "docs_click", { cta_location: link.dataset.sbshDocs, link_url: link.href });
    } else if (link.dataset.sbshAuthor) {
      gtag("event", "author_click", { cta_location: link.dataset.sbshAuthor, link_url: link.href });
    }
  }

  function trackCopy(button) {
    let command = button.getAttribute("data-clipboard-text");
    if (command === null) {
      const selector = button.dataset.sbshCopy || button.dataset.clipboardTarget;
      command = selector ? document.querySelector(selector)?.textContent : null;
    }
    if (!command || !installerURL.test(command)) {
      return;
    }
    const location = button.dataset.installLocation;
    gtag("event", "copy_install_command", {
      location: location === "hero" || location === "quick_start" ? location : "docs",
    });
  }

  function trackActivation(event) {
    if (!event.isTrusted || !(event.target instanceof Element) || !Array.isArray(window.dataLayer)) {
      return;
    }
    const link = event.target.closest("a[data-sbsh-star], a[data-sbsh-docs], a[data-sbsh-author]");
    if (link && ((event.type === "click" && event.button === 0) ||
                 (event.type === "auxclick" && event.button === 1))) {
      trackLink(link);
      return;
    }
    if (event.type !== "click" || event.button !== 0) {
      return;
    }

    const copy = event.target.closest("button[data-sbsh-copy], button[data-clipboard-text], button[data-clipboard-target]");
    if (copy) {
      trackCopy(copy);
      return;
    }
    const action = event.target.closest("[data-demo] button[data-sbsh-demo]")?.dataset.sbshDemo;
    if (demoActions.has(action)) {
      gtag("event", "demo_interaction", { action });
    }
  }

  document.addEventListener("click", trackActivation, true);
  document.addEventListener("auxclick", trackActivation, true);
})();
