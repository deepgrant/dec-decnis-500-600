"use strict";
const $ = (id) => document.getElementById(id);
const params = new URLSearchParams(location.search);
const names = { easynet: "EasyNet", decuserve: "DECUServe" };
const descriptions = {
  easynet: "Digital’s internal employee conferences",
  decuserve: "Digital Equipment Computer Users Society",
};
const number = (n) => n.toLocaleString("en-US");
const day = (stamp) =>
  new Date(stamp * 1000).toLocaleDateString("en-GB", {
    day: "numeric",
    month: "short",
    year: "numeric",
    timeZone: "UTC",
  });
const el = (tag, text, cls) => {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (cls) node.className = cls;
  return node;
};
function link(text, href, cls) {
  const a = el("a", text, cls);
  a.href = href;
  return a;
}
function url(path, values) {
  const query = new URLSearchParams(values).toString();
  return path + (query ? "?" + query : "");
}
function edited(changes, path = location.pathname) {
  const p = new URLSearchParams(params);
  for (const [key, value] of Object.entries(changes)) {
    if (value === null) p.delete(key);
    else p.set(key, value);
  }
  return url(path, p);
}
async function api(path, query) {
  const res = await fetch(url("/api/" + path, query));
  const data = await res.json();
  if (!res.ok) throw Error(data.error || "The local archive is unavailable.");
  return data;
}
function busy(message) {
  $("status").textContent = message;
}
function noteURL(archive, conf, n) {
  return (
    url("/thread", { archive, conf, topic: n.topic, reply: n.reply, uid: n.uid }) + "#n" + n.uid
  );
}
function sourceRow(source, rows) {
  const row = el("div", undefined, "collection-row");
  const glyph = el("span", undefined, "spine " + source);
  glyph.setAttribute("aria-hidden", "true");
  const info = el("div");
  info.append(
    link(names[source], url("/collections", { archive: source }), "collection-name"),
    el("small", descriptions[source]),
  );
  const stats = el("div", undefined, "collection-stat");
  stats.append(
    el("strong", number(rows.reduce((s, x) => s + x.notes, 0)) + " notes"),
    el("small", number(rows.length) + " conferences"),
  );
  row.append(
    glyph,
    info,
    stats,
    link("Browse conferences", url("/collections", { archive: source })),
  );
  return row;
}
function setPage(id) {
  $(id + "-view").hidden = false;
  const nav = id === "collection" ? "collections-link" : "search-link";
  $(nav).setAttribute("aria-current", "page");
}
function formSetup(catalog, active) {
  const media = matchMedia("(min-width: 721px)");
  $("filter-panel").open =
    media.matches || [...params.keys()].some((k) => ["conf", "from", "text", "to"].includes(k));
  media.addEventListener("change", (e) => {
    $("filter-panel").open = e.matches;
  });
  document.querySelectorAll(".advanced").forEach((f) => {
    f.hidden = !active;
  });
  for (const key of ["q", "archive", "field", "conf", "from", "to", "text"]) {
    if (!params.has(key)) continue;
    if (key === "text") $(key).checked = params.get(key) === "1";
    else $(key).value = params.get(key);
  }
  function options() {
    $("search-title").textContent = names[$("archive").value]
      ? "Search " + names[$("archive").value]
      : "Search both archives";
    const rows = catalog[$("archive").value] || Object.values(catalog).flat();
    const fragment = document.createDocumentFragment();
    for (const conf of rows) fragment.append(new Option(conf.name, conf.name));
    $("conf-list").replaceChildren(fragment);
  }
  options();
  $("archive").addEventListener("change", options);
  $("search-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const p = new URLSearchParams();
    for (const [k, v] of new FormData(event.target))
      if (v.trim() && !(["archive", "field"].includes(k) && v === "all")) p.set(k, v.trim());
    if (params.get("sort") === "oldest") p.set("sort", "oldest");
    location.assign(url("/", p));
  });
}
function marks(parent, value) {
  for (const part of (value || "").split(/(\x02[^\x03]*\x03)/g)) {
    if (part.startsWith("\x02")) parent.append(el("mark", part.slice(1, -1)));
    else parent.append(document.createTextNode(part));
  }
}
function pager(page, more, label) {
  const box = el("nav", undefined, "pager");
  box.setAttribute("aria-label", label);
  if (page) box.append(link("Previous", edited({ page: page - 1 })));
  if (page || more) box.append(el("span", "Page " + number(page + 1), "muted"));
  if (more) box.append(link("Next", edited({ page: page + 1 })));
  return box;
}
function results(data) {
  const parent = $("results"),
    head = el("div", undefined, "result-head");
  const title = el("h2", "Search results"),
    label = el("label", "Sort", "sort-label");
  const sort = el("select");
  sort.append(
    new Option(params.get("q") ? "Best match" : "Topic order", "best"),
    new Option("Oldest first", "oldest"),
  );
  sort.value = params.get("sort") || "best";
  sort.onchange = () => location.assign(edited({ sort: sort.value, page: null }));
  label.append(sort);
  head.append(title, label);
  parent.append(head);
  const active = [...params].filter(
    ([k, v]) => ["archive", "field", "conf", "from", "to", "text"].includes(k) && v !== "all",
  );
  if (active.length) {
    const keys = {
      archive: "Archive",
      field: "Search in",
      conf: "Conference",
      from: "From",
      to: "Through",
      text: "Has message text",
    };
    const line = el(
      "div",
      active
        .map(([k, v]) => (k === "text" ? keys[k] : keys[k] + " · " + (names[v] || v)))
        .join("   /   ") + "   ",
      "filter-summary",
    );
    line.append(link("Clear filters", url("/", params.get("q") ? { q: params.get("q") } : {})));
    parent.append(line);
  }
  if (!data.hits.length) {
    parent.append(
      el(
        "p",
        "No notes matched. Try a shorter name, a username such as ::MILLS, or a broader search field.",
        "empty",
      ),
    );
  }
  for (const h of data.hits) {
    const row = el("article", undefined, "result");
    const meta = el("div", undefined, "meta");
    meta.append(
      el("b", names[h.archive]),
      el("span", h.conference, "code"),
      el("span", h.topic + "." + h.reply, "number"),
      el("time", day(h.stamp)),
    );
    const heading = el("h3");
    heading.append(
      link(h.subject || "Reply " + h.topic + "." + h.reply, noteURL(h.archive, h.conf, h)),
    );
    const by = el("div", undefined, "meta");
    by.append(el("span", h.author || "Unknown author", "code"));
    if (h.pname) by.append(el("span", h.pname));
    row.append(meta, heading, by);
    if (h.excerpt && h.has_text) {
      const excerpt = el("p", undefined, "excerpt");
      marks(excerpt, h.excerpt);
      row.append(excerpt);
    }
    const details = el("div", undefined, "result-type");
    if (h.labels.length)
      details.append(document.createTextNode("Matched in " + h.labels.join(", ").toLowerCase()));
    if (!h.has_text)
      details.append(el("span", (h.labels.length ? "  ·  " : "") + "Header only", "availability"));
    row.append(details);
    parent.append(row);
  }
  parent.append(pager(data.page, data.more, "Result pages"));
}
async function home() {
  setPage("search");
  const active = Boolean(params.get("q") || params.get("conf"));
  $("main").classList.toggle("searching", active);
  $("examples").hidden = active;
  $("home-collections").hidden = active;
  const catalogRequest = api("catalog", {});
  const searchRequest = active ? api("search", params) : Promise.resolve(null);
  if (active) busy("Searching the archives…");
  const [catalog, result] = await Promise.all([
    catalogRequest,
    searchRequest.catch((e) => ({ error: e.message })),
  ]);
  formSetup(catalog, active);
  if (result?.error) {
    busy(result.error);
    return;
  }
  if (active) {
    document.title = (params.get("q") || params.get("conf")) + " · DEC Notes";
    results(result);
  } else {
    for (const [src, rows] of Object.entries(catalog))
      $("collection-list").append(sourceRow(src, rows));
  }
  busy("");
  const old = history.state;
  if (old?.resultScroll) requestAnimationFrame(() => window.scrollTo(0, old.resultScroll));
  addEventListener("pagehide", () => history.replaceState({ resultScroll: scrollY }, ""));
}
async function directory() {
  setPage("collection");
  document.title = "Collections · DEC Notes";
  const catalog = await api("catalog", {});
  const source = params.get("archive");
  const sources = source && names[source] ? [source] : Object.keys(names);
  for (const src of sources) $("collections-intro").append(sourceRow(src, catalog[src]));
  function render() {
    const root = $("directory");
    root.replaceChildren();
    const term = $("browse").value.trim().toLowerCase();
    for (const src of sources) {
      const found = catalog[src].filter((x) => x.name.toLowerCase().includes(term));
      const head = el("div", undefined, "directory-head");
      head.append(
        el("h2", names[src]),
        el("small", number(found.length) + " conferences", "muted"),
      );
      root.append(head);
      if (!found.length) root.append(el("p", "No matching conferences."));
      const chunk = document.createDocumentFragment();
      for (const c of found) {
        const row = el("div", undefined, "conf-entry");
        row.append(
          link(c.name, url("/", { archive: src, conf: c.name }), "code"),
          el("small", number(c.notes) + " notes"),
        );
        chunk.append(row);
      }
      root.append(chunk);
    }
  }
  $("browse").oninput = render;
  render();
}
async function reader() {
  setPage("thread");
  busy("Opening thread…");
  const data = await api("thread", params),
    root = $("thread-view");
  const src = data.archive,
    conf = params.get("conf"),
    topic = params.get("topic");
  const previous = document.referrer ? new URL(document.referrer) : null;
  if (
    previous &&
    previous.origin === location.origin &&
    previous.pathname === "/" &&
    previous.search
  ) {
    const back = link("Back to results", previous.href);
    back.onclick = (event) => {
      if (!event.ctrlKey && !event.metaKey && history.length > 1) {
        event.preventDefault();
        history.back();
      }
    };
    root.append(back);
  } else root.append(link("Search the archives", "/"));
  root.append(
    el("p", names[src] + "   /   " + data.conference + "   /   Topic " + topic, "thread-meta"),
  );
  document.title = (data.subject || "Topic " + topic) + " · DEC Notes";
  root.append(el("h1", data.subject || "Topic " + topic, "thread-title"));
  const bar = el("div", undefined, "thread-pager");
  bar.append(
    el("span", number(data.total) + " archived " + (data.total === 1 ? "note" : "notes"), "muted"),
  );
  if (src === "easynet")
    bar.append(
      link(
        "Original EasyNet topic",
        "https://decnotes.datacellar.net/showtopic.php?" +
          new URLSearchParams({ conf, topic: data.root }),
      ),
    );
  else bar.append(el("span", "decuserve_conf.zip / " + data.member, "code"));
  root.append(bar, pager(data.page, data.page + 1 < data.pages, "Thread pages"));
  for (const n of data.notes) {
    const box = el("article", undefined, "reader" + (n.uid === data.selected ? " selected" : ""));
    box.id = "n" + n.uid;
    const head = el("div", undefined, "note-heading");
    const href = noteURL(src, conf, n);
    head.append(link(n.topic + "." + n.reply, href, "number"), el("time", day(n.stamp)));
    box.append(head, el("h3", n.subject || (n.reply ? "Reply " + n.reply : "Opening note")));
    const by = el("div", undefined, "meta");
    by.append(
      link(n.author || "Unknown author", url("/", { q: n.author, field: "person" }), "code"),
    );
    if (n.pname) by.append(el("span", n.pname));
    box.append(by);
    if (n.body === null)
      box.append(el("p", "Header only · Message text unavailable.", "availability"));
    else if (n.body === "") box.append(el("p", "The archived message contains no text.", "muted"));
    else box.append(el("pre", n.body));
    root.append(box);
  }
  root.append(pager(data.page, data.page + 1 < data.pages, "More thread pages"));
  busy("");
  if (location.hash === "#n" + data.selected)
    requestAnimationFrame(() => $("n" + data.selected)?.scrollIntoView());
}
const route =
  location.pathname === "/thread"
    ? reader
    : location.pathname === "/collections"
      ? directory
      : home;
route().catch((error) => busy(error.message || "Could not read the local archive."));
