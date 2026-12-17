// Navigation entries that lead to another site (e.g. the developer docs) open in a new tab.
// MkDocs cannot set a target on nav entries, so it is done here.
function markExternalNavLinks() {
  document.querySelectorAll(".md-tabs a[href], .md-nav a[href]").forEach(function (a) {
    if (a.host && a.host !== location.host) {
      a.target = "_blank";
      a.rel = "noopener";
      a.classList.add("external");
    }
  });
}

if (typeof document$ !== "undefined") {
  document$.subscribe(markExternalNavLinks);
} else {
  document.addEventListener("DOMContentLoaded", markExternalNavLinks);
}
