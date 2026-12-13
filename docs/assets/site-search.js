"use strict";
(() => {
  const panel = document.getElementById("documentation-search");
  if (!panel) return;
  const field = panel.querySelector("input");
  const results = panel.querySelector(".search-results");
  const status = panel.querySelector(".search-status");
  let pagesPromise = null;
  let generation = 0;
  const normalize = value => String(value).normalize("NFKC").toLocaleLowerCase();
  const clear = () => { results.replaceChildren(); };
  const show = message => { status.textContent = message; };
  const load = () => {
    if (!pagesPromise) {
      pagesPromise = fetch(panel.dataset.index, { credentials: "same-origin" })
        .then(response => {
          if (!response.ok) throw new Error("index unavailable");
          return response.json();
        }).then(index => {
          if (!Array.isArray(index) || index.length > 2000 ||
              !index.every(row => row && typeof row.title === "string" &&
                typeof row.body === "string" && typeof row.url === "string" &&
                row.url.startsWith("/") === false &&
                !row.url.includes("..") && /^[a-zA-Z0-9/_-]+\.html$/.test(row.url))) {
            throw new Error("invalid search index");
          }
          return index;
        });
    }
    return pagesPromise;
  };
  const run = async () => {
    const current = ++generation;
    const query = normalize(field.value.trim()).slice(0, 100);
    clear();
    if (query.length < 2) {
      show("Type at least two characters to search the published guides.");
      return;
    }
    show("Searching…");
    try {
      const pages = await load();
      if (current !== generation) return;
      const words = query.split(/\s+/).filter(Boolean);
      const matches = pages.map(page => {
        const title = normalize(page.title);
        const body = normalize(page.body);
        if (!words.every(word => title.includes(word) || body.includes(word))) return null;
        const score = words.reduce((n, word) =>
          n + (title.includes(word) ? 5 : 0) + (body.includes(word) ? 1 : 0), 0);
        const first = body.indexOf(words.find(word => body.includes(word)) || words[0]);
        const start = Math.max(0, first - 65);
        return { page, score, excerpt: page.body.slice(start, start + 210) };
      }).filter(Boolean).sort((a, b) => b.score - a.score ||
        a.page.title.localeCompare(b.page.title)).slice(0, 12);
      for (const match of matches) {
        const link = document.createElement("a");
        // The build emits URLs relative to site root, never arbitrary URLs.
        link.href = panel.dataset.root + match.page.url;
        const heading = document.createElement("strong");
        heading.textContent = match.page.title;
        const excerpt = document.createElement("span");
        excerpt.textContent = match.excerpt;
        link.append(heading, excerpt);
        results.append(link);
      }
      show(matches.length ? matches.length + " matching guides (up to 12)." : "No matching guides.");
    } catch (_error) {
      if (current === generation) show("Search is unavailable. Use the documentation navigation.");
    }
  };
  field.addEventListener("input", run);
  field.addEventListener("keydown", event => {
    if (event.key === "Escape") { field.value = ""; run(); field.blur(); }
    if (event.key === "Enter") {
      const first = results.querySelector("a");
      if (first) { event.preventDefault(); first.click(); }
    }
  });
  document.addEventListener("keydown", event => {
    if ((event.key === "/" && !event.ctrlKey && !event.metaKey &&
         !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) ||
        ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k")) {
      event.preventDefault();
      field.focus();
    }
  });
})();
