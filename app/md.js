/* 小型 Markdown 渲染器。先转义再加标签，所以题目和 AI 回答里的 HTML 都不会被执行。
   md(text, {base: 图片目录, links: false}) → HTML 字符串 */
(function () {
  "use strict";
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const ALERT = { TIP: ["大白话", "tip"], IMPORTANT: ["考试这样写", "imp"], WARNING: ["容易错", "warn"], NOTE: ["背景", "note"], CAUTION: ["小心", "warn"] };

  function inline(src, o) {
    const keep = [];
    const hold = (h) => "\u0001" + (keep.push(h) - 1) + "\u0002";
    let s = String(src).replace(/[\u0001\u0002]/g, "");
    s = s.replace(/(`+)([\s\S]*?[^`])\1(?!`)/g, (_, a, c) => hold("<code>" + esc(c.replace(/^ (.+) $/, "$1")) + "</code>"));
    s = s.replace(/\\([\\`*_{}\[\]()#+\-.!|<>~])/g, (_, c) => hold(esc(c)));
    s = s.replace(/<br\s*\/?>/gi, () => hold("<br>"));
    s = s.replace(/<a id="([\w-]+)"><\/a>/g, "");
    s = esc(s);
    s = s.replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g, (_, alt, u) => {
      u = u.replace(/^\.\.\//, "");
      if (!o.base || !/^img\/[\w.\/-]+$/.test(u) || u.includes("..")) return hold("<i>［图：" + alt + "］</i>");
      return hold('<a class="fig" href="' + o.base + u + '" target="_blank" rel="noopener"><img src="' + o.base + u + '" alt="' + alt + '" loading="lazy"></a>');
    });
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, u) => {
      const m = /^(?:\.\.\/)?(databases|memo|exercises)\.md#([\w-]+)$/.exec(u);
      if (m && o.link) return '<a href="' + hold(esc(o.link(m[1], m[2]))) + '">' + t + "</a>";
      if (/^https?:\/\/[^\s"']+$/.test(u) && o.links !== false) return '<a href="' + hold(u) + '" target="_blank" rel="noopener noreferrer">' + t + "</a>";
      return t;
    });
    s = s.replace(/\*\*(?=\S)([\s\S]*?\S)\*\*/g, "<b>$1</b>");
    s = s.replace(/(^|[^*\w])\*(?=[^\s*])([^*\n]*?[^\s*])\*(?![*\w])/g, "$1<i>$2</i>");
    s = s.replace(/~~(.+?)~~/g, "<s>$1</s>");
    for (let k = 0; k < 4 && s.includes("\u0001"); k++) s = s.replace(/\u0001(\d+)\u0002/g, (_, i) => keep[+i]);
    return s;
  }

  function splitRow(l) {
    l = l.trim().replace(/^\|/, "").replace(/\|$/, (m, i, a) => (a[i - 1] === "\\" ? m : ""));
    const out = [];
    let cur = "", tick = false;
    for (let i = 0; i < l.length; i++) {
      if (l[i] === "\\" && l[i + 1] === "|") { cur += tick ? "|" : "\\|"; i++; continue; }
      if (l[i] === "`") tick = !tick;
      if (l[i] === "|" && !tick) { out.push(cur.trim()); cur = ""; continue; }
      cur += l[i];
    }
    out.push(cur.trim());
    return out;
  }

  const isRow = (l) => l !== undefined && /\|/.test(l);
  const isSep = (l) => l !== undefined && /^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$/.test(l) && l.includes("-");
  const LI = /^(\s*)([-*+]|\d+[.)])\s+(.*)$/;

  function blocks(lines, o) {
    let h = "", i = 0;
    while (i < lines.length) {
      const l = lines[i];
      if (!l.trim()) { i++; continue; }
      let m = /^\s*(```+|~~~+)\s*([\w-]*)/.exec(l);
      if (m) {
        const ind = l.match(/^\s*/)[0].length, body = [];
        for (i++; i < lines.length && !lines[i].trim().startsWith(m[1]); i++) body.push(lines[i].slice(Math.min(ind, lines[i].match(/^\s*/)[0].length)));
        i++;
        h += '<pre class="code" data-lang="' + esc(m[2]) + '"><code>' + esc(body.join("\n")) + "</code></pre>";
        continue;
      }
      if ((m = /^(#{1,6})\s+(.*)$/.exec(l))) {
        const n = Math.min(6, m[1].length + (o.shift || 0));
        h += "<h" + n + ">" + inline(m[2], o) + "</h" + n + ">"; i++; continue;
      }
      if (/^\s*([-*_])(\s*\1){2,}\s*$/.test(l)) { h += "<hr>"; i++; continue; }
      if (/^\s*>/.test(l)) {
        const body = [];
        for (; i < lines.length && /^\s*>/.test(lines[i]); i++) body.push(lines[i].replace(/^\s*> ?/, ""));
        const a = /^\[!(\w+)\]\s*$/.exec(body[0]);
        if (a && ALERT[a[1]]) h += '<div class="box ' + ALERT[a[1]][1] + '"><p class="boxt">' + ALERT[a[1]][0] + "</p>" + blocks(body.slice(1), o) + "</div>";
        else h += "<blockquote>" + blocks(body, o) + "</blockquote>";
        continue;
      }
      if (isRow(l) && isSep(lines[i + 1])) {
        const head = splitRow(l);
        h += '<div class="tw"><table><thead><tr>' + head.map((c) => "<th>" + inline(c, o) + "</th>").join("") + "</tr></thead><tbody>";
        for (i += 2; i < lines.length && isRow(lines[i]) && lines[i].trim(); i++) {
          const r = splitRow(lines[i]);
          while (r.length < head.length) r.push("");
          h += "<tr>" + r.slice(0, head.length).map((c) => "<td>" + inline(c, o) + "</td>").join("") + "</tr>";
        }
        h += "</tbody></table></div>";
        continue;
      }
      if ((m = LI.exec(l))) {
        const ind = m[1].length, ord = /\d/.test(m[2]), items = [];
        const start = ord ? parseInt(m[2], 10) : 1;
        while (i < lines.length) {
          const x = LI.exec(lines[i]);
          if (x && x[1].length <= ind + 1 && /\d/.test(x[2]) === ord) { items.push([x[3]]); i++; continue; }
          if (!lines[i].trim()) {
            const nx = lines[i + 1];
            if (nx === undefined || !nx.trim()) break;
            const y = LI.exec(nx);
            if ((y && y[1].length <= ind + 1 && /\d/.test(y[2]) === ord) || nx.match(/^\s*/)[0].length > ind + 1) { items[items.length - 1].push(""); i++; continue; }
            break;
          }
          if (x && x[1].length <= ind) break;
          if (!x && lines[i].match(/^\s*/)[0].length <= ind && items[items.length - 1].slice(-1)[0] === "") break;
          if (/^\s{0,1}(#{1,6}\s|>|```)/.test(lines[i])) break;
          items[items.length - 1].push(lines[i]); i++;
        }
        const tag = ord ? "ol" : "ul";
        h += "<" + tag + (ord && start !== 1 ? ' start="' + start + '"' : "") + ">" + items.map((it) => {
          const rest = it.slice(1), w = Math.min(...rest.filter((r) => r.trim()).map((r) => r.match(/^\s*/)[0].length), 99);
          const body = [it[0], ...rest.map((r) => r.slice(w === 99 ? 0 : w))];
          const inner = blocks(body, o);
          return "<li>" + (/^<p>[\s\S]*<\/p>$/.test(inner) && inner.indexOf("</p>") === inner.length - 4 ? inner.slice(3, -4) : inner.replace(/^<p>([\s\S]*?)<\/p>/, "$1")) + "</li>";
        }).join("") + "</" + tag + ">";
        continue;
      }
      const para = [];
      for (; i < lines.length && lines[i].trim(); i++) {
        if (para.length && (/^\s*(```|~~~|>|#{1,6}\s)/.test(lines[i]) || LI.test(lines[i]) || (isRow(lines[i]) && isSep(lines[i + 1])))) break;
        para.push(lines[i]);
      }
      h += "<p>" + inline(para.map((x) => x.trimEnd()).join(o.br ? "<br>" : "\n"), o) + "</p>";
    }
    return h;
  }

  window.md = (s, o) => blocks(String(s || "").replace(/\r/g, "").split("\n"), o || {});
  window.mdi = (s, o) => inline(String(s || ""), o || {});
  window.esc = esc;
})();
