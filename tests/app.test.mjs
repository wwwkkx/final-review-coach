// 网页的测试：在 jsdom 里真的打开 index.html，逐页点一遍。
// 运行：cd tests && npm install && npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import { JSDOM, VirtualConsole } from "jsdom";
import { fileURLToPath } from "node:url";
import path from "node:path";
import fs from "node:fs";
import http from "node:http";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const wait = (ms = 20) => new Promise((r) => setTimeout(r, ms));
async function until(f, ms = 15000) { const t = Date.now(); for (;;) { const v = f(); if (v) return v; if (Date.now() - t > ms) throw new Error("等不到：" + f); await wait(15); } }

const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0]).replace(/\/$/, "/index.html")); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { "Content-Type": /\.html$/.test(f) ? "text/html" : /\.css$/.test(f) ? "text/css" : "text/javascript" }); r.end(e ? "" : d); }); });
await new Promise((ok) => srv.listen(0, "127.0.0.1", ok)); srv.unref();
const site = `http://127.0.0.1:${srv.address().port}/`;

async function open(hash = "", prep) {
  const errs = [], vc = new VirtualConsole();
  vc.on("jsdomError", (e) => { if (!/not implemented/i.test(e.message)) errs.push(e.detail || e); });
  const dom = await JSDOM.fromURL(site + hash, {
    runScripts: "dangerously", resources: "usable", pretendToBeVisual: true, virtualConsole: vc,
    beforeParse(w) {
      w.scrollTo = () => {}; w.Element.prototype.scrollIntoView = () => {};
      w.copied = ""; Object.defineProperty(w.navigator, "clipboard", { value: { writeText: async (t) => { w.copied = t; } } });
      w.WebAssembly = WebAssembly; w.TextDecoder = TextDecoder; w.fetch = () => Promise.reject(new TypeError("blocked"));
      if (prep) prep(w);
    },
  });
  const w = dom.window;
  await until(() => w.FRC && w.document.querySelector("#app h1"));
  const go = async (h) => { w.location.hash = h; await wait(5); const cid = h.replace("#", "").split("__")[0]; if (cid.startsWith("is")) await until(() => w.COURSES && w.COURSES[cid]); await wait(15); };
  const $ = (s) => w.document.querySelector(s), $$ = (s) => [...w.document.querySelectorAll(s)];
  const click = (t, sel = "button, a, label") => { const b = $$(sel).find((x) => x.textContent.trim().startsWith(t)); assert.ok(b, "找不到按钮：" + t); b.click(); return b; };
  const type = (e, v) => { e.value = v; e.dispatchEvent(new w.Event("input", { bubbles: true })); };
  return { w, dom, errs, go, $, $$, click, type };
}
test("浏览器不让存东西时，照样能用", async () => {
  const p = await open("#setup", (w) => { for (const k of ["localStorage", "sessionStorage"]) Object.defineProperty(w, k, { get() { throw new w.DOMException("denied", "SecurityError"); } }); });
  p.w.AI.save({ fmt: "openai", base: "https://x.test/v1", key: "K", model: "m" }); assert.equal(p.w.AI.ready(), true);
  await p.go("#"); assert.match(p.$("#app").textContent, /不让网页保存数据/); assert.deepEqual(p.errs, []);
});
const ids = fs.readdirSync(path.join(root, "courses")).filter((d) => fs.existsSync(path.join(root, "courses", d, "src/course.json")));

test("首页列出每门课", async () => {
  const p = await open();
  assert.equal(p.$$("a.course").length, ids.length);
  assert.deepEqual(p.errs, []);
});

