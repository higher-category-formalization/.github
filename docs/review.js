"use strict";

const $ = id => document.getElementById(id);
const HUB_ISSUES = "https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/";

const LEAN_KEYWORDS = new Set([
  "theorem", "lemma", "def", "abbrev", "structure", "inductive", "class",
  "instance", "where", "by", "let", "have", "obtain", "exact", "apply", "rw",
  "intro", "rintro", "dsimp", "change", "namespace", "end", "open", "scoped",
  "universe", "section", "variable", "variables", "import", "export", "forall",
  "exists", "fun", "match", "with", "if", "then", "else", "return", "do",
  "noncomputable", "private", "protected", "partial", "axiom", "example",
  "set_option", "attribute", "deriving", "extends", "calc", "show", "from",
  "this", "suffices", "induction", "cases", "simp", "aesop", "trivial"
]);

let DATA = null;
let activeId = null;
let searchState = { q: "", work: "", kind: "", severity: "", review: "", tags: new Set(), sort: "ref-asc" };

function el(tag, className = "", text = null) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== null) node.textContent = text;
  return node;
}

function msIcon(name, extraClass = "") {
  const span = el("span", "material-symbols-outlined" + (extraClass ? " " + extraClass : ""), name);
  span.setAttribute("aria-hidden", "true");
  return span;
}

