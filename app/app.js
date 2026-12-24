/* 期末互动复习：计划、讲解、练习、背诵、模考、薄弱点、AI 教练。
   没有依赖，双击 index.html 就能用。进度只存在这个浏览器里。 */
(function () {
  "use strict";
  /* ---------- 小工具 ---------- */
  const $ = (s, r) => (r || document).querySelector(s);
  const REPO = "https://github.com/wwwkkx/final-review-coach";
  const DAY = 864e5, now = () => Date.now();
  const day0 = (t) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
  const plus = (n) => day0(now()) + n * DAY + 36e5 * 0;
  const pct = (x) => Math.round(x * 100) + "%";
  const sum = (a) => a.reduce((x, y) => x + y, 0);
  const num = (x) => String(Math.round(x * 100) / 100);
  function el(tag, at, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(at || {})) {
      if (v === null || v === undefined || v === false) continue;
      if (k === "html") e.innerHTML = v;
      else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
      else if (k === "value") e.value = v;
      else e.setAttribute(k, v === true ? "" : v);
    }
    for (const c of kids.flat(9)) if (c !== null && c !== undefined && c !== false) e.append(c.nodeType ? c : document.createTextNode(c));
    return e;
  }
  const btn = (t, f, cls, at) => el("button", { type: "button", class: "btn " + (cls || ""), onclick: f, ...(at || {}) }, t);
  const TYPES = { mc: "选择", sort: "分类", num: "手算", sa: "简答", sql: "手写 SQL", code: "写代码", draw: "画图" };
  const L = "ABCDEF";
  function toast(t) {
    const e = el("div", { class: "toast", role: "status" }, t);
    document.body.append(e); setTimeout(() => e.remove(), 2600);
  }
  async function copy(t) {
    try { await navigator.clipboard.writeText(t); toast("已复制"); return; } catch (e) { /* 旧浏览器或 file:// */ }
    const a = el("textarea", { class: "offs" }); a.value = t; document.body.append(a); a.select();
    let ok = false; try { ok = document.execCommand("copy"); } catch (e) { /* 下面处理 */ }
    a.remove();
    if (ok) toast("已复制"); else dialog("请手动复制", el("textarea", { rows: 14, readonly: true, value: t }));
  }
  function dialog(title, ...body) {
    const close = () => { bg.remove(); document.removeEventListener("keydown", key); };
    const key = (e) => { if (e.key === "Escape") close(); };
    const bg = el("div", { class: "dlgbg", onclick: (e) => { if (e.target === bg) close(); } }, el("div", { class: "dlg", role: "dialog", "aria-modal": "true", "aria-label": title }, el("div", { class: "row between" }, el("h2", {}, title), btn("关闭", close, "ghost")), ...body));
    document.body.append(bg); document.addEventListener("keydown", key);
    return close;
  }

  /* 自己的确认框：有些环境不让网页用系统的确认框 */
  const sure = (text, yes) => new Promise((ok) => {
    const close = dialog("请确认", el("p", {}, text), el("div", { class: "row" }, btn(yes, () => { ok(true); close(); }, "pri yes"), btn("取消", () => { ok(false); close(); })));
    const b = $(".dlg .yes"); if (b) b.focus();
  });

  /* ---------- 进度 ---------- */
  const SK = "frc.v1";
  let S = { v: 1, c: {}, set: {} }, canSave = true;
  try { const t = localStorage.getItem(SK); if (t) S = { ...S, ...JSON.parse(t) }; localStorage.setItem(SK + ".t", "1"); localStorage.removeItem(SK + ".t"); } catch (e) { canSave = false; }
  let timer = 0;
  function saveNow() { clearTimeout(timer); timer = 0; try { localStorage.setItem(SK, JSON.stringify(S)); canSave = true; } catch (e) { if (canSave) toast("这个浏览器不让保存进度，请用“导出进度”"); canSave = false; } }
  const save = () => { clearTimeout(timer); timer = setTimeout(saveNow, 250); };
  addEventListener("pagehide", () => { if (timer) saveNow(); });
  const st = (cid) => { const d = { q: {}, les: {}, memo: {}, mock: {}, hl: {}, txt: {}, aiq: [], chat: [], exam: "" }; const x = (S.c[cid] = S.c[cid] || {}); for (const k in d) if (x[k] === undefined) x[k] = d[k]; return x; };

  /* 记一次作答。错了明天再来；隔天连续对两次过关；过关后一星期再抽查一次。 */
  function record(cid, qid, frac) {
    const m = st(cid).q, s = m[qid] || (m[qid] = { n: 0, ok: 0 }), t = now();
    const again = s.at && day0(s.at) === day0(t);
    s.n++; if (s.n === 1) s.first = frac;
    s.last = frac; s.at = t;
    if (frac < 0.8) { s.weak = true; s.ok = 0; s.due = plus(1); }
    else if (s.weak) {
      if (!again) { s.ok++; if (s.ok >= 2) { s.weak = false; s.due = plus(7); } else s.due = plus(3); }
    } else if (s.due && s.due <= t) s.due = 0;
    save();
    return s;
  }
  const dueIds = (c) => Object.entries(st(c.id).q).filter(([i, s]) => s.due && s.due <= now() && c.qm[i]).sort((a, b) => a[1].last - b[1].last).map(([i]) => i);
  const weakIds = (c) => Object.entries(st(c.id).q).filter(([i, s]) => s.weak && c.qm[i]).map(([i]) => i);

  /* ---------- 课程 ---------- */
  function course(id) {
    const c = (window.COURSES || {})[id];
    if (!c) return null;
    if (!c.qm) {
      c.qm = {}; c.lm = {}; c.mm = {}; c.dbm = {};
      c.qs.forEach((q) => (c.qm[q.id] = q));
      c.mocks.forEach((m) => m.qs.forEach((q) => { c.qm[q.id] = q; q.mock = m.id; }));
      c.lessons.forEach((l) => (c.lm[l.id] = l));
      c.memo.forEach((m) => (c.mm[m.id] = m));
      c.dbs.forEach((d) => (c.dbm[d.id] = d));
      c.tn = {};
      c.topics.forEach((t) => { const l = c.lessons.filter((x) => x.topics.includes(t)).sort((a, b) => a.topics.length - b.topics.length)[0]; c.tn[t] = l ? l.title.split("：")[0] : t; });
      c.base = "courses/" + c.id + "/";
    }
    for (const q of st(id).aiq) c.qm[q.id] = q;
    return c;
  }
  const loaders = {};
  const loadJS = (src) => loaders[src] || (loaders[src] = new Promise((ok, no) => { const s = el("script", { src }); s.onload = ok; s.onerror = () => { delete loaders[src]; no(new Error("读不到 " + src)); }; document.head.append(s); }));
  const M = (c, s, o) => window.md(s, { base: c.base, shift: 1, link: (f, a) => (f === "databases" ? "#" + href(c.id, "db", a) : f === "memo" ? "#" + href(c.id, "memo", a) : "#" + href(c.id, "do", "one-" + a)), ...(o || {}) });
  const mk = (c, s, cls, o) => el("div", { class: "md " + (cls || ""), html: M(c, s, o) });

  function mastery(c, t) {
    /* 模考的题做过才算进来，这样考完能看到自己弱在哪里 */
    const m = st(c.id).q, qs = [...c.qs, ...st(c.id).aiq, ...c.mocks.flatMap((x) => x.qs).filter((q) => m[q.id])].filter((q) => q.topic === t);
    const d = qs.filter((q) => m[q.id]);
    const w = sum(d.map((q) => q.lv || 1));
    return { total: qs.length, done: d.length, acc: d.length ? sum(d.map((q) => (q.lv || 1) * m[q.id].last)) / w : 0, first: d.length ? sum(d.map((q) => m[q.id].first)) / d.length : 0, weak: qs.filter((q) => m[q.id] && m[q.id].weak).length };
  }
  function dayState(c, d, k) {
    const s = st(c.id);
    const parts = [...(d.lessons || []).map((x) => !!s.les[x]), ...d.qs.map((x) => !!s.q[x]), ...(d.memo || []).map((x) => !!(s.memo[x] && s.memo[x].days && s.memo[x].days.includes(k))), ...(d.mock ? [!!(s.mock[d.mock] && s.mock[d.mock].done)] : [])];
    return { n: parts.length, done: parts.filter(Boolean).length };
  }

  /* ---------- 路由 ---------- */
  const href = (...p) => p.filter((x) => x !== undefined && x !== null && x !== "").join("__");
  let route = [], leave = null;
  function go(...p) { const h = "#" + href(...p); if (location.hash === h) render(); else { route = p; try { location.hash = h; } catch (e) { render(); } } }
  const link = (t, p, cls) => el("a", { href: "#" + href(...p), class: cls || "" }, t);
  addEventListener("hashchange", () => render());

  const TABS = [["plan", "计划"], ["learn", "讲解"], ["quiz", "练习"], ["memo", "背诵"], ["mock", "模考"], ["weak", "薄弱点"], ["coach", "AI 教练"]];
  const VIEW = {};
  async function render() {
    if (leave) { leave(); leave = null; }
    route = decodeURIComponent(location.hash.slice(1)).split("__").filter(Boolean);
    const [cid, tab, arg] = route, app = $("#app"), nav = $("#nav");
    nav.innerHTML = "";
    if (cid && cid !== "setup" && (window.COURSE_INDEX || []).some((x) => x.id === cid)) {
      try { await loadJS("app/data/" + cid + ".js"); } catch (e) { app.replaceChildren(el("p", { class: "card" }, "读不到这门课的数据。请确认整个文件夹都下载完整了。")); return; }
      const c = course(cid), t = tab || "plan";
      const on = { do: "quiz", db: "quiz" }[t] || t;
      nav.append(el("div", { class: "tabs", role: "navigation", "aria-label": c.name }, TABS.map(([k, n]) => el("a", { href: "#" + href(cid, k), class: on === k ? "on" : "", "aria-current": on === k ? "page" : null }, n, k === "weak" && dueIds(c).length ? el("span", { class: "dot" }, String(dueIds(c).length)) : null))));
      $("#where").textContent = c.code + " " + c.name;
      document.title = c.name + " · 期末互动复习";
      app.replaceChildren((VIEW[t] || VIEW.plan)(c, arg));
    } else {
      $("#where").textContent = "";
      document.title = "期末互动复习";
      app.replaceChildren(cid === "setup" ? settings() : home());
    }
    if (!route.keep) scrollTo(0, 0);
  }

  /* ---------- 首页 ---------- */
  function home() {
    return el("div", {},
      el("div", { class: "hero" }, el("h1", {}, "期末互动复习"), el("p", {}, "两种用法：跟着排好的计划做固定题；或者接入自己的模型，让 AI 按你的错题来教。")),
      canSave ? null : el("p", { class: "box warn" }, "这个浏览器不让网页保存数据，关掉以后进度会不见。做完请到设置里导出进度。"),
      el("div", { class: "grid" }, window.COURSE_INDEX.map((x) => {
        const s = S.c[x.id], done = s && s.q ? Object.keys(s.q).length : 0;
        return el("a", { class: "card course", href: "#" + href(x.id, "plan") }, el("span", { class: "tag" }, x.code), el("h2", {}, x.name), el("p", { class: "mut" }, x.intro), el("p", { class: "small" }, `${x.n.days} 天计划 · ${x.n.lessons} 篇讲解 · ${x.n.qs} 道题 · ${x.n.mocks} 套模考`), done ? el("p", { class: "small ok" }, "做过 " + done + " 题") : null);
      })),
      el("p", { class: "mut small" }, "非官方的学生项目，和任何学校、老师无关。题目、公司和数据都是新编的；考试范围和形式以你自己的课程为准。 ", el("a", { href: REPO, target: "_blank", rel: "noopener" }, "源代码、说明文档和下载")));
  }

  /* ---------- 计划 ---------- */
  VIEW.plan = (c) => {
    const s = st(c.id), due = dueIds(c);
    const cur = Math.max(0, c.days.findIndex((d, k) => { const x = dayState(c, d, k); return x.done < x.n; }));
    const left = s.exam ? Math.round((day0(new Date(s.exam + "T00:00").getTime()) - day0(now())) / DAY) : null;
    const rest = c.days.filter((d, k) => { const x = dayState(c, d, k); return x.done < x.n; });
    const pace = left > 0 && rest.length ? `还有 ${rest.length} 天的内容，约 ${num(sum(rest.map((d) => d.min)) / 60 / left)} 小时一天。` : "";
    return el("div", {},
      el("div", { class: "card" }, el("h1", {}, c.code + " " + c.name), el("p", {}, c.intro), el("p", { class: "mut" }, "按这个题型结构练：" + c.exam),
        el("div", { class: "row" }, el("label", {}, "考试日期 ", el("input", { type: "date", value: s.exam, onchange: (e) => { s.exam = e.target.value; save(); render(); } })),
          left === null ? null : el("b", {}, left > 0 ? `还有 ${left} 天` : left === 0 ? "就是今天，加油" : "考完了"), el("span", { class: "mut" }, pace)),
        c.note ? mk(c, c.note, "box note") : null),
      due.length ? el("div", { class: "card hot row between" }, el("div", {}, el("b", {}, `先重做 ${due.length} 道到期的错题`), el("p", { class: "mut small" }, "每天都从这里开始，再学新的。")), btn("开始重做", () => go(c.id, "do", "due"), "pri")) : null,
      c.days.map((d, k) => dayCard(c, d, k, k === cur)));
  };
  function dayCard(c, d, k, open) {
    const s = st(c.id), x = dayState(c, d, k), qd = d.qs.filter((i) => s.q[i]).length;
    const li = (ok, a, b) => el("li", { class: ok ? "done" : "" }, el("span", { class: "tick", "aria-hidden": "true" }, ok ? "✓" : "○"), a, b ? el("span", { class: "mut small" }, " " + b) : null);
    return el("details", { class: "card day", open: open },
      el("summary", {}, el("span", { class: "dn" }, "第 " + (k + 1) + " 天"), el("b", {}, d.title), el("span", { class: "mut small" }, `约 ${d.min} 分钟`), el("span", { class: "bar", title: `${x.done}/${x.n}` }, el("i", { style: "width:" + (x.n ? (100 * x.done) / x.n : 0) + "%" }))),
      el("ul", { class: "todo" },
        (d.lessons || []).map((i) => li(s.les[i], link(c.lm[i].title, [c.id, "learn", i]), c.lm[i].min + " 分钟")),
        d.qs.length ? li(qd === d.qs.length, link(`做 ${d.qs.length} 道练习`, [c.id, "do", "day-" + (k + 1)]), qd ? `做了 ${qd} 道` : "") : null,
        d.mock ? li(s.mock[d.mock] && s.mock[d.mock].done, link(c.mocks.find((m) => m.id === d.mock).title, [c.id, "mock", d.mock]), "限时") : null,
        (d.memo || []).length ? el("li", { class: "sub" }, "默写：", d.memo.map((i, n) => { const m = s.memo[i], ok = m && m.days && m.days.includes(k); return [n ? "、" : "", el("a", { href: "#" + href(c.id, "memo", i + "--" + k), class: ok ? "done" : "" }, (ok ? "✓ " : "") + c.mm[i].title)]; })) : null));
  }

  /* ---------- 讲解 ---------- */
  VIEW.learn = (c, id) => {
    const s = st(c.id);
    if (!id || !c.lm[id]) {
      return el("div", {}, el("h1", {}, "讲解"), el("div", { class: "grid" }, c.lessons.map((l, i) => el("a", { class: "card", href: "#" + href(c.id, "learn", l.id) }, el("span", { class: "tag" }, "第 " + (i + 1) + " 课"), s.les[l.id] ? el("span", { class: "tag ok" }, "读过") : null, el("h3", {}, l.title), el("p", { class: "mut small" }, `约 ${l.min} 分钟`)))));
    }
    const l = c.lm[id], i = c.lessons.indexOf(l), body = mk(c, l.md, "lesson");
    const qs = c.qs.filter((q) => l.topics.includes(q.topic));
    setTimeout(() => marks(c, id, body), 0);
    return el("article", { class: "read" },
      el("p", { class: "mut small" }, link("全部讲解", [c.id, "learn"]), ` · 第 ${i + 1} 课 · 约 ${l.min} 分钟 · 选中文字可以标记`),
      el("h1", {}, l.title), body,
      el("div", { class: "card row" },
        btn(s.les[id] ? "✓ 读过了" : "读完了，去做题", () => { s.les[id] = now(); save(); if (qs.length) go(c.id, "do", "les-" + id); else render(); }, "pri"),
        btn("没看懂，问教练", () => { ask = { kind: "teach", topic: l.topics[0], note: "我刚读完《" + l.title + "》，这里没看懂：" }; go(c.id, "coach"); }),
        c.lessons[i + 1] ? link("下一课：" + c.lessons[i + 1].title, [c.id, "learn", c.lessons[i + 1].id]) : null));
  };
  /* 标记重点：存的是第几个字到第几个字 */
  function marks(c, id, box) {
    const hl = st(c.id).hl, orig = box.innerHTML;
    const paint = () => {
      box.innerHTML = orig;
      (hl[id] || []).forEach(([a, b], n) => {
        const w = document.createTreeWalker(box, NodeFilter.SHOW_TEXT), hit = [];
        let p = 0, t;
        while ((t = w.nextNode())) { const q = p + t.length; if (q > a && p < b) hit.push([t, Math.max(0, a - p), Math.min(t.length, b - p)]); p = q; }
        for (const [t2, x, y] of hit) { if (!t2.data.slice(x, y).trim()) continue; const mid = t2.splitText(x); mid.splitText(y - x); const m = el("mark", { "data-n": n, title: "点一下取消标记" }); mid.replaceWith(m); m.append(mid); }
      });
    };
    const at = (node, off) => { const r = document.createRange(); r.setStart(box, 0); r.setEnd(node, off); return r.toString().length; };
    let tip = null;
    const hide = () => { if (tip) { tip.remove(); tip = null; } };
    const up = () => setTimeout(() => {
      hide();
      const g = getSelection();
      if (!g || !g.rangeCount || g.isCollapsed) return;
      const r = g.getRangeAt(0);
      if (!box.contains(r.startContainer) || !box.contains(r.endContainer)) return;
      const a = at(r.startContainer, r.startOffset), b = at(r.endContainer, r.endOffset);
      if (b - a < 1) return;
      const q = r.getBoundingClientRect ? r.getBoundingClientRect() : { left: 0, bottom: 0 };
      tip = btn("标记", () => { (hl[id] = hl[id] || []).push([a, b]); save(); g.removeAllRanges(); hide(); paint(); }, "pri tip");
      tip.style.left = Math.max(8, q.left + scrollX) + "px"; tip.style.top = q.bottom + scrollY + 8 + "px";
      tip.addEventListener("mousedown", (e) => e.preventDefault());
      document.body.append(tip);
    }, 10);
    box.addEventListener("click", (e) => { const m = e.target.closest && e.target.closest("mark"); if (m && getSelection().isCollapsed) { hl[id].splice(+m.dataset.n, 1); save(); paint(); } });
    document.addEventListener("mouseup", up); document.addEventListener("touchend", up);
    const old = leave;
    leave = () => { if (old) old(); hide(); document.removeEventListener("mouseup", up); document.removeEventListener("touchend", up); };
    paint();
  }

  /* ---------- 练习 ---------- */
  VIEW.quiz = (c) => {
    const s = st(c.id);
    const blk = (n, ts) => el("section", {}, el("h2", {}, n), el("div", { class: "grid" }, ts.map((t) => {
      const m = mastery(c, t);
      return el("div", { class: "card" }, el("h3", {}, c.tn[t]), el("p", { class: "mut small" }, `做了 ${m.done}/${m.total}` + (m.done ? `，现在答对 ${pct(m.acc)}` : "")), el("div", { class: "row" }, btn(m.done && m.done < m.total ? "接着做" : "开始", () => go(c.id, "do", "topic-" + t), "pri"), m.weak ? btn(`错过的 ${m.weak} 题`, () => go(c.id, "do", "weak-" + t)) : null));
    })));
    return el("div", {}, el("h1", {}, "练习"),
      el("div", { class: "row" }, dueIds(c).length ? btn(`重做到期的 ${dueIds(c).length} 题`, () => go(c.id, "do", "due"), "pri") : null, btn("随机 10 题", () => go(c.id, "do", "rand")), s.aiq.length ? btn(`AI 出的 ${s.aiq.length} 题`, () => go(c.id, "do", "ai")) : null, c.dbs.length ? link("练习用的数据表", [c.id, "db"]) : null),
      c.sections.map(([n, ts]) => blk(n, ts)));
  };
  function queue(c, key) {
    const s = st(c.id), m = /^(day|topic|weak|les|one)-(.+)$/.exec(key) || [];
    if (key === "due") return ["到期的错题", dueIds(c)];
    if (key === "weak") return ["全部错题", weakIds(c)];
    if (key === "ai") return ["AI 出的题", s.aiq.map((q) => q.id)];
    if (key === "rand") return ["随机 10 题", c.qs.map((q) => [Math.random() + (s.q[q.id] ? 0.5 : 0), q.id]).sort((a, b) => a[0] - b[0]).slice(0, 10).map((x) => x[1])];
    if (m[1] === "day" && c.days[m[2] - 1]) return [`第 ${m[2]} 天的练习`, c.days[m[2] - 1].qs];
    if (m[1] === "topic") return [c.tn[m[2]] || m[2], c.qs.filter((q) => q.topic === m[2]).map((q) => q.id)];
    if (m[1] === "weak") return [(c.tn[m[2]] || m[2]) + "：错过的题", weakIds(c).filter((i) => c.qm[i].topic === m[2])];
    if (m[1] === "les" && c.lm[m[2]]) return [c.lm[m[2]].title, c.qs.filter((q) => c.lm[m[2]].topics.includes(q.topic)).map((q) => q.id)];
    if (m[1] === "one" && c.qm[m[2]]) return ["练习", [m[2]]];
    return ["练习", []];
  }
  VIEW.do = (c, key) => {
    const s = st(c.id), [title, ids] = queue(c, key || "");
    if (!ids.length) return el("div", { class: "card" }, el("h1", {}, title), el("p", {}, key === "due" ? "没有到期的错题了。" : "这里还没有题。"), link("回到计划", [c.id, "plan"]));
    const redo = key === "due" || key === "weak" || /^weak-/.test(key);
    let i = redo ? 0 : Math.max(0, ids.findIndex((x) => !s.q[x]));
    const res = {}, box = el("div", {}), dots = el("div", { class: "dots" });
    const paint = () => {
      dots.replaceChildren(...ids.map((x, n) => { const r = res[x] !== undefined ? res[x] : redo ? undefined : s.q[x] && s.q[x].last; return el("button", { type: "button", class: "d " + (n === i ? "cur " : "") + (r === undefined ? "" : r >= 0.8 ? "ok" : r > 0 ? "half" : "bad"), "aria-label": `第 ${n + 1} 题`, onclick: () => { i = n; show(); } }, String(n + 1)); }));
    };
    const show = () => {
      paint();
      const q = c.qm[ids[i]];
      box.replaceChildren(question(c, q, { onDone: (f) => { res[q.id] = f; paint(); } }),
        el("div", { class: "row between" }, btn("上一题", () => { i--; show(); }, "", { disabled: i === 0 }), el("span", { class: "mut" }, `${i + 1} / ${ids.length}`),
          i < ids.length - 1 ? btn("下一题", () => { i++; show(); scrollTo(0, 0); }, "pri") : btn("做完了", finish, "pri")));
    };
    const finish = () => {
      const v = Object.values(res);
      box.replaceChildren(el("div", { class: "card" }, el("h2", {}, "这一组做完了"), v.length ? el("p", {}, `这次做了 ${v.length} 题，答对 ${v.filter((x) => x >= 0.8).length} 题。错的明天会再出现。`) : el("p", {}, "这次没有新的作答。"), el("div", { class: "row" }, btn("回到计划", () => go(c.id, "plan"), "pri"), btn("看薄弱点", () => go(c.id, "weak")))));
    };
    show();
    return el("div", { class: "read" }, el("h1", {}, title), dots, box);
  };
  VIEW.db = (c, id) => {
    setTimeout(() => { const e = id && document.getElementById("db-" + id); if (e) e.scrollIntoView(); }, 0);
    return el("div", {}, el("h1", {}, "练习用的数据表"), el("p", { class: "mut" }, "全部是编出来的数据。"), c.dbs.map((d) => el("section", { id: "db-" + d.id, class: "card" }, el("h2", {}, d.id + "　" + d.title), dbTables(d))));
  };
  const tbl = (cols, rows) => el("div", { class: "tw" }, el("table", {}, el("thead", {}, el("tr", {}, cols.map((x) => el("th", {}, x)))), el("tbody", {}, rows.map((r) => el("tr", {}, r.map((x) => el("td", {}, x === null ? "NULL" : String(x))))))));
  const dbTables = (d) => el("div", { class: "dbs" }, d.tables.map((t) => el("div", {}, el("b", {}, t.name), tbl(t.cols, t.rows))));

  /* ---------- 一道题 ---------- */
  /* ctx: {mock:{ans, locked}, onDone(得分比例)}；mock 时不显示对错，只存答案 */
  function question(c, q, ctx) {
    const mock = ctx.mock, s = st(c.id), prev = s.q[q.id];
    const fold = (t, md, cls) => md ? el("details", { class: "fold " + (cls || "") }, el("summary", {}, t), mk(c, md)) : null;
    const head = el("div", { class: "qh" }, el("h2", {}, q.title), el("p", { class: "small mut" }, [TYPES[q.t], q.marks !== 1 || mock ? num(q.marks) + " 分" : "", "难度 " + "★".repeat(q.lv || 1), q.ai ? "AI 出的题" : "", !mock && prev ? (prev.weak ? "错过，还没过关" : "做过") : ""].filter(Boolean).join(" · ")));
    const body = el("div", {}, q.en ? mk(c, q.en, "en") : null, q.stem ? mk(c, q.stem) : null, q.setup ? mk(c, q.setup) : null, fold("中文翻译", q.zh), q.info ? el("div", { class: "box note" }, el("p", { class: "boxt" }, "背景"), mk(c, q.info)) : null, q.db && c.dbm[q.db] ? el("details", { class: "fold", open: true }, el("summary", {}, "数据表"), dbTables(c.dbm[q.db])) : null);
    const out = el("div", { class: "out", "aria-live": "polite" });
    const done = (f, note) => { if (mock) return; const r = record(c.id, q.id, f); if (r.weak && f >= 0.8) out.append(el("p", { class: "small mut" }, r.ok ? "对了一次，三天后再确认一次。" : "今天对了，明天再确认一次才算。")); if (note) out.append(note); ctx.onDone && ctx.onDone(f); };
    const wrong = () => btn("没懂，问教练", () => { ask = { kind: "teach", topic: q.topic, note: `这道题我没懂：${q.title}\n${q.en || q.stem || ""}`, qid: q.id }; go(c.id, "coach"); }, "ghost");
    const hints = mock ? null : el("div", {}, fold("提示 1：用什么", q.h1), fold("提示 2：骨架", q.h2));
    let main;
    if (q.t === "mc") {
      let sel = mock ? mock.ans[q.id] : undefined, over = false;
      const bs = q.opts.map((o, k) => el("button", { type: "button", class: "opt", onclick: () => pick(k) }, el("span", { class: "k" }, L[k]), el("span", { class: "md", html: window.mdi(o, { base: c.base }).replace(/\n/g, "<br>") })));
      const mark = () => bs.forEach((b, k) => { b.classList.toggle("sel", k === sel); b.setAttribute("aria-pressed", k === sel ? "true" : "false"); if (over) { b.disabled = true; b.classList.toggle("right", k === q.ans); b.classList.toggle("wrong", k === sel && k !== q.ans); } });
      const reveal = () => { over = true; mark(); out.replaceChildren(el("div", { class: "box " + (sel === q.ans ? "good" : "warn") }, el("p", { class: "boxt" }, sel === q.ans ? "对了" : `正确答案是 ${L[q.ans]}` + (sel === undefined ? "，这题没选" : `，你选了 ${L[sel]}`)), mk(c, q.why), wrong())); };
      const pick = (k) => { if (over || (mock && mock.locked)) return; sel = k; if (mock) { mock.ans[q.id] = k; mock.save(); mark(); return; } reveal(); done(k === q.ans ? 1 : 0); };
      if (mock && mock.locked) reveal(); else mark();
      main = el("div", { class: "opts" }, bs);
    } else if (q.t === "sort") {
      const a = (mock && mock.ans[q.id]) || [];
      const sels = q.items.map(([t], n) => el("select", { "aria-label": t, onchange: (e) => { a[n] = e.target.value === "" ? undefined : +e.target.value; if (mock) { mock.ans[q.id] = a; mock.save(); } } }, el("option", { value: "" }, "选一个"), q.cats.map((x, k) => el("option", { value: k, selected: a[n] === k }, x))));
      const rows = q.items.map(([t], n) => el("div", { class: "srow" }, el("span", { class: "md", html: window.mdi(t, { base: c.base }) }), sels[n]));
      const reveal = () => { rows.forEach((r, n) => { const ok = a[n] === q.items[n][1]; r.classList.add(ok ? "right" : "wrong"); sels[n].disabled = true; if (!ok) r.append(el("b", { class: "fixed" }, "→ " + q.cats[q.items[n][1]])); }); out.replaceChildren(el("div", { class: "box note" }, el("p", { class: "boxt" }, `对了 ${q.items.filter((x, n) => a[n] === x[1]).length} / ${q.items.length}`), mk(c, q.why || ""), wrong())); };
      const b = btn("对答案", () => { if (q.items.some((x, n) => a[n] === undefined)) { toast("还有没选的"); return; } b.remove(); reveal(); done(q.items.filter((x, n) => a[n] === x[1]).length / q.items.length); }, "pri");
      main = el("div", {}, rows, mock ? null : b);
      if (mock && mock.locked) reveal();
    } else if (q.t === "num") {
      const a = (mock && mock.ans[q.id]) || [];
      const ins = q.key.map(([n], k) => el("input", { type: "text", inputmode: "decimal", autocomplete: "off", "aria-label": n || "答案", value: a[k] || "", oninput: (e) => { a[k] = e.target.value; if (mock) { mock.ans[q.id] = a; mock.save(); } } }));
      const good = (k) => numOK(a[k], q.key[k]);
      const reveal = () => { ins.forEach((e, k) => { e.disabled = true; e.classList.add(good(k) ? "right" : "wrong"); if (!good(k)) e.after(el("b", { class: "fixed" }, "→ " + q.key[k][1])); }); out.replaceChildren(el("div", { class: "box note" }, el("p", { class: "boxt" }, `对了 ${q.key.filter((x, k) => good(k)).length} / ${q.key.length}`), mk(c, q.why || q.model), wrong())); };
      const b = btn("对答案", () => { if (q.key.some((x, k) => !String(a[k] || "").trim())) { toast("还有空着的格子"); return; } b.remove(); reveal(); done(q.key.filter((x, k) => good(k)).length / q.key.length); }, "pri");
      main = el("div", {}, el("div", { class: "nums" }, q.key.map(([n], k) => el("label", {}, el("span", {}, n || "答案"), ins[k]))), mock ? null : b);
      if (mock && mock.locked) reveal();
    } else main = written(c, q, ctx, out, done);
    return el("section", { class: "card q", id: "q-" + q.id }, head, body, hints, main, out);
  }
  function numOK(v, [, x, tol]) {
    const t = String(v === undefined ? "" : v).replace(/[，,\s$￥¥%％]/g, "").replace(/[−–]/g, "-");
    if (!/^-?\d*\.?\d+(\/\d+)?$/.test(t)) return false;
    const p = t.split("/"), y = p.length > 1 ? p[0] / p[1] : +t;
    return Math.abs(y - x) <= tol + 1e-9;
  }

  /* 简答、画图、SQL、代码：先写，再按得分点自己打分，也可以交给 AI */
  function written(c, q, ctx, out, done) {
    const mock = ctx.mock, s = st(c.id), locked = mock && mock.locked;
    const v = mock ? (mock.ans[q.id] = mock.ans[q.id] || { t: "" }) : { t: s.txt[q.id] || "" };
    let imgs = [];
    const ta = el("textarea", { rows: q.t === "draw" ? 3 : q.t === "sa" ? 8 : 10, class: q.t === "sql" || q.t === "code" ? "mono" : "", spellcheck: q.t === "sa" ? "true" : "false", placeholder: { draw: "建议画在纸上，再拍照。也可以用文字写下你的图里有哪些东西。", sql: "在这里写 SQL，或先写在纸上再打进来", code: "可以在 Jupyter 里写，再贴到这里", sa: "用英文写。也可以写在纸上，拍照给 AI 批改" }[q.t], disabled: locked, oninput: () => { v.t = ta.value; if (mock) mock.save(); else { s.txt[q.id] = ta.value; save(); } }, onkeydown: (e) => { if (e.key === "Tab" && ta.classList.contains("mono") && !e.shiftKey) { e.preventDefault(); ta.setRangeText("    ", ta.selectionStart, ta.selectionEnd, "end"); ta.dispatchEvent(new Event("input")); } } });
    ta.value = v.t;
    const thumbs = el("div", { class: "thumbs" });
    const file = el("input", { type: "file", accept: "image/*", multiple: true, class: "offs", "aria-label": "加照片", onchange: async (e) => { for (const f of [...e.target.files].slice(0, 4 - imgs.length)) { try { imgs.push(await shrink(f)); } catch (x) { toast("读不了这张照片"); } } e.target.value = ""; paintT(); } });
    const paintT = () => thumbs.replaceChildren(...imgs.map((d, k) => el("span", { class: "th" }, el("img", { src: d, alt: "照片 " + (k + 1) }), btn("移除", () => { imgs.splice(k, 1); paintT(); }, "ghost"))));
    const res = el("div", {});
    const pts = q.pts && q.pts.length ? q.pts : [[q.marks || 1, q.t === "sql" ? "结果和参考答案一样" : "和参考答案意思一样"]];
    const full = sum(pts.map((p) => p[0]));
    const got = (mock ? v.got : null) || pts.map(() => 0);
    let shown = false;
    const showModel = () => {
      shown = true;
      const tot = el("b", {}), rows = pts.map(([m, t], k) => {
        const i = el("input", { type: "number", min: 0, max: m, step: 0.5, value: got[k], "aria-label": "得分", oninput: () => { got[k] = Math.max(0, Math.min(m, +i.value || 0)); upd(); } });
        return el("div", { class: "prow" }, btn("✓", () => { i.value = got[k] = got[k] === m ? 0 : m; upd(); }, "ck", { "aria-label": "拿到这一点" }), i, el("span", { class: "mut" }, "/ " + num(m)), el("span", { class: "md", html: window.mdi(t, { base: c.base }) }));
      });
      const upd = () => { rows.forEach((r, k) => { r.classList.toggle("right", got[k] >= pts[k][0]); r.querySelector("input").value = got[k]; }); tot.textContent = `${num(sum(got))} / ${num(full)}`; if (mock) { v.got = got.slice(); mock.save(); ctx.onDone && ctx.onDone(sum(got) / full); } };
      upd(); showModel.upd = upd;
      const b = mock ? null : btn("记下这个分数", () => { b.remove(); done(sum(got) / full); toast("记下了"); }, "pri");
      out.replaceChildren(...[aiBox, el("div", { class: "box imp" }, el("p", { class: "boxt" }, "参考答案"), mk(c, q.model)), q.out && q.t !== "sa" && q.t !== "draw" ? el("details", { class: "fold" }, el("summary", {}, "运行结果"), mk(c, q.out)) : null, q.why ? el("div", { class: "box tip" }, el("p", { class: "boxt" }, "为什么"), mk(c, q.why)) : null, el("div", { class: "box note" }, el("p", { class: "boxt" }, "对照得分点，自己打分"), rows, el("p", {}, "得分 ", tot), b)].filter(Boolean));
    };
    const aiBox = el("div", {});
    const grade = async (e) => {
      if (!ta.value.trim() && !imgs.length) { toast("先写答案，或加一张照片"); return; }
      const text = P.grade(c, q, pts, full, ta.value);
      if (!AI.ready()) { copy(text); dialog("还没有接入模型", el("p", {}, "批改用的提示词已经复制好了，可以贴到任何 AI 聊天里，照片也一起发过去。"), el("p", {}, "想在这里直接批改，请先接入模型。"), btn("去接入", () => { document.querySelectorAll(".dlgbg").forEach((x) => x.remove()); go("setup"); }, "pri")); return; }
      const b = e.currentTarget, stop = busy(aiBox, "正在批改"); b.disabled = true;
      if (!shown) out.replaceChildren(aiBox);
      try {
        const j = await AI.askJSON({ system: P.system(c, q.topic), messages: [{ role: "user", text, images: imgs }], signal: stop.signal }, (x) => Array.isArray(x.points) && x.points.length > 0);
        pts.forEach((p, k) => { const x = j.points[k] || {}; got[k] = Math.max(0, Math.min(p[0], Math.round((+x.got || 0) * 2) / 2)); });
        stop();
        if (mock && !locked) return;
        showModel();
        aiBox.replaceChildren(el("div", { class: "box good" }, el("p", { class: "boxt" }, `AI 批改：${num(sum(got))} / ${num(full)}`), j.read ? el("details", { class: "fold" }, el("summary", {}, "从照片读到的内容（看看有没有读错）"), mk(c, String(j.read), "", AO)) : null, el("ul", {}, pts.map((p, k) => el("li", {}, el("b", {}, `${num(got[k])}/${num(p[0])} `), String((j.points[k] || {}).note || p[1])))), j.good ? el("p", {}, String(j.good)) : null, j.fix ? el("div", {}, el("b", {}, "改对以后："), mk(c, String(j.fix), "", AO)) : null, j.tip ? el("p", {}, el("b", {}, "下次："), String(j.tip)) : null, el("p", { class: "small mut" }, "AI 也会批错。觉得不对，就在下面改分数。")));
      } catch (x) { stop(); aiBox.replaceChildren(fail(x)); }
      b.disabled = false;
    };
    const acts = el("div", { class: "row" },
      q.t === "sql" && !locked ? btn("运行看结果", () => runSQL(c, q, ta.value, res, false)) : null,
      q.t === "sql" && (!mock || locked) ? btn("和参考结果比", async () => { const ok = await runSQL(c, q, ta.value, res, true); if (ok !== null && !mock) { if (ok) pts.forEach((p, k) => (got[k] = p[0])); showModel(); } }, "pri") : null,
      !mock ? btn("看参考答案", async () => { if (!ta.value.trim() && !imgs.length && q.t !== "draw" && !(await sure("还没写答案。先写再看，记得比较牢。真的要看吗？", "写在纸上了，看答案"))) return; showModel(); }, q.t === "sql" ? "" : "pri") : null,
      !mock || locked ? btn(AI.ready() ? "让 AI 批改" : "复制给 AI 批改", grade) : null,
      !mock || locked ? el("label", { class: "btn ghost" }, "加照片", file) : null);
    if (locked) setTimeout(showModel, 0);
    return el("div", {}, ta, thumbs, acts, res);
  }
  function shrink(f) {
    return new Promise((ok, no) => {
      const u = URL.createObjectURL(f), im = new Image();
      im.onload = () => { const k = Math.min(1, 1600 / Math.max(im.width, im.height)), cv = el("canvas", { width: Math.round(im.width * k), height: Math.round(im.height * k) }); const g = cv.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, cv.width, cv.height); g.drawImage(im, 0, 0, cv.width, cv.height); URL.revokeObjectURL(u); ok(cv.toDataURL("image/jpeg", 0.85)); };
      im.onerror = no; im.src = u;
    });
  }

  /* ---------- 在浏览器里跑 SQL ---------- */
  let SQL = null;
  async function sqlDB(d) {
    if (!SQL) { await loadJS("app/vendor/sql-wasm-inline.js"); SQL = await window.initSqlJs(); }
    const db = new SQL.Database(); db.run(d.sql); return db;
  }
  function execSQL(db, sql) {
    const v = /^\s*CREATE\s+(?:OR\s+REPLACE\s+)?VIEW\s+(\w+)/i.exec(sql);
    if (v) { db.run(sql.replace(/^\s*CREATE\s+OR\s+REPLACE/i, "CREATE")); sql = "SELECT * FROM " + v[1]; }
    const stm = db.prepare(sql), rows = [], cols = stm.getColumnNames();
    while (stm.step()) rows.push(stm.get());
    stm.free();
    return { cols, rows };
  }
  const cell = (x) => (x === null ? "NULL" : typeof x === "number" ? String(Math.round(x * 100) / 100) : String(x));
  function sameSQL(a, b, ordered) {
    if (a.cols.length !== b.cols.length) return `你的结果有 ${a.cols.length} 列，参考答案有 ${b.cols.length} 列`;
    if (a.rows.length !== b.rows.length) return `你的结果有 ${a.rows.length} 行，参考答案有 ${b.rows.length} 行`;
    const k = (r) => r.rows.map((x) => x.map(cell).join("\u0001")), x = k(a), y = k(b);
    if (ordered ? x.every((t, i) => t === y[i]) : x.slice().sort().join("\u0002") === y.slice().sort().join("\u0002")) return "";
    return ordered && x.slice().sort().join("\u0002") === y.slice().sort().join("\u0002") ? "内容都对，次序不对，看看 ORDER BY" : "行数对，里面有数字或文字不一样";
  }
  async function runSQL(c, q, sql, box, cmp) {
    if (!sql.trim()) { toast("先写 SQL"); return null; }
    box.replaceChildren(el("p", { class: "mut" }, "正在运行"));
    let d1, d2;
    try { d1 = await sqlDB(c.dbm[q.db]); } catch (e) { box.replaceChildren(el("p", { class: "box warn" }, "这里开不了数据库：" + e.message + "。可以直接看参考答案和运行结果。")); return null; }
    try {
      const a = execSQL(d1, sql); let note = null, ok = true;
      if (cmp) { d2 = await sqlDB(c.dbm[q.db]); const m = sameSQL(a, execSQL(d2, q.sql), /\bORDER\s+BY\b/i.test(q.sql)); ok = !m; note = el("p", { class: "box " + (ok ? "good" : "warn") }, ok ? "结果和参考答案一样。" : m + "。"); }
      box.replaceChildren(...[note, a.rows.length ? tbl(a.cols, a.rows.map((r) => r.map(cell))) : el("p", { class: "mut" }, "0 行")].filter(Boolean));
      return ok;
    } catch (e) { box.replaceChildren(el("p", { class: "box warn" }, "SQL 报错：" + e.message)); return cmp ? false : null; } finally { if (d1) d1.close(); if (d2) d2.close(); }
  }

  /* ---------- 背诵 ---------- */
  let memoMode = "full";
  VIEW.memo = (c, arg) => {
    const s = st(c.id), [id, dk] = (arg || "").split("--");
    const modes = [["full", "全文"], ["key", "只露关键词"], ["zh", "只看中文"], ["write", "默写"]];
    const list = id && c.mm[id] ? [c.mm[id]] : c.memo;
    const box = el("div", {});
    const paint = () => {
      bar.replaceChildren(...modes.map(([k, n]) => btn(n, () => { memoMode = k; paint(); }, memoMode === k ? "pri" : "", { "aria-pressed": memoMode === k ? "true" : "false" })));
      box.replaceChildren(...list.map((m) => card(m)));
    };
    const bold = (t) => [...t.matchAll(/\*\*(.+?)\*\*/g)].map((x) => x[1]);
    const card = (m) => {
      const en = (t) => el("span", { class: "md", html: window.mdi(t) });
      const row = (ln) => {
        if (memoMode === "full") return el("div", { class: "mrow" }, en(ln[0]), el("p", { class: "mut" }, ln[1], ln[2] ? el("span", { class: "small" }, "（" + ln[2] + "）") : null));
        const b = el("button", { type: "button", class: "mrow peek", onclick: () => b.classList.toggle("open") });
        if (memoMode === "key") { const e = en(ln[0]); e.classList.add("blank"); b.append(e, el("p", { class: "mut" }, ln[1])); }
        else b.append(el("p", {}, ln[1]), el("div", { class: "hid" }, en(ln[0])));
        return b;
      };
      let inner;
      if (memoMode === "write") {
        const ta = el("textarea", { rows: Math.min(14, m.lines.length * 2 + 2), placeholder: "合上资料，把每个得分点写出来，用英文" }), out = el("div", {});
        inner = [ta, el("div", { class: "row" }, btn("对照", () => {
          const n = (t) => t.toLowerCase().replace(/[^a-z0-9\u4e00-\u9fff]+/g, " ").trim(), w = " " + n(ta.value) + " ";
          let hit = 0, all = 0;
          const rows = m.lines.map((ln) => { const ks = bold(ln[0]).map((k) => { const ok = !!n(k) && w.includes(" " + n(k) + " "); all++; hit += ok; return el("span", { class: "kw " + (ok ? "ok" : "no") }, k); }); return el("div", { class: "mrow" }, en(ln[0]), el("p", {}, ks)); });
          out.replaceChildren(el("p", {}, el("b", {}, `关键词写出 ${hit} / ${all}`), "，换个说法也算对，自己看一眼。"), ...rows);
          mark(m, all ? hit / all : 1);
        }, "pri")), out];
      } else inner = [...m.lines.map(row), btn("我背出来了", () => { mark(m, 1); toast("记下了"); })];
      return el("section", { class: "card", id: "m-" + m.id }, el("h2", {}, m.title), m.ask ? el("p", { class: "en" }, "题目这样问：", el("i", {}, m.ask)) : null, inner, m.hook ? el("p", { class: "box tip" }, "怎么记：" + m.hook) : null);
    };
    const mark = (m, f) => { const x = s.memo[m.id] || (s.memo[m.id] = { n: 0, days: [] }); x.n++; x.last = f; x.at = now(); if (dk !== undefined && !x.days.includes(+dk)) x.days.push(+dk); save(); };
    const bar = el("div", { class: "row" });
    paint();
    return el("div", { class: "read" }, el("h1", {}, "背诵"), id ? el("p", {}, link("全部卡片", [c.id, "memo"]), dk !== undefined ? [" · ", link("回到计划", [c.id, "plan"])] : null) : el("p", { class: "mut" }, "粗体是得分词。先看全文弄懂，再一级一级往下遮。"), bar, box);
  };

  /* ---------- 模考 ---------- */
  VIEW.mock = (c, id) => {
    const s = st(c.id), m = c.mocks.find((x) => x.id === id);
    if (!m) return el("div", {}, el("h1", {}, "模考"), el("div", { class: "grid" }, c.mocks.map((x) => { const r = s.mock[x.id]; return el("a", { class: "card", href: "#" + href(c.id, "mock", x.id) }, el("h2", {}, x.title), el("p", { class: "mut" }, `${x.minutes} 分钟 · ${x.qs.length} 题 · ${num(x.total || sum(x.qs.map((q) => q.marks)))} 分`), r ? el("p", { class: "small ok" }, r.done ? "上次 " + num(score(c, x).got) + " 分" : "做到一半") : null); })));
    const r = s.mock[id], root = el("div", { class: "read" });
    if (!r) {
      root.append(el("div", { class: "card" }, el("h1", {}, m.title), el("p", {}, m.intro), el("ul", {}, el("li", {}, `时间 ${m.minutes} 分钟，满分 ${num(m.total || sum(m.qs.map((q) => q.marks)))} 分`), el("li", {}, m.rules), el("li", {}, "交卷以前不显示对错。关掉网页，时间照样走，答案会留着。")), btn("开始计时", () => { s.mock[id] = { start: now(), ans: {} }; saveNow(); render(); }, "pri")));
      return root;
    }
    const mk2 = { ans: r.ans, locked: !!r.done, save };
    const clock = el("b", { class: "clock" }), sc = el("span", {});
    const tick = () => { const t = m.minutes * 60 - Math.floor((now() - r.start) / 1000), a = Math.abs(t); clock.textContent = (t < 0 ? "超时 " : "") + [Math.floor(a / 3600), Math.floor(a / 60) % 60, a % 60].map((x) => String(x).padStart(2, "0")).join(":"); clock.classList.toggle("late", t < 0); };
    const upd = () => { const x = score(c, m); sc.replaceChildren(el("b", {}, `得分 ${num(x.got)} / ${num(x.max)}`), x.left ? el("span", { class: "mut small" }, `　还有 ${x.left} 题等你对照得分点打分`) : null); };
    const bar = el("div", { class: "mbar row between" });
    if (r.done) { upd(); bar.append(sc, btn("重做一次", async () => { if (await sure("会清掉这次的答案和分数，确定吗？", "清掉重做")) { delete s.mock[id]; saveNow(); render(); } }, "ghost")); } else {
      tick(); const iv = setInterval(tick, 1000); leave = () => clearInterval(iv);
      bar.append(clock, btn("交卷", async () => {
        const un = m.qs.filter((q) => { const a = r.ans[q.id]; return a === undefined || (Array.isArray(a) ? !a.length : typeof a === "object" && !a.t); }).length;
        if (!(await sure((un ? `还有 ${un} 题没写（写在纸上的不用管）。` : "") + "交卷后就不能再改，确定吗？", "确定交卷"))) return;
        r.done = now();
        for (const q of m.qs) { const f = auto(q, r.ans[q.id]); if (f !== null) record(c.id, q.id, f); }
        saveNow(); render();
      }, "pri"));
    }
    root.append(el("h1", {}, m.title), bar);
    if (m.case) root.append(el("div", { class: "card" }, el("h2", {}, "案例"), mk(c, m.case, "en"), m.case_zh ? el("details", { class: "fold" }, el("summary", {}, "中文翻译"), mk(c, m.case_zh)) : null));
    if (r.done && m.choose) root.append(el("p", { class: "box note" }, `最后一部分按得分最高的 ${m.choose.n} 题算。`));
    m.qs.forEach((q) => root.append(question(c, q, { mock: mk2, onDone: (f) => { const x = r.ans[q.id]; if (x && typeof x === "object") { clearTimeout(x._t); const id2 = setTimeout(() => { const y = st(c.id).q[q.id]; if (f > 0 && (!y || day0(y.at) !== day0(now()))) record(c.id, q.id, f); else if (y) { y.last = f; y.weak = f < 0.8; y.due = f < 0.8 ? plus(1) : 0; save(); } }, 1500); Object.defineProperty(x, "_t", { value: id2, enumerable: false, configurable: true, writable: true }); } upd(); } })));
    return root;
  };
  function auto(q, a) {
    if (q.t === "mc") return a === q.ans ? 1 : 0;
    if (q.t === "sort") return a ? q.items.filter((x, n) => a[n] === x[1]).length / q.items.length : 0;
    if (q.t === "num") return a ? q.key.filter((x, k) => numOK(a[k], x)).length / q.key.length : 0;
    return null;
  }
  function score(c, m) {
    const r = st(c.id).mock[m.id], ch = m.choose ? m.choose.ids : [], pick = [];
    let got = 0, left = 0;
    for (const q of m.qs) {
      let f = auto(q, r.ans[q.id]);
      if (f === null) { const a = r.ans[q.id]; f = a && a.got ? sum(a.got) / q.marks : 0; if (!(a && a.got && sum(a.got) > 0)) left++; }
      if (ch.includes(q.id)) pick.push(f * q.marks); else got += f * q.marks;
    }
    got += sum(pick.sort((a, b) => b - a).slice(0, m.choose ? m.choose.n : 0));
    return { got, max: m.total || sum(m.qs.map((q) => q.marks)), left };
  }

  /* ---------- 薄弱点 ---------- */
  VIEW.weak = (c) => {
    const s = st(c.id), due = dueIds(c), weak = weakIds(c);
    const rows = c.topics.map((t) => [t, mastery(c, t)]);
    const did = rows.filter((r) => r[1].done).sort((a, b) => a[1].acc - b[1].acc), not = rows.filter((r) => !r[1].done);
    return el("div", {}, el("h1", {}, "薄弱点"),
      el("div", { class: "card row between" }, el("div", {}, el("b", {}, weak.length ? `${weak.length} 道错题还没过关，${due.length} 道今天到期` : did.length ? "没有还没过关的错题" : "还没有做题记录"), el("p", { class: "mut small" }, "错题隔天再做，不同的日子连续对两次就过关，一星期后再抽查一次。")), el("div", { class: "row" }, due.length ? btn("重做到期的", () => go(c.id, "do", "due"), "pri") : null, weak.length ? btn("重做全部错题", () => go(c.id, "do", "weak")) : null, btn("让 AI 按薄弱点出题", () => { ask = { kind: "quiz" }; go(c.id, "coach"); }))),
      did.length ? el("div", { class: "card" }, el("h2", {}, "做过的知识点，从弱到强"), did.map(([t, m]) => el("div", { class: "trow" }, el("span", {}, c.tn[t]), el("span", { class: "bar big" }, el("i", { class: m.acc < 0.6 ? "low" : m.acc < 0.8 ? "mid" : "", style: "width:" + Math.max(3, 100 * m.acc) + "%" })), el("span", { class: "small mut" }, `${pct(m.acc)}　第一次 ${pct(m.first)}　做了 ${m.done}/${m.total}`), btn("练", () => go(c.id, "do", m.weak ? "weak-" + t : "topic-" + t), "ghost")))) : null,
      not.length ? el("div", { class: "card" }, el("h2", {}, "还没开始"), el("p", {}, not.map(([t], n) => [n ? "、" : "", link(c.tn[t], [c.id, "do", "topic-" + t])]))) : null);
  };

  /* ---------- AI 教练 ---------- */
  let ask = null;
  const AO = { base: "", links: false };
  const fail = (x) => el("div", { class: "box warn" }, String((x && x.message) || x).split("\n").map((t) => el("p", {}, t)), x && x.kind === "setup" ? btn("去接入", () => go("setup"), "pri") : null);
  function busy(box, text) {
    const ac = new AbortController(), t0 = now(), sec = el("span", {});
    const iv = setInterval(() => { sec.textContent = " " + Math.round((now() - t0) / 1000) + " 秒"; }, 500);
    box.replaceChildren(el("p", { class: "box note", role: "status" }, text, sec, " ", btn("停止", () => ac.abort(), "ghost")));
    const f = () => clearInterval(iv); f.signal = ac.signal; return f;
  }
  const fill = (t, o) => t.replace(/\{\{(\w+)\}\}/g, (_, k) => (o[k] === undefined || o[k] === null ? "" : String(o[k])));
  const plain = (s) => String(s || "").replace(/!\[[^\]]*\]\([^)]*\)/g, "（图）").replace(/<br\s*\/?>/g, " ");
  const P = {
    status(c) {
      const s = st(c.id), out = [], left = s.exam ? Math.round((day0(new Date(s.exam + "T00:00").getTime()) - day0(now())) / DAY) : null;
      out.push(left === null ? "考试日期：没填" : `离考试：${left} 天`);
      out.push("知识点掌握（代号｜名称｜做过/总数｜现在答对｜没过关的错题）：");
      c.topics.forEach((t) => { const m = mastery(c, t); out.push(`${t}｜${c.tn[t]}｜${m.done}/${m.total}｜${m.done ? pct(m.acc) : "没做"}｜${m.weak}`); });
      const w = weakIds(c).slice(0, 12); if (w.length) out.push("没过关的错题：" + w.map((i) => c.qm[i].title).join("；"));
      const les = c.lessons.filter((l) => !s.les[l.id]); out.push("还没读的讲解：" + (les.length ? les.map((l) => l.title).join("；") : "没有"));
      out.push("今天到期的错题：" + dueIds(c).length + " 道");
      const mm = c.mocks.filter((m) => s.mock[m.id] && s.mock[m.id].done).map((m) => `${m.title} ${num(score(c, m).got)}/${num(score(c, m).max)}`); if (mm.length) out.push("模考：" + mm.join("；"));
      const me = c.memo.map((m) => m.title + (s.memo[m.id] ? `（默写 ${s.memo[m.id].n} 次）` : "（没背过）")); if (me.length) out.push("背诵卡：" + me.join("；"));
      return out.join("\n");
    },
    lesson: (c, t) => c.lessons.filter((l) => l.topics.includes(t)).map((l) => "《" + l.title + "》\n" + plain(l.md)).join("\n\n").slice(0, 9000),
    system: (c, t) => [window.COACH.rules, `# 这门课\n\n${c.code} ${c.name}（${c.en}）。${c.intro}\n按这个题型结构练：${c.exam}`, "# 学习情况\n\n" + P.status(c), t ? "# 课程讲解\n\n" + P.lesson(c, t) : ""].filter(Boolean).join("\n\n"),
    grade: (c, q, pts, max, a) => fill(window.COACH.grade, { question: plain([q.title, q.en, q.stem, q.setup, q.info, q.mock ? "案例：" + (c.mocks.find((m) => m.id === q.mock).case || "无") : "", q.db ? "数据表：" + c.dbm[q.db].sql : ""].filter(Boolean).join("\n\n")), model: plain(q.model) + (q.out ? "\n\n正确的运行结果：\n" + q.out : ""), max: num(max), points: pts.map((p, k) => `${k + 1}. ${num(p[0])} 分：${p[1]}`).join("\n"), answer: a.trim() || "（写在照片里）" }),
    plan: (c, min) => fill(window.COACH.plan, { minutes: min, exam: "" }),
    teach: (c, t, note) => fill(window.COACH.teach, { topic: c.tn[t] || t, note: note || "没有" }),
    quiz: (c, t, n) => fill(window.COACH.quiz, { n, topic: t.map((x) => `${x}（${c.tn[x]}）`).join("、") }) + "\n\n可用的知识点代号：" + c.topics.join(", ") + "\n\n课程里的题是这样考的：\n" + c.qs.filter((q) => t.includes(q.topic) && (q.t === "mc" || q.t === "sa")).slice(0, 3).map((q) => plain(`- [${q.t}] ${q.en || q.stem || q.title}`).slice(0, 500)).join("\n"),
  };
  function weakest(c, n) {
    const r = c.topics.map((t) => [t, mastery(c, t)]);
    const a = r.filter((x) => x[1].done && (x[1].weak || x[1].acc < 0.85)).sort((x, y) => x[1].acc - y[1].acc).map((x) => x[0]);
    return (a.length ? a : r.filter((x) => x[1].done).map((x) => x[0]).concat(c.topics)).slice(0, n);
  }
  /* 检查 AI 出的题能不能用；选项打乱，免得正确答案老在同一个位置 */
  function cleanQs(c, j) {
    const out = [], base = "ai" + now().toString(36);
    for (const x of (j && (j.qs || (Array.isArray(j) ? j : []))) || []) {
      if (!x || typeof x !== "object") continue;
      const q = { id: base + "-" + out.length, ai: true, t: x.t, topic: c.topics.includes(x.topic) ? x.topic : c.topics[0], lv: 2, marks: 1, title: String(x.title || "AI 出的题").slice(0, 60) };
      ["en", "zh", "h1", "model", "why"].forEach((k) => { if (x[k]) q[k] = String(x[k]); });
      if (!q.en && !q.zh) continue;
      if (x.t === "mc") {
        const o = Array.isArray(x.opts) ? x.opts.map((y) => String(y).replace(/^[A-F][.、)]\s*/, "")) : [], a = typeof x.ans === "string" && /^[A-F]$/i.test(x.ans.trim()) ? L.indexOf(x.ans.trim().toUpperCase()) : +x.ans;
        if (o.length < 3 || o.length > 6 || !Number.isInteger(a) || a < 0 || a >= o.length || new Set(o).size !== o.length) continue;
        const ord = o.map((_, i) => i).sort(() => Math.random() - 0.5);
        q.opts = ord.map((i) => o[i]); q.ans = ord.indexOf(a); q.why = q.why || "";
      } else if (x.t === "sa") {
        q.pts = (Array.isArray(x.pts) ? x.pts : []).map((p) => [Math.max(0, +p[0] || 0), String(p[1] || "")]).filter((p) => p[0] > 0 && p[1]);
        if (!q.model || !q.pts.length) continue;
        q.marks = sum(q.pts.map((p) => p[0]));
      } else continue;
      out.push(q);
    }
    return out;
  }
  VIEW.coach = (c) => {
    const s = st(c.id), log = el("div", { class: "chat" }), wait = el("div", {});
    const pre = ask || {}; ask = null;
    const tsel = el("select", { "aria-label": "知识点" }, el("option", { value: "" }, "不指定"), c.topics.map((t) => el("option", { value: t, selected: pre.topic === t }, c.tn[t])));
    const ta = el("textarea", { rows: 4, placeholder: "哪里没懂？把题目或你的想法写下来。" });
    ta.value = pre.note || "";
    const mins = el("input", { type: "number", min: 15, max: 600, step: 15, value: 120, "aria-label": "分钟" });
    const paint = () => log.replaceChildren(...s.chat.map((m) => el("div", { class: "msg " + m.role }, m.role === "user" ? el("p", {}, m.show || m.text) : mk(c, m.text, "", AO))));
    const run = async (show, text, topic, fresh) => {
      if (!AI.ready()) { copy(P.system(c, topic) + "\n\n---\n\n" + text); wait.replaceChildren(el("div", { class: "box note" }, el("p", {}, "还没有接入模型。完整的提示词已经复制好了，里面有规则、你的学习情况和课程讲解，贴到任何 AI 聊天就能用。"), btn("接入自己的模型", () => go("setup"), "pri"))); return; }
      const hist = fresh ? [] : s.chat.slice(-8);
      while (hist.length && hist[0].role !== "user") hist.shift();
      const stop = busy(wait, "教练在想");
      try {
        const a = await AI.call({ system: P.system(c, topic), messages: [...hist.map((m) => ({ role: m.role, text: m.text })), { role: "user", text }], signal: stop.signal });
        stop(); s.chat.push({ role: "user", text, show }, { role: "assistant", text: a }); s.chat = s.chat.slice(-40); save(); wait.replaceChildren(); ta.value = ""; paint();
        const last = log.lastElementChild; if (last && last.scrollIntoView) last.scrollIntoView({ block: "start" });
      } catch (x) { stop(); wait.replaceChildren(fail(x)); }
    };
    const quiz = async () => {
      const t = tsel.value ? [tsel.value] : weakest(c, 3), text = P.quiz(c, t, 4), sys = P.system(c, t[0]);
      if (!AI.ready()) { copy(sys + "\n\n---\n\n" + text); wait.replaceChildren(el("div", { class: "box note" }, el("p", {}, "出题的提示词已经复制好了。把它贴到任何 AI 聊天，再把回答整段贴回来，就能在这里做。"), pasteBox())); return; }
      const stop = busy(wait, "正在按你的情况出题");
      try { const j = await AI.askJSON({ system: sys, messages: [{ role: "user", text }], signal: stop.signal }, (x) => cleanQs(c, x).length > 0); stop(); addQs(cleanQs(c, j)); } catch (x) { stop(); wait.replaceChildren(fail(x)); }
    };
    const pasteBox = () => { const p = el("textarea", { rows: 5, placeholder: "把 AI 的回答贴在这里" }); return el("div", {}, p, btn("用这些题", () => { const q = cleanQs(c, AI.json(p.value)); if (!q.length) { toast("读不出题目，确认贴的是完整的 JSON"); return; } addQs(q); }, "pri")); };
    const addQs = (qs) => { s.aiq = [...s.aiq, ...qs].slice(-80); saveNow(); course(c.id); wait.replaceChildren(el("div", { class: "box good" }, el("p", {}, `出好了 ${qs.length} 道新题。AI 出的题可能有错，觉得不对就以讲解为准。`), btn("开始做", () => go(c.id, "do", "ai"), "pri"))); };
    if (pre.kind === "quiz") setTimeout(quiz, 0);
    paint();
    return el("div", { class: "read" }, el("h1", {}, "AI 教练"),
      el("p", { class: "mut" }, AI.ready() ? `用的是你接入的 ${AI.cfg().model}。它按 coach/rules.md 的规则来教，每次都会看到你的做题情况。` : "还没有接入模型。现在按下面的按钮，会帮你复制好提示词，可以贴到别的 AI 聊天里用。", " ", link(AI.ready() ? "换模型" : "接入自己的模型", ["setup"])),
      el("div", { class: "card" }, el("h2", {}, "今天怎么复习"), el("div", { class: "row" }, el("label", {}, "今天有 ", mins, " 分钟"), btn("排一下", () => run(`今天有 ${mins.value} 分钟，帮我安排`, P.plan(c, mins.value), "", true), "pri"))),
      el("div", { class: "card" }, el("h2", {}, "讲解和出题"), el("label", {}, "知识点 ", tsel), ta, el("div", { class: "row" },
        btn("讲给我听", () => { const t = tsel.value || weakest(c, 1)[0]; run("讲讲：" + c.tn[t] + (ta.value.trim() ? "\n" + ta.value.trim() : ""), P.teach(c, t, ta.value.trim()), t, true); }, "pri"),
        btn("直接问", () => { if (!ta.value.trim()) { toast("先写问题"); return; } run(ta.value.trim(), ta.value.trim(), tsel.value); }),
        btn("按薄弱点出 4 道题", quiz))),
      wait, log, s.chat.length ? btn("清空对话", () => { s.chat = []; save(); paint(); }, "ghost") : null);
  };

  /* ---------- 设置 ---------- */
  function settings() {
    const c = AI.cfg();
    const opt = (p) => el("option", { value: p.id, selected: (c.preset || "openai") === p.id }, p.name);
    const pre = el("select", { "aria-label": "服务", onchange: () => { const p = AI.PRESETS.find((x) => x.id === pre.value); fmt.value = p.fmt; if (p.base || p.id !== "custom") base.value = p.base; tell(); } },
      AI.helperOn() ? AI.PRESETS.map(opt) : [["yes", "从网页就能连"], ["try", "没测过，可以先试"], ["no", "请用下载版"]].map(([k, n]) => el("optgroup", { label: n }, AI.PRESETS.filter((p) => p.web === k).map(opt))));
    /* 告诉用户：选的这家，从现在这个网页能不能连 */
    const how = el("div", { "aria-live": "polite" });
    const tell = () => {
      if (AI.helperOn()) { how.replaceChildren(el("p", { class: "box good" }, "本机助手开着，请求由你的电脑转发，不受网页限制，每家都可以试。")); return; }
      const w = AI.PRESETS.find((x) => x.id === pre.value).web;
      const get = [el("a", { href: REPO, target: "_blank", rel: "noopener" }, "下载版"), "：解压后双击 start.bat（Windows）或运行 ./start.sh（Mac、Linux），再到这里填 Key。电脑上要有 Python 3。"];
      how.replaceChildren(el("p", { class: "box " + { yes: "good", try: "note", no: "warn" }[w] },
        w === "yes" ? "这家允许从网页直接连，填好 Key 就能用，不用下载。" : w === "try" ? ["这家没有测过能不能从网页直接连，可以先试。连不上就用", ...get] : ["这家从网页直接连可能会被拒绝，请用", ...get]));
    };
    const fmt = el("select", { "aria-label": "接口格式" }, el("option", { value: "openai", selected: c.fmt !== "anthropic" }, "OpenAI 兼容（/chat/completions）"), el("option", { value: "anthropic", selected: c.fmt === "anthropic" }, "Anthropic（/v1/messages）"));
    const base = el("input", { type: "url", value: c.base || AI.PRESETS[0].base, placeholder: "https://…", spellcheck: "false" });
    const key = el("input", { type: "password", value: c.key || "", autocomplete: "off", placeholder: "只存在你的电脑里", spellcheck: "false" });
    const model = el("input", { type: "text", value: c.model || "", list: "mlist", placeholder: "先按“获取模型列表”，或照服务商文档填", spellcheck: "false", autocomplete: "off" }), dl = el("datalist", { id: "mlist" });
    const rem = el("input", { type: "checkbox" }); rem.checked = !!c.remember;
    const out = el("div", { "aria-live": "polite" });
    const take = () => ({ preset: pre.value, fmt: fmt.value, base: AI.cleanBase(base.value), key: key.value.trim(), model: model.value.trim(), remember: rem.checked });
    const chk = (x) => { try { const u = new URL(x.base); if (u.protocol === "https:" || /^(localhost|127\.0\.0\.1)$/.test(u.hostname)) return true; } catch (e) { /* 下面提示 */ } out.replaceChildren(el("p", { class: "box warn" }, "地址要用 https:// 开头，本机模型可以用 http://localhost。不然 Key 可能在路上被别人看到。")); return false; };
    tell();
    const f = (t, e, tip) => el("label", { class: "field" }, el("span", {}, t), e, tip ? el("span", { class: "small mut" }, tip) : null);
    return el("div", { class: "read" }, el("h1", {}, "设置"),
      el("div", { class: "card" }, el("h2", {}, "接入自己的模型"),
        el("p", {}, "Key 由你自己向模型服务商申请，费用也由他们收。Key 只留在这个浏览器，只发给你填的地址。"),
        f("服务", pre), how, f("接口格式", fmt), f("API 地址", base, "以服务商文档为准"), f("API Key", key), f("模型", model), dl,
        el("label", { class: "row" }, rem, "在这台电脑上记住 Key（公用电脑不要勾）"),
        el("div", { class: "row" },
          btn("获取模型列表", async () => { const x = take(); if (!chk(x)) return; if (!x.key && x.base.startsWith("https:")) { out.replaceChildren(el("p", { class: "box warn" }, "先填 Key，才能问对方有哪些模型。")); return; } const stop = busy(out, "正在获取"); try { const ms = await AI.models(x); stop(); dl.replaceChildren(...ms.map((m) => el("option", { value: m }))); out.replaceChildren(el("div", { class: "box good" }, el("p", {}, `有 ${ms.length} 个模型，点一个：`), el("div", { class: "row mlist" }, ms.slice(0, 80).map((m) => btn(m, () => { model.value = m; }, "ghost"))))); } catch (e) { stop(); out.replaceChildren(fail(e)); } }),
          btn("保存并测试", async () => { const x = take(); if (!chk(x)) return; AI.save(x); if (!AI.ready()) { out.replaceChildren(el("p", { class: "box warn" }, "地址、Key、模型都要填。")); return; } const stop = busy(out, "正在测试"); try { const a = await AI.call({ system: "用中文回答，不超过 20 个字。", messages: [{ role: "user", text: "说一句鼓励考试的话。" }], signal: stop.signal }); stop(); out.replaceChildren(el("div", { class: "box good" }, el("p", {}, "接通了，模型说：" + a.slice(0, 120)))); } catch (e) { stop(); out.replaceChildren(fail(e)); } }, "pri"),
          btn("删掉 Key", () => { AI.clear(); toast("删掉了"); render(); }, "ghost")), out),
      el("div", { class: "card" }, el("h2", {}, "学习进度"), el("p", {}, "进度存在这个浏览器里。换电脑、换浏览器或清理缓存以前，先导出。导出的文件里没有 Key。"),
        el("div", { class: "row" }, btn("导出进度", () => { const a = el("a", { href: URL.createObjectURL(new Blob([JSON.stringify(S)], { type: "application/json" })), download: "review-progress-" + new Date().toISOString().slice(0, 10) + ".json" }); document.body.append(a); a.click(); a.remove(); }),
          el("label", { class: "btn" }, "导入进度", el("input", { type: "file", accept: ".json,application/json", class: "offs", onchange: async (e) => { try { const j = JSON.parse(await e.target.files[0].text()); if (!j || j.v !== 1 || typeof j.c !== "object") throw 0; if (!(await sure("会换掉这个浏览器现在的进度，确定吗？", "换掉"))) return; S = { v: 1, set: {}, ...j }; saveNow(); toast("导入了"); render(); } catch (x) { toast("这不是进度文件"); } } })),
          btn("清空全部进度", async () => { if (await sure("所有课的进度都会删掉，不能恢复。确定吗？", "全部删掉")) { S = { v: 1, c: {}, set: {} }; saveNow(); render(); } }, "ghost"))));
  }

  /* ---------- 快捷键：选择题按 A 到 D ---------- */
  addEventListener("keydown", (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test((e.target || {}).tagName || "")) return;
    const k = "abcdef".indexOf(e.key.toLowerCase()), os = document.querySelectorAll(".q .opts");
    if (k >= 0 && e.key.length === 1 && os.length === 1 && os[0].children[k]) os[0].children[k].click();
  });

  window.FRC = { S: () => S, course, st, record, cleanQs, P, score, sameSQL, numOK, go, render };
  AI.findHelper().then(render);
})();