for (const id of ids) {
  test(id + "：每一页、每一题都能打开", async () => {
    const p = await open("#" + id);
    await p.go("#" + id + "__plan");
    const c = p.w.FRC.course(id);
    assert.equal(p.$$("details.day").length, c.days.length);
    for (const l of c.lessons) {
      await p.go(`#${id}__learn__${l.id}`);
      assert.equal(p.$("article h1").textContent, l.title);
      assert.ok(!/\*\*|^#{1,6} |\]\(|\u0001|\u0002/m.test(p.$(".lesson").textContent.replace(/`[^`]*`/g, "")) || p.$(".lesson pre"), l.id + " 有没渲染的标记");
      for (const im of p.$$(".lesson img")) assert.ok(fs.existsSync(path.join(root, im.getAttribute("src"))), im.getAttribute("src"));
    }
    for (const t of c.topics) { await p.go(`#${id}__do__topic-${t}`); assert.ok(p.$(".q"), t); }
    for (const q of c.qs) {
      await p.go(`#${id}__do__one-${q.id}`);
      assert.equal(p.$(".q h2").textContent, q.title);
      const txt = p.$(".q").textContent;
      assert.ok(!(id === "is5312-python" ? /undefined|\[object O|\u0001/ : /undefined|NaN|\[object|\u0001/).test(txt), q.id + " 有坏内容");
      if (q.t === "mc") { p.$$(".opt")[q.ans].click(); assert.ok(p.$(".opt.right.sel"), q.id); assert.equal(p.w.FRC.st(id).q[q.id].last, 1); }
      if (q.t === "sort") { p.$$(".srow select").forEach((s, n) => { s.value = String(q.items[n][1]); s.dispatchEvent(new p.w.Event("change")); }); p.click("对答案"); assert.equal(p.w.FRC.st(id).q[q.id].last, 1, q.id); }
      if (q.t === "num") { p.$$(".nums input").forEach((e, n) => p.type(e, String(q.key[n][1]))); p.click("对答案"); assert.equal(p.w.FRC.st(id).q[q.id].last, 1, q.id); }
      if (["sa", "sql", "code", "draw"].includes(q.t)) {
        p.click("看参考答案"); await wait(2); if (p.$(".dlg .yes")) { p.$(".dlg .yes").click(); await wait(2); } p.$$(".prow .ck").forEach((b) => b.click()); p.click("记下这个分数");
        assert.equal(p.w.FRC.st(id).q[q.id].last, 1, q.id);
        for (const im of p.$$(".q img")) assert.ok(fs.existsSync(path.join(root, im.getAttribute("src"))), im.getAttribute("src"));
      }
    }
    for (const x of ["memo", "quiz", "weak", "coach", "mock", "db", "do__due", "do__rand", "do__ai"]) { await p.go(`#${id}__${x}`); assert.ok(p.$("#app h1"), x); }
    assert.deepEqual(p.errs, []);
  });

  test(id + "：模考从开始到交卷", async () => {
    const p = await open("#" + id + "__mock");
    await p.go("#" + id + "__mock");
    const c = p.w.FRC.course(id);
    for (const m of c.mocks) {
      await p.go(`#${id}__mock__${m.id}`);
      p.click("开始计时"); await wait(20);
      assert.equal(p.$$(".q").length, m.qs.length);
      assert.ok(!p.$(".box.good, .box.imp, .opt.right"), "交卷前露出答案");
      m.qs.forEach((q, k) => {
        const e = p.$$(".q")[k];
        if (q.t === "mc") e.querySelectorAll(".opt")[q.ans].click();
        if (q.t === "num") e.querySelectorAll(".nums input").forEach((x, n) => p.type(x, String(q.key[n][1])));
        if (q.t === "sort") e.querySelectorAll("select").forEach((s, n) => { s.value = String(q.items[n][1]); s.dispatchEvent(new p.w.Event("change")); });
        if (e.querySelector("textarea")) p.type(e.querySelector("textarea"), "my answer");
      });
      assert.ok(!p.$(".opt.right"), "交卷前露出对错");
      p.click("交卷"); await wait(10); p.$(".dlg .yes").click(); await wait(30);
      p.$$(".prow .ck").forEach((b) => b.click());
      const s = p.w.FRC.score(c, m);
      assert.equal(s.got, s.max, m.id + " 全对应该是满分");
      assert.equal(s.max, m.total || m.qs.reduce((a, q) => a + q.marks, 0));
      assert.equal(p.$$(".q textarea").every((t) => t.disabled && t.value === "my answer"), true);
    }
    await wait(1700); /* 自己打的分过一会儿才记下 */
    await p.go(`#${id}__weak`);
    assert.match(p.$("#app").textContent, /做过的知识点/, "考完模考，薄弱点里要看得到");
    assert.deepEqual(p.errs, []);
  });
}

test("错题：明天到期，不同的日子连续对两次才过关", async () => {
  const p = await open("#is5413-database__plan"); await p.go("#is5413-database__plan");
  const F = p.w.FRC, id = "is5413-database", q = F.course(id).qs[0].id, real = p.w.Date.now, D = 864e5; let off = 0;
  p.w.Date.now = () => real() + off;
  let s = F.record(id, q, 0); assert.equal(s.weak, true); assert.ok(s.due > p.w.Date.now());
  F.record(id, q, 1); assert.equal(s.ok, 0, "同一天再对不算");
  off = D; F.record(id, q, 1); assert.equal(s.ok, 1); assert.equal(s.weak, true);
  off = 4 * D; F.record(id, q, 1); assert.equal(s.weak, false); assert.ok(s.due > p.w.Date.now());
  off = 12 * D; F.record(id, q, 1); assert.equal(s.due, 0);
  off = 13 * D; F.record(id, q, 0.5); assert.equal(s.weak, true);
});

test("SQL：参考答案能在浏览器里跑，比对能分出对错", async () => {
  const id = "is5413-database", p = await open("#" + id + "__plan"); await p.go("#" + id + "__plan");
  const c = p.w.FRC.course(id), qs = [...c.qs, ...c.mocks.flatMap((m) => m.qs)].filter((q) => q.t === "sql");
  assert.ok(qs.length > 20);
  for (const q of qs.filter((x) => !x.mock)) {
    await p.go(`#${id}__do__one-${q.id}`);
    p.type(p.$(".q textarea"), q.sql); p.click("和参考结果比");
    await until(() => p.$(".q .box.good") || p.$(".q .box.warn:not(.fold *)"));
    assert.match(p.$(".q").textContent, /结果和参考答案一样/, q.id);
    p.$(".q textarea").value = "SELECT 1 AS x, 2 AS y, 3 AS z, 4 AS w, 5 AS v, 6 AS u, 7 AS t, 8 AS s"; p.click("和参考结果比");
    await until(() => /列|行数|报错|次序/.test(p.$(".q").textContent.slice(0)) && !/结果和参考答案一样/.test(p.$(".q").textContent));
  }
  p.type(p.$(".q textarea"), "SELEC nothing"); p.click("运行看结果"); await until(() => /SQL 报错/.test(p.$(".q").textContent));
  assert.deepEqual(p.errs, []);
});

test("背诵：四种模式，默写会对关键词", async () => {
  const id = "is5542-genai", p = await open("#" + id); await p.go(`#${id}__memo__f-rag--1`);
  assert.equal(p.$$("section.card").length, 1);
  p.click("只看中文"); assert.ok(p.$(".peek .hid")); p.$(".peek").click(); assert.ok(p.$(".peek.open"));
  p.click("只露关键词"); assert.ok(p.$(".blank b"));
  p.click("默写"); p.type(p.$("textarea"), "It found the wrong (old) document, so a retrieval error"); p.click("对照");
  assert.ok(p.$$(".kw.ok").length >= 2); assert.ok(p.$$(".kw.no").length >= 1);
  assert.deepEqual([...p.w.FRC.st(id).memo["f-rag"].days], [1]);
});

test("标记重点：能标、能存、能取消", async () => {
  const id = "is5542-genai", p = await open("#" + id); await p.go(`#${id}__learn__01-how-llm`);
  const w = p.w, r = w.document.createRange(); r.selectNodeContents(p.$$(".lesson p").find((x) => x.textContent.length > 10));
  w.getSelection().removeAllRanges(); w.getSelection().addRange(r);
  p.$(".lesson").dispatchEvent(new w.Event("mouseup", { bubbles: true })); await wait(40);
  const before = p.$(".lesson").textContent;
  p.click("标记", "button.tip"); assert.ok(p.$("mark")); assert.equal(p.$(".lesson").textContent, before);
  await p.go(`#${id}__learn`); await p.go(`#${id}__learn__01-how-llm`); assert.ok(p.$("mark"));
  p.$("mark").click(); assert.ok(!p.$("mark"));
});

function fake(w, answer) {
  w.calls = [];
  w.fetch = async (url, o = {}) => { const b = o.body ? JSON.parse(o.body) : null; w.calls.push({ url: String(url), o, b }); const r = answer(String(url), b, w.calls.length); return { ok: (r.status || 200) < 400, status: r.status || 200, text: async () => (typeof r.body === "string" ? r.body : JSON.stringify(r.body)), json: async () => r.body }; };
}
const oa = (t) => ({ body: { choices: [{ message: { content: t }, finish_reason: "stop" }] } });
const an = (t) => ({ body: { stop_reason: "end_turn", content: [{ type: "thinking", thinking: "" }, { type: "text", text: t }] } });

test("接入模型：设置、Key 的存放、测试连接", async () => {
  const p = await open("#setup"); await wait(30);
  fake(p.w, (u) => (/models/.test(u) ? { body: { data: [{ id: "m-1" }, { id: "m-2" }] } } : oa("加油")));
  p.$("select[aria-label=服务]").value = "deepseek"; p.$("select[aria-label=服务]").dispatchEvent(new p.w.Event("change"));
  assert.equal(p.$("input[type=url]").value, "https://api.deepseek.com/v1");
  assert.match(p.$("#app").textContent, /没有测过能不能从网页直接连/);
  const pick = (id) => { p.$("select[aria-label=服务]").value = id; p.$("select[aria-label=服务]").dispatchEvent(new p.w.Event("change")); return p.$("#app").textContent; };
  assert.match(pick("anthropic"), /允许从网页直接连/); assert.match(pick("dashscope"), /可能会被拒绝，请用下载版/); pick("deepseek");
  assert.equal(p.$$("select[aria-label=服务] option").length, p.w.AI.PRESETS.length, "每家都要分到一组");
  p.click("获取模型列表"); assert.match(p.$("#app").textContent, /先填 Key/); assert.equal(p.w.calls.length, 0, "没有 Key 就不发请求");
  p.type(p.$("input[type=password]"), "sk-SECRET"); p.click("获取模型列表"); await until(() => p.$(".mlist .btn")); p.click("m-2", ".mlist .btn");
  p.click("保存并测试"); await until(() => /接通了/.test(p.$("#app").textContent));
  assert.equal(p.w.calls.at(-1).url, "https://api.deepseek.com/v1/chat/completions");
  assert.equal(p.w.calls.at(-1).o.headers.Authorization, "Bearer sk-SECRET");
  assert.equal(p.w.calls.at(-1).b.model, "m-2");
  const ls = Object.entries({ ...p.w.localStorage }).map(([k, v]) => k + v).join();
  assert.ok(!ls.includes("sk-SECRET"), "没勾“记住”，Key 不能进 localStorage");
  assert.ok(!JSON.stringify(p.w.FRC.S()).includes("sk-SECRET"));
  p.click("删掉 Key"); await wait(20); assert.equal(p.w.AI.ready(), false);
  p.$("input[type=url]").value = "http://evil.example/v1"; p.click("保存并测试"); assert.match(p.$("#app").textContent, /地址要用 https/);
  assert.deepEqual(p.errs, []);
});

test("AI 批改：两种接口、照片、分数封顶、格式错了会重试", async () => {
  const id = "is5542-genai";
  for (const fmt of ["openai", "anthropic"]) {
    const p = await open("#" + id); await p.go(`#${id}__do__one-rag-06`);
    const w = p.w, q = w.FRC.course(id).qm["rag-06"], wrap = fmt === "openai" ? oa : an;
    w.AI.save({ fmt, base: fmt === "openai" ? "https://x.test/v1" : "https://x.test", key: "K1", model: "mm" });
    const good = JSON.stringify({ read: "", points: q.pts.map((x, i) => ({ got: i ? x[0] : 99, note: "说明 <img src=x onerror=1>" })), good: "好", fix: "**改**", tip: "记" });
    fake(w, (u, b, n) => (n === 1 ? wrap("好的，我来批改") : wrap("```json\n" + good + "\n```")));
    await p.go(`#${id}__plan`); await p.go(`#${id}__do__one-rag-06`);
    p.type(p.$(".q textarea"), "It is a retrieval error."); p.click("让 AI 批改");
    await until(() => /AI 批改：/.test(p.$(".q").textContent));
    assert.match(p.$(".q").textContent, new RegExp(`AI 批改：${q.marks} / ${q.marks}`));
    assert.equal(p.$$(".q img").length, 0, "AI 回答里的 HTML 不能执行");
    assert.equal(w.calls.length, 2);
    const b = w.calls[0].b, sys = fmt === "openai" ? b.messages[0].content : b.system;
    assert.match(sys, /教练规则/); assert.match(sys, /RAG/);
    if (fmt === "anthropic") {
      assert.equal(w.calls[0].url, "https://x.test/v1/messages"); assert.equal(w.calls[0].o.headers["x-api-key"], "K1");
      assert.ok(b.max_tokens > 0); assert.ok(!("temperature" in b));
      const r = w.AI.request(w.AI.cfg(), "s", [{ role: "user", text: "t", images: ["data:image/jpeg;base64,QUJD"] }]);
      assert.deepEqual(JSON.parse(JSON.stringify(r.body.messages[0].content[0])), { type: "image", source: { type: "base64", media_type: "image/jpeg", data: "QUJD" } });
    } else {
      assert.equal(b.messages[0].role, "system");
      const r = w.AI.request(w.AI.cfg(), "s", [{ role: "user", text: "t", images: ["data:image/jpeg;base64,QUJD"] }]);
      assert.equal(r.body.messages[1].content[1].image_url.url, "data:image/jpeg;base64,QUJD");
    }
    p.click("记下这个分数"); assert.equal(w.FRC.st(id).q["rag-06"].last, 1);
    assert.deepEqual(p.errs, []);
  }
});

test("AI 教练：排计划、讲解、按薄弱点出题并能做", async () => {
  const id = "is5740-bi", p = await open("#" + id); await p.go("#" + id + "__plan");
  const w = p.w, c = w.FRC.course(id);
  c.qs.filter((q) => q.topic === "tree").forEach((q) => w.FRC.record(id, q.id, 0));
  w.AI.save({ fmt: "openai", base: "https://x.test/v1", key: "K", model: "m" });
  const qs = { qs: [{ t: "mc", topic: "tree", title: "新题", en: "Which?", zh: "哪个", opts: ["A. 对的", "B. 错1", "C. 错2", "D. 错3"], ans: 0, why: "因为" }, { t: "sa", topic: "tree", title: "简答", en: "Explain (4 marks)", model: "x", pts: [[2, "a"], [2, "b"]] }, { t: "mc", topic: "tree", en: "坏题", opts: ["a", "a", "a"], ans: 9 }, { t: "xx" }] };
  fake(w, (u, b) => { const t = b.messages.at(-1).content; return oa(/只输出一个 JSON/.test(t) ? "给你：\n" + JSON.stringify(qs) : "1. 先重做错题"); });
  await p.go("#" + id + "__coach");
  p.click("排一下"); await until(() => p.$(".msg.assistant")); assert.match(w.calls[0].b.messages[0].content, /tree｜/); assert.match(w.calls[0].b.messages[1].content, /120 分钟/);
  p.click("讲给我听"); await until(() => p.$$(".msg.assistant").length === 2); assert.match(w.calls[1].b.messages.at(-1).content, new RegExp(c.tn.tree));
  p.click("按薄弱点出 4 道题"); await until(() => /出好了 2 道/.test(p.$("#app").textContent));
  assert.match(w.calls[2].b.messages.at(-1).content, /tree/);
  p.click("开始做"); await wait(40);
  const o = p.$$(".opt").find((x) => x.textContent.includes("对的")); assert.ok(o); assert.ok(!o.textContent.includes("A. 对的")); o.click(); assert.ok(p.$(".opt.right.sel"));
  assert.deepEqual(p.errs, []);
});

test("没接入模型：会把提示词复制好；连不上会说清楚", async () => {
  const id = "is5413-database", p = await open("#" + id); await p.go("#" + id + "__coach");
  p.click("排一下"); await wait(30); assert.match(p.w.copied, /教练规则/); assert.match(p.w.copied, /今天可用的时间：120/);
  p.w.AI.save({ fmt: "openai", base: "https://x.test/v1", key: "K", model: "m" });
  await p.go("#" + id + "__plan"); await p.go("#" + id + "__coach"); p.click("排一下"); await until(() => /start\.bat/.test(p.$("#app").textContent));
  fake(p.w, () => ({ status: 401, body: { error: { message: "invalid" } } })); p.click("排一下"); await until(() => /API Key 不对/.test(p.$("#app").textContent));
});

test("进度会存下来，关掉再开还在", async () => {
  const id = "is5411-uml"; let kept = "";
  const p = await open("#" + id); await p.go("#" + id + "__plan"); const c = p.w.FRC.course(id);
  p.w.FRC.record(id, c.qs[0].id, 1); await wait(350); kept = p.w.localStorage.getItem("frc.v1"); assert.ok(kept.includes(c.qs[0].id));
  const p2 = await open("#" + id, (w) => { try { w.localStorage.setItem("frc.v1", kept); } catch (e) { /* 忽略 */ } });
  await p2.go("#" + id + "__plan"); assert.match(p2.$("details.day").textContent, /做了 1 道/);
});