function escapeHtml(text) {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function safeUrl(url) {
  if (typeof url !== "string") return "";
  if (url.startsWith("https://") || url.startsWith("http://") || url.startsWith("#")) return url;
  return "";
}

function leanLinkUrl(item) {
  const lines = item.lines ? "#L" + String(item.lines).replace("-", "-L") : "";
  return `https://github.com/higher-category-formalization/${encodeURIComponent(item.repo)}/blob/${item.commit}/${item.path}${lines}`;
}

// Lightweight Lean 4 tokenizer for syntax highlighting inside fenced code blocks.
function highlightLean(source) {
  const out = [];
  let i = 0;
  const n = source.length;
  while (i < n) {
    if (source[i] === "/" && source[i + 1] === "-") {
      let depth = 1;
      let j = i + 2;
      while (j < n && depth > 0) {
        if (source[j] === "/" && source[j + 1] === "-") { depth++; j += 2; }
        else if (source[j] === "-" && source[j + 1] === "/") { depth--; j += 2; }
        else j++;
      }
      out.push(`<span class="tok-comment">${escapeHtml(source.slice(i, j))}</span>`);
      i = j;
      continue;
    }
    if (source[i] === "-" && source[i + 1] === "-") {
      let j = source.indexOf("\n", i);
      if (j === -1) j = n;
      out.push(`<span class="tok-comment">${escapeHtml(source.slice(i, j))}</span>`);
      i = j;
      continue;
    }
    if (source[i] === '"') {
      let j = i + 1;
      while (j < n) {
        if (source[j] === "\\") { j += 2; continue; }
        if (source[j] === '"') { j++; break; }
        j++;
      }
      out.push(`<span class="tok-string">${escapeHtml(source.slice(i, j))}</span>`);
      i = j;
      continue;
    }
    if (/[0-9]/.test(source[i]) && (i === 0 || !/[A-Za-z0-9_']/.test(source[i - 1]))) {
      let j = i + 1;
      while (j < n && /[0-9_]/.test(source[j])) j++;
      out.push(`<span class="tok-number">${escapeHtml(source.slice(i, j))}</span>`);
      i = j;
      continue;
    }
    if (/[A-Za-z_]/.test(source[i])) {
      let j = i + 1;
      while (j < n && /[A-Za-z0-9_']/.test(source[j])) j++;
      const word = source.slice(i, j);
      if (LEAN_KEYWORDS.has(word)) {
        out.push(`<span class="tok-keyword">${escapeHtml(word)}</span>`);
      } else if (/^[A-Z]/.test(word)) {
        out.push(`<span class="tok-type">${escapeHtml(word)}</span>`);
      } else {
        out.push(escapeHtml(word));
      }
      i = j;
      continue;
    }
    if (/[∀∃¬∧∨↔→⟶↦⇒≤≥≠≃≅∈∉⊆⊂∘⊗×▸▷◁≪≫⟨⟩⦃⦄⦋⦌⊤⊥𝟙ℤℕ:]/.test(source[i])) {
      let j = i + 1;
      if (source[i] === ":" && source[j] === "=") j++;
      out.push(`<span class="tok-op">${escapeHtml(source.slice(i, j))}</span>`);
      i = j;
      continue;
    }
    out.push(escapeHtml(source[i]));
    i++;
  }
  return out.join("");
}

// Protect fenced code blocks, inline code, and TeX math before escaping & Markdown parsing.
function renderMarkdown(md) {
  if (!md) return "";
  const placeholders = [];
  const stash = html => {
    const token = `\u0000P${placeholders.length}\u0000`;
    placeholders.push(html);
    return token;
  };

  let text = md.replace(/\r\n/g, "\n");

  // 1. Fenced code blocks
  text = text.replace(/```([A-Za-z0-9_-]*)\n([\s\S]*?)```/g, (_, lang, code) => {
    const cleaned = code.replace(/\n$/, "");
    const inner = lang.toLowerCase() === "lean" ? highlightLean(cleaned) : escapeHtml(cleaned);
    const cls = lang ? `language-${escapeHtml(lang)} no-math` : "no-math";
    return "\n" + stash(`<pre class="no-math"><code class="${cls}">${inner}</code></pre>`) + "\n";
  });

  // 2. Inline code
  text = text.replace(/`([^`\n]+)`/g, (_, code) =>
    stash(`<code class="no-math">${escapeHtml(code)}</code>`)
  );

  // 3. Display math ($$...$$ and \[...\]) and inline math ($...$ and \(...\))
  text = text.replace(/\$\$[\s\S]*?\$\$/g, m => stash(escapeHtml(m)));
  text = text.replace(/\\\[[\s\S]*?\\\]/g, m => stash(escapeHtml(m)));
  text = text.replace(/\\\([\s\S]*?\\\)/g, m => stash(escapeHtml(m)));
  text = text.replace(/(^|[^\\$])\$([^\s$](?:[^$\n]*?[^\s$])?)\$(?!\$)/g, (all, pre, expr) =>
    pre + stash(escapeHtml("$" + expr + "$"))
  );

  const renderInline = s => {
    const localLinks = [];
    // Protect explicit markdown links before auto-linking bare #nnn.
    let work = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, label, href) => {
      const url = safeUrl(href);
      const token = `\u0000L${localLinks.length}\u0000`;
      if (!url) localLinks.push(escapeHtml(label));
      else localLinks.push(`<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(label)}</a>`);
      return token;
    });
    let out = escapeHtml(work);
    out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    out = out.replace(/(^|[^*])\*([^*\n]+)\*/g, "$1<em>$2</em>");
    out = out.replace(/\u0000L(\d+)\u0000/g, (_, idx) => localLinks[Number(idx)]);
    return out;
  };

  const lines = text.split("\n");
  const blocks = [];
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) { i++; continue; }

    // Standalone placeholder (code block or display math)
    const phOnly = line.trim().match(/^\u0000P(\d+)\u0000$/);
    if (phOnly) {
      const content = placeholders[Number(phOnly[1])];
      blocks.push(content.startsWith("<pre") ? line.trim() : `<p>${line.trim()}</p>`);
      i++;
      continue;
    }

    const heading = line.match(/^(#{2,4})\s+(.*)$/);
    if (heading) {
      const lvl = heading[1].length;
      blocks.push(`<h${lvl}>${renderInline(heading[2].trim())}</h${lvl}>`);
      i++;
      continue;
    }

    if (/^>\s?/.test(line)) {
      const qLines = [];
      while (i < lines.length && /^>\s?/.test(lines[i])) {
        qLines.push(lines[i].replace(/^>\s?/, ""));
        i++;
      }
      blocks.push(`<blockquote>${renderMarkdownBlocks(qLines.join("\n"), renderInline)}</blockquote>`);
      continue;
    }

    if (/^[-*]\s+/.test(line)) {
      const items = [];
      while (i < lines.length && /^[-*]\s+/.test(lines[i])) {
        items.push(`<li>${renderInline(lines[i].replace(/^[-*]\s+/, ""))}</li>`);
        i++;
      }
      blocks.push(`<ul>${items.join("")}</ul>`);
      continue;
    }

    if (/^\d+\.\s+/.test(line)) {
      const items = [];
      while (i < lines.length && /^\d+\.\s+/.test(lines[i])) {
        items.push(`<li>${renderInline(lines[i].replace(/^\d+\.\s+/, ""))}</li>`);
        i++;
      }
      blocks.push(`<ol>${items.join("")}</ol>`);
      continue;
    }

    const pLines = [];
    while (
      i < lines.length &&
      lines[i].trim() &&
      !/^(#{2,4})\s+/.test(lines[i]) &&
      !/^>\s?/.test(lines[i]) &&
      !/^[-*]\s+/.test(lines[i]) &&
      !/^\d+\.\s+/.test(lines[i]) &&
      !/^\u0000P\d+\u0000$/.test(lines[i].trim())
    ) {
      pLines.push(lines[i]);
      i++;
    }
    if (pLines.length) blocks.push(`<p>${renderInline(pLines.join(" "))}</p>`);
    else i++;
  }

  let html = blocks.join("\n");
  for (let pass = 0; pass < 3 && html.includes("\u0000P"); pass++) {
    html = html.replace(/\u0000P(\d+)\u0000/g, (_, idx) => placeholders[Number(idx)]);
  }
  return html;
}

function renderMarkdownBlocks(inner, renderInline) {
  return inner
    .split(/\n{2,}/)
    .map(part => part.trim())
    .filter(Boolean)
    .map(part => `<p>${renderInline(part.replace(/\n/g, " "))}</p>`)
    .join("");
}

function typeset(node) {
  if (window.MathJax && window.MathJax.typesetPromise) {
    window.MathJax.typesetClear?.([node]);
    window.MathJax.typesetPromise([node]).catch(() => {});
  }
}

function closeDrawer() {
  document.body.classList.remove("drawer-open");
  $("menuBtn").setAttribute("aria-expanded", "false");
}

function buildSidebar() {
  const nav = $("treeNav");
  nav.replaceChildren();
  const byWork = new Map();
  for (const entry of DATA.entries) {
    if (!byWork.has(entry.work)) byWork.set(entry.work, new Map());
    const chMap = byWork.get(entry.work);
    if (!chMap.has(entry.chapter)) chMap.set(entry.chapter, []);
    chMap.get(entry.chapter).push(entry);
  }
  const activeEntry = DATA.entries.find(e => e.id === activeId);

  for (const [workKey, chMap] of byWork) {
    const book = DATA.books[workKey];
    const workDiv = el("div", "tree-work");
    workDiv.append(el("div", "tree-work-title", book?.short_title || workKey.toUpperCase()));

    for (const [chapter, entries] of chMap) {
      const det = el("details", "tree-chapter");
      const isAppendix = /^[A-Z]$/.test(chapter);
      const label = (isAppendix ? "Appendix " : "Chapter ") + chapter;
      det.open = !activeEntry || (activeEntry.work === workKey && activeEntry.chapter === chapter);
      const sum = el("summary");
      sum.append(msIcon("chevron_right", "is-18 chevron"), document.createTextNode(label));
      det.append(sum);
      const items = el("div", "tree-items");
      for (const entry of entries) {
        const a = el("a", "tree-item", `${entry.kind} ${entry.refs.join(", ")}`);
        a.href = "#" + encodeURIComponent(entry.id);
        if (entry.title) a.title = entry.title;
        if (entry.id === activeId) a.setAttribute("aria-current", "page");
        a.onclick = ev => {
          ev.preventDefault();
          closeDrawer();
          navigateEntry(entry.id);
        };
        items.append(a);
      }
      det.append(items);
      workDiv.append(det);
    }
    nav.append(workDiv);
  }
}

function openInfo(entry) {
  const book = DATA.books[entry.work];
  $("infoTitle").textContent = `${book?.short_title || entry.work.toUpperCase()} ${entry.kind} ${entry.refs.join(", ")}`;
  const dl = $("infoBody");
  dl.replaceChildren();

  const add = (term, content) => {
    dl.append(el("dt", "", term));
    const dd = el("dd");
    if (typeof content === "string") dd.textContent = content;
    else dd.append(content);
    dl.append(dd);
  };

  if (entry.title) add("Title", entry.title);
  add("Reference", `${book?.title || entry.work}, ${entry.kind} ${entry.refs.join(", ")}`);
  add("Edition", book?.edition_label || entry.edition);
  add("Pages", entry.pdf_pages && entry.pdf_pages !== entry.printed_pages
    ? `${entry.printed_pages} (PDF p. ${entry.pdf_pages})`
    : entry.printed_pages);

  const srcUrl = safeUrl(entry.source_url);
  if (srcUrl) {
    const a = el("a", "", srcUrl);
    a.href = srcUrl;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    add("Source", a);
  }

  if (entry.hub_issue) {
    const a = el("a", "", `#${entry.hub_issue}`);
    a.href = HUB_ISSUES + entry.hub_issue;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    add("Hub issue", a);
  }

  if (entry.lean_links?.length) {
    const box = el("div", "info-links");
    for (const item of entry.lean_links) {
      const a = el("a", "", `${item.label} (${item.path})`);
      a.href = leanLinkUrl(item);
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      box.append(a);
    }
    add("Lean links", box);
  }

  if (entry.tags.length) add("Tags", entry.tags.join(", "));
  if (entry.reviewers?.length) add("Reviewers", entry.reviewers.join(", "));

  $("infoDialog").showModal();
}

function renderEntry(entry) {
  activeId = entry.id;
  buildSidebar();

  const book = DATA.books[entry.work];
  const main = $("main");
  main.replaceChildren();

  const header = el("div", "entry-header");
  const titleText = `${book?.short_title || entry.work.toUpperCase()} ${entry.kind} ${entry.refs.join(", ")}`;
  header.append(el("h1", "entry-title", titleText));

  if (entry.hub_issue) {
    const issueLabel = el("a", "issue-label");
    issueLabel.href = HUB_ISSUES + entry.hub_issue;
    issueLabel.target = "_blank";
    issueLabel.rel = "noopener noreferrer";
    issueLabel.title = `Hub issue #${entry.hub_issue}`;
    issueLabel.setAttribute("aria-label", `Open Hub issue #${entry.hub_issue}`);
    issueLabel.append(
      el("span", "issue-bracket", "["),
      el("span", "issue-num", `#${entry.hub_issue}`),
      el("span", "issue-bracket", "]")
    );
    header.append(issueLabel);
  }

  const srcUrl = safeUrl(entry.source_url);
  if (srcUrl) {
    const linkBtn = el("a", "icon-action");
    linkBtn.href = srcUrl;
    linkBtn.target = "_blank";
    linkBtn.rel = "noopener noreferrer";
    linkBtn.title = `Open PDF (p. ${entry.printed_pages})`;
    linkBtn.setAttribute("aria-label", `Open source PDF page ${entry.printed_pages}`);
    linkBtn.append(msIcon("link"));
    header.append(linkBtn);
  }

  const infoBtn = el("button", "icon-action");
  infoBtn.type = "button";
  infoBtn.title = "Entry details";
  infoBtn.setAttribute("aria-label", "Entry details");
  infoBtn.append(msIcon("info"));
  infoBtn.onclick = () => openInfo(entry);
  header.append(infoBtn);

  main.append(header);

  const bodyWrap = el("article", "entry-body");

  if (entry.statement_md) {
    const stmt = el("div");
    stmt.innerHTML = renderMarkdown(entry.statement_md);
    bodyWrap.append(stmt);
  }

  if (entry.tags.length) {
    const tagRow = el("div", "tag-row");
    for (const tag of entry.tags) {
      const btn = el("button", "tag-btn", tag);
      btn.type = "button";
      btn.onclick = () => navigateSearch({ tags: [tag] });
      tagRow.append(btn);
    }
    bodyWrap.append(tagRow);
  }

  if (entry.rest_md) {
    const rest = el("div");
    rest.innerHTML = renderMarkdown(entry.rest_md);
    bodyWrap.append(rest);
  }

  main.append(bodyWrap);
  document.title = `${titleText} · Review`;
  typeset(main);
}

function makeFilterMenu(label, options, isSelected, onPick, { icon = null, alignRight = false, hasValue = false } = {}) {
  const det = el("details", "filter-menu" + (alignRight ? " align-right" : ""));
  const sum = el("summary", hasValue ? "has-value" : "");
  if (icon) sum.append(msIcon(icon, "is-18"));
  sum.append(document.createTextNode(label), msIcon("arrow_drop_down", "is-18"));
  det.append(sum);

  const pop = el("div", "filter-popover");
  for (const [value, text] of options) {
    const btn = el("button", "filter-opt", text);
    btn.type = "button";
    btn.setAttribute("aria-selected", String(isSelected(value)));
    btn.onclick = () => {
      det.open = false;
      onPick(value);
    };
    pop.append(btn);
  }
  det.append(pop);
  return det;
}

function hasActiveFilters() {
  return Boolean(
    searchState.q.trim() || searchState.work || searchState.kind ||
    searchState.severity || searchState.review || searchState.tags.size
  );
}

function compareRefs(a, b) {
  const pa = a.split(/(\d+)/).filter(Boolean);
  const pb = b.split(/(\d+)/).filter(Boolean);
  for (let i = 0; i < Math.max(pa.length, pb.length); i++) {
    const sa = pa[i] || "", sb = pb[i] || "";
    const na = /^\d+$/.test(sa), nb = /^\d+$/.test(sb);
    if (na && nb) {
      const d = Number(sa) - Number(sb);
      if (d) return d;
    } else if (sa !== sb) {
      return sa.localeCompare(sb);
    }
  }
  return 0;
}

function renderSearch() {
  activeId = null;
  buildSidebar();

  const main = $("main");
  main.replaceChildren();

  const box = el("div", "search-box");
  const input = el("input");
  input.type = "search";
  input.placeholder = "Search entries…";
  input.setAttribute("aria-label", "Search entries");
  input.value = searchState.q;
  box.append(input);
  main.append(box);

  // GitHub-style filter toolbar
  const bar = el("div", "filter-bar");
  const menus = el("div", "filter-menus");

  const works = Object.keys(DATA.books);
  menus.append(makeFilterMenu(
    searchState.work ? (DATA.books[searchState.work]?.short_title || searchState.work.toUpperCase()) : "Work",
    [["", "All works"], ...works.map(w => [w, DATA.books[w]?.short_title || w.toUpperCase()])],
    v => searchState.work === v,
    v => { searchState.work = v; updateSearchHash(); renderSearch(); },
    { hasValue: Boolean(searchState.work) }
  ));

  const kinds = [...new Set(DATA.entries.map(e => e.kind))].sort();
  menus.append(makeFilterMenu(
    searchState.kind || "Types",
    [["", "All types"], ...kinds.map(k => [k, k])],
    v => searchState.kind === v,
    v => { searchState.kind = v; updateSearchHash(); renderSearch(); },
    { hasValue: Boolean(searchState.kind) }
  ));

  const allTags = [...new Set(DATA.entries.flatMap(e => e.tags))].sort();
  const tagLabel = searchState.tags.size === 0
    ? "Tags"
    : searchState.tags.size === 1
      ? [...searchState.tags][0]
      : `Tags (${searchState.tags.size})`;
  menus.append(makeFilterMenu(
    tagLabel,
    allTags.map(t => [t, t]),
    v => searchState.tags.has(v),
    v => {
      if (searchState.tags.has(v)) searchState.tags.delete(v);
      else searchState.tags.add(v);
      updateSearchHash();
      renderSearch();
    },
    { hasValue: searchState.tags.size > 0 }
  ));

  const reviews = [...new Set(DATA.entries.map(e => e.human_review).filter(Boolean))].sort();
  menus.append(makeFilterMenu(
    searchState.review || "Review",
    [["", "All"], ...reviews.map(r => [r, r])],
    v => searchState.review === v,
    v => { searchState.review = v; updateSearchHash(); renderSearch(); },
    { hasValue: Boolean(searchState.review) }
  ));

  const sortLabels = { "ref-asc": "Reference", "ref-desc": "Reference ↓", "issue-asc": "Issue ↑", "issue-desc": "Issue ↓" };
  menus.append(makeFilterMenu(
    sortLabels[searchState.sort] || "Reference",
    Object.entries(sortLabels),
    v => searchState.sort === v,
    v => { searchState.sort = v; updateSearchHash(); renderSearch(); },
    { icon: "sort", alignRight: true }
  ));

  bar.append(menus);
  if (hasActiveFilters()) {
    const clear = el("button", "filter-clear-link", "Clear");
    clear.type = "button";
    clear.onclick = () => navigateSearch({});
    bar.append(clear);
  }
  main.append(bar);

  const resultsEl = el("div", "search-results");
  main.append(resultsEl);

  input.oninput = () => {
    searchState.q = input.value;
    updateSearchHash();
    renderSearchResults(resultsEl);
  };

  renderSearchResults(resultsEl);

  const ledgerLinkWrap = el("p", "search-footer-link");
  const ledgerLink = el("a", "", "Higher Topos Theory in Lean →");
  ledgerLink.href = "index.html";
  ledgerLinkWrap.append(ledgerLink);
  main.append(ledgerLinkWrap);

  document.title = "Review · Higher Category Formalization";
  input.focus({ preventScroll: true });
}

function renderSearchResults(container) {
  container.replaceChildren();
  const q = searchState.q.trim().toLowerCase();
  const matches = DATA.entries.filter(entry => {
    if (searchState.work && entry.work !== searchState.work) return false;
    if (searchState.kind && entry.kind !== searchState.kind) return false;
    if (searchState.severity && entry.severity !== searchState.severity) return false;
    if (searchState.review && entry.human_review !== searchState.review) return false;
    for (const tag of searchState.tags) {
      if (!entry.tags.includes(tag)) return false;
    }
    if (!q) return true;
    const book = DATA.books[entry.work];
    const hay = [
      book?.short_title,
      book?.title,
      entry.kind,
      entry.refs.join(" "),
      entry.title,
      entry.tags.join(" "),
      entry.hub_issue ? "#" + entry.hub_issue : "",
      entry.statement_md,
      entry.rest_md
    ].join("\n").toLowerCase();
    return hay.includes(q);
  });

  matches.sort((a, b) => {
    if (searchState.sort === "issue-asc") return (a.hub_issue || 1e9) - (b.hub_issue || 1e9);
    if (searchState.sort === "issue-desc") return (b.hub_issue || 0) - (a.hub_issue || 0);
    const wCmp = a.work.localeCompare(b.work);
    const rCmp = wCmp !== 0 ? -wCmp : compareRefs(a.refs[0], b.refs[0]);
    return searchState.sort === "ref-desc" ? -rCmp : rCmp;
  });

  if (!matches.length) {
    container.append(el("p", "empty", "No matching entries."));
    return;
  }

  for (const entry of matches) {
    const book = DATA.books[entry.work];
    const a = el("a", "search-item");
    a.href = "#" + encodeURIComponent(entry.id);
    a.onclick = ev => {
      ev.preventDefault();
      navigateEntry(entry.id);
    };
    a.append(el("div", "search-item-title", `${book?.short_title || entry.work.toUpperCase()} ${entry.kind} ${entry.refs.join(", ")}`));
    if (entry.title) a.append(el("div", "search-item-sub", entry.title));
    if (entry.tags.length) {
      const tr = el("div", "search-item-tags");
      for (const t of entry.tags) tr.append(el("span", "", t));
      a.append(tr);
    }
    container.append(a);
  }
}

function updateSearchHash() {
  const params = new URLSearchParams();
  if (searchState.q.trim()) params.set("q", searchState.q.trim());
  if (searchState.work) params.set("work", searchState.work);
  if (searchState.kind) params.set("kind", searchState.kind);
  if (searchState.review) params.set("review", searchState.review);
  if (searchState.sort !== "ref-asc") params.set("sort", searchState.sort);
  for (const tag of searchState.tags) params.append("tag", tag);
  const hash = "#search" + (params.size ? "?" + params.toString() : "");
  try { history.replaceState(null, "", hash); } catch {}
}

function navigateSearch({ q = "", work = "", kind = "", severity = "", review = "", tags = [], sort = "ref-asc" } = {}) {
  searchState = { q, work, kind, severity, review, tags: new Set(tags), sort };
  updateSearchHash();
  renderSearch();
}

function navigateEntry(id) {
  const entry = DATA.entries.find(e => e.id === id);
  if (!entry) return;
  try { history.replaceState(null, "", "#" + encodeURIComponent(id)); } catch {}
  renderEntry(entry);
  window.scrollTo({ top: 0 });
}

function routeFromHash() {
  const raw = location.hash.slice(1);
  if (!raw) {
    if (DATA.entries.length) renderEntry(DATA.entries[0]);
    else renderSearch();
    return;
  }
  if (raw === "search" || raw.startsWith("search?")) {
    const query = raw.includes("?") ? raw.slice(raw.indexOf("?") + 1) : "";
    const params = new URLSearchParams(query);
    searchState = {
      q: params.get("q") || "",
      work: params.get("work") || "",
      kind: params.get("kind") || "",
      severity: params.get("severity") || "",
      review: params.get("review") || "",
      tags: new Set(params.getAll("tag")),
      sort: params.get("sort") || "ref-asc"
    };
    renderSearch();
    return;
  }
  const id = decodeURIComponent(raw);
  const entry = DATA.entries.find(e => e.id === id);
  if (entry) renderEntry(entry);
  else renderSearch();
}

// Close open filter dropdowns when clicking outside them.
document.addEventListener("click", ev => {
  for (const open of document.querySelectorAll("details.filter-menu[open]")) {
    if (!open.contains(ev.target)) open.open = false;
  }
});

$("homeBtn").onclick = $("mobileHomeBtn").onclick = () => {
  closeDrawer();
  navigateSearch({});
};
$("menuBtn").onclick = () => {
  const open = document.body.classList.toggle("drawer-open");
  $("menuBtn").setAttribute("aria-expanded", String(open));
};
$("backdrop").onclick = closeDrawer;
$("infoClose").onclick = () => $("infoDialog").close();
$("infoDialog").addEventListener("click", ev => {
  if (ev.target === $("infoDialog")) $("infoDialog").close();
});
window.addEventListener("hashchange", () => { if (DATA) routeFromHash(); });

fetch("review-data.json", { cache: "no-cache" })
  .then(r => {
    if (!r.ok) throw Error("Failed to load review-data.json");
    return r.json();
  })
  .then(json => {
    DATA = json;
    routeFromHash();
  })
  .catch(() => {
    $("main").replaceChildren(el("p", "empty", "Could not load review data."));
  });
