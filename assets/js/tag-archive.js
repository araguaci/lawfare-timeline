(function () {
  function slugify(value) {
    return String(value || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .trim()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-+|-+$/g, "");
  }

  function tagFromLocation() {
    const params = new URLSearchParams(window.location.search);
    if (params.get("t")) return slugify(params.get("t"));
    const parts = window.location.pathname.replace(/\/+$/, "").split("/");
    if (parts[1] === "tags" && parts[2] && parts[2] !== "index.html") {
      return slugify(decodeURIComponent(parts[2]));
    }
    return "";
  }

  function splitTags(raw) {
    return String(raw || "")
      .split(",")
      .map(function (item) {
        return item.trim();
      })
      .filter(Boolean);
  }

  function matchesTag(entry, wanted) {
    return splitTags(entry.tags).some(function (tag) {
      return slugify(tag) === wanted;
    });
  }

  function el(name, className, text) {
    const node = document.createElement(name);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function renderCloud(root, entries) {
    const counts = {};
    entries.forEach(function (entry) {
      splitTags(entry.tags).forEach(function (tag) {
        const slug = slugify(tag);
        if (!slug) return;
        if (!counts[slug]) counts[slug] = { label: tag, slug: slug, n: 0 };
        counts[slug].n += 1;
      });
    });
    const list = Object.keys(counts)
      .map(function (key) {
        return counts[key];
      })
      .filter(function (item) {
        return item.n > 1;
      })
      .sort(function (a, b) {
        return b.n - a.n || a.label.localeCompare(b.label, "pt-BR");
      });

    root.innerHTML = "";
    const wrap = el("div", "d-flex flex-wrap mx-xl-2");
    wrap.id = "tags";
    list.forEach(function (item) {
      const box = el("div");
      const link = el("a", "tag", item.label + " ");
      link.href = "/tags/" + encodeURIComponent(item.slug) + "/#tag-archive";
      link.appendChild(el("span", "text-muted", String(item.n)));
      box.appendChild(link);
      wrap.appendChild(box);
    });
    root.appendChild(wrap);
  }

  function renderList(root, wanted, entries) {
    const hits = entries.filter(function (entry) {
      return matchesTag(entry, wanted);
    });
    root.innerHTML = "";
    const info = (window.TAG_DESCRIPTIONS || {})[wanted];
    if (info) {
      const box = el("div", "border-start border-3 ps-3 mb-4");
      box.appendChild(el("h2", "fs-5 mb-2", info.nome));
      box.appendChild(el("p", "mb-1", info.descricao));
      const more = el("a", "small", "Definição completa na metodologia");
      more.href = "/methodology.html";
      box.appendChild(more);
      root.appendChild(box);
    }
    const heading = el("p", "text-muted mb-4");
    heading.textContent = hits.length
      ? hits.length + " postagens com a tag " + wanted
      : "Nenhuma postagem com a tag " + wanted;
    root.appendChild(heading);

    hits.forEach(function (entry) {
      const article = el("article", "mb-4");
      const title = el("h2", "fs-5");
      const link = el("a", "", entry.title || entry.url);
      link.href = entry.url;
      title.appendChild(link);
      article.appendChild(title);
      if (entry.snippet) {
        article.appendChild(el("p", "text-muted mb-1", entry.snippet));
      }
      if (entry.categories) {
        article.appendChild(el("div", "small text-muted", entry.categories));
      }
      root.appendChild(article);
    });
  }

  // The list is rendered after fetch, so the browser's native jump to
  // #tag-archive happens before the target has content. Re-apply it here.
  function scrollToArchive() {
    if (window.location.hash !== "#tag-archive") return;
    const target = document.getElementById("tag-archive");
    if (!target) return;
    window.requestAnimationFrame(function () {
      target.scrollIntoView({ block: "start" });
    });
  }

  function boot() {
    const root = document.getElementById("tag-archive");
    const cloud = document.getElementById("tags");
    if (!root && !cloud) return;
    const wanted = tagFromLocation();
    const title = document.querySelector(".dynamic-title, #tag-title");

    fetch("/assets/js/data/search.json")
      .then(function (res) {
        if (!res.ok) throw new Error("search.json " + res.status);
        return res.json();
      })
      .then(function (entries) {
        if (!Array.isArray(entries)) throw new Error("search.json inválido");
        if (wanted) {
          if (title) title.textContent = wanted;
          document.title = wanted + " | Tags | LAWFARE";
          if (cloud) cloud.hidden = true;
          const target = root || cloud.parentElement || document.body;
          if (!root) {
            const box = el("div");
            box.id = "tag-archive";
            target.insertBefore(box, cloud);
            renderList(box, wanted, entries);
          } else {
            renderList(root, wanted, entries);
          }
          scrollToArchive();
        } else if (root && !cloud) {
          renderCloud(root, entries);
        }
      })
      .catch(function (err) {
        const target = root || cloud || document.body;
        const p = el("p", "text-danger", "Não foi possível carregar as tags.");
        target.appendChild(p);
        console.error(err);
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
