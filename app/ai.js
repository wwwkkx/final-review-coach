/* 接入模型：支持两种接口格式（OpenAI 兼容、Anthropic）。
   Key 只放在本机浏览器；从网页直接连不上时，用 serve.py 在本机转发。 */
(function () {
  "use strict";
  const K = "frc.ai", KEY = "frc.ai.key";
  const safe = (f, d) => { try { return f(); } catch (e) { return d; } };
  /* web：从在线网页能不能直接连。yes 问过对方，允许；try 没测过，可以试；no 请用下载版 */
  const PRESETS = [
    { id: "openai", name: "OpenAI", fmt: "openai", base: "https://api.openai.com/v1", web: "try" },
    { id: "anthropic", name: "Anthropic（Claude）", fmt: "anthropic", base: "https://api.anthropic.com", web: "yes" },
    { id: "gemini", name: "Google Gemini", fmt: "openai", base: "https://generativelanguage.googleapis.com/v1beta/openai", web: "yes" },
    { id: "deepseek", name: "DeepSeek", fmt: "openai", base: "https://api.deepseek.com/v1", web: "try" },
    { id: "moonshot", name: "Moonshot（Kimi）", fmt: "openai", base: "https://api.moonshot.cn/v1", web: "no" },
    { id: "zhipu", name: "智谱 GLM", fmt: "openai", base: "https://open.bigmodel.cn/api/paas/v4", web: "no" },
    { id: "dashscope", name: "阿里云百炼（通义千问）", fmt: "openai", base: "https://dashscope.aliyuncs.com/compatible-mode/v1", web: "no" },
    { id: "ark", name: "火山方舟（豆包）", fmt: "openai", base: "https://ark.cn-beijing.volces.com/api/v3", web: "no" },
    { id: "siliconflow", name: "硅基流动", fmt: "openai", base: "https://api.siliconflow.cn/v1", web: "no" },
    { id: "openrouter", name: "OpenRouter", fmt: "openai", base: "https://openrouter.ai/api/v1", web: "try" },
    { id: "ollama", name: "Ollama（本机模型，不用 Key）", fmt: "openai", base: "http://localhost:11434/v1", web: "no" },
    { id: "custom", name: "其他（自己填）", fmt: "openai", base: "", web: "try" },
  ];
  let helper = null, memKey = "", mem = {};

  function cfg() {
    const c = safe(() => JSON.parse(localStorage.getItem(K)), null) || { ...mem };
    c.key = safe(() => localStorage.getItem(KEY), null) || safe(() => sessionStorage.getItem(KEY), null) || memKey || "";
    return c;
  }
  function save(c) {
    const { key, ...rest } = c;
    memKey = key || ""; mem = rest;
    safe(() => localStorage.setItem(K, JSON.stringify(rest)));
    safe(() => localStorage.removeItem(KEY));
    safe(() => sessionStorage.removeItem(KEY));
    if (key) safe(() => (c.remember ? localStorage : sessionStorage).setItem(KEY, key));
  }
  function clear() { memKey = ""; mem = {}; [K, KEY].forEach((k) => { safe(() => localStorage.removeItem(k)); safe(() => sessionStorage.removeItem(k)); }); }
  const cleanBase = (b) => String(b || "").trim().replace(/\/+$/, "").replace(/\/(chat\/completions|v1\/messages|messages|models)$/, "");
  const ready = () => { const c = cfg(); return !!(c.base && c.model && (c.key || /^http:\/\/(localhost|127\.0\.0\.1)/.test(c.base))); };

  /* 打开页面时看看本机助手在不在。只在 http://localhost 这类地址上查。 */
  async function findHelper() {
    helper = null;
    if (!/^https?:$/.test(location.protocol) || !/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) return null;
    try {
      const r = await fetch("/api/health", { headers: { "X-Coach": "1" } });
      const j = await r.json();
      if (j && j.app === "final-review-coach") helper = "/api/proxy";
    } catch (e) { /* 没开助手，直接连 */ }
    return helper;
  }

  class AIError extends Error { constructor(kind, msg) { super(msg); this.kind = kind; } }

  async function send(url, method, headers, body, signal) {
    let r;
    try {
      r = helper
        ? await fetch(helper, { method: "POST", headers: { "Content-Type": "application/json", "X-Coach": "1" }, body: JSON.stringify({ url, method, headers, body }), signal })
        : await fetch(url, { method, headers, body: body ? JSON.stringify(body) : undefined, signal });
    } catch (e) {
      if (e && e.name === "AbortError") throw new AIError("abort", "已停止");
      throw new AIError("network", helper ? "本机助手没有回应。看看运行 start 的那个窗口还开着吗。" : "浏览器连不上这个地址。常见原因是这家服务不允许从网页直接调用。请用下载版：双击 start.bat（Windows）或运行 start.sh（Mac、Linux）打开，再试一次。");
    }
    const text = await r.text();
    const j = safe(() => JSON.parse(text), null);
    if (!r.ok) {
      const raw = (j && (j.error && (j.error.message || j.error) || j.message)) || text.slice(0, 200);
      const msg = typeof raw === "string" ? raw : JSON.stringify(raw);
      const hint = { 400: "请求被拒绝，多半是模型名写错，或这个模型不支持图片。", 401: "API Key 不对或过期了。", 403: "这个 Key 没有权限，或你所在的地区不能用。", 404: "地址或模型名不对。", 413: "内容太长或照片太大。", 429: "太频繁或额度用完了，等一会再试。", 529: "对方服务器太忙，等一会再试。" }[r.status] || (r.status >= 500 ? "对方服务器出错，等一会再试。" : "");
      throw new AIError("http", (hint ? hint + "\n" : "") + "（" + r.status + "）" + msg);
    }
    if (!j) throw new AIError("format", "对方返回的不是 JSON，检查一下地址是不是 API 地址。");
    return j;
  }

  function request(c, system, messages) {
    const base = cleanBase(c.base);
    if (c.fmt === "anthropic") {
      return {
        url: base.replace(/\/v1$/, "") + "/v1/messages",
        headers: { "Content-Type": "application/json", "x-api-key": c.key, "anthropic-version": "2023-06-01", "anthropic-dangerous-direct-browser-access": "true" },
        body: { model: c.model, max_tokens: 16000, system, messages: messages.map((m) => ({ role: m.role, content: [...(m.images || []).map((d) => ({ type: "image", source: { type: "base64", media_type: d.slice(5, d.indexOf(";")), data: d.slice(d.indexOf(",") + 1) } })), { type: "text", text: m.text }] })) },
      };
    }
    const headers = { "Content-Type": "application/json" };
    if (c.key) headers.Authorization = "Bearer " + c.key;
    return {
      url: base + "/chat/completions", headers,
      body: { model: c.model, stream: false, messages: [{ role: "system", content: system }, ...messages.map((m) => ({ role: m.role, content: m.images && m.images.length ? [{ type: "text", text: m.text }, ...m.images.map((d) => ({ type: "image_url", image_url: { url: d } }))] : m.text }))] },
    };
  }

  /* messages: [{role:"user"|"assistant", text, images:[dataURL]}] → 文字 */
  async function call({ system, messages, signal }) {
    const c = cfg();
    if (!ready()) throw new AIError("setup", "还没有接入模型。");
    const q = request(c, system, messages);
    const j = await send(q.url, "POST", q.headers, q.body, signal);
    let text = "", cut = false;
    if (c.fmt === "anthropic") {
      if (j.stop_reason === "refusal") throw new AIError("refusal", "模型拒绝回答这个问题。换个说法再试。");
      text = (j.content || []).filter((b) => b.type === "text").map((b) => b.text).join("");
      cut = j.stop_reason === "max_tokens";
    } else {
      const ch = (j.choices || [])[0] || {}, m = ch.message || {};
      if (m.refusal) throw new AIError("refusal", "模型拒绝回答这个问题。换个说法再试。");
      text = Array.isArray(m.content) ? m.content.map((p) => p.text || "").join("") : m.content || "";
      cut = ch.finish_reason === "length";
    }
    text = text.replace(/^\s*<think>[\s\S]*?<\/think>\s*/, "").trim();
    if (!text) throw new AIError("empty", cut ? "回答还没写完就到长度上限了。换一个输出上限更高的模型，或把问题问小一点。" : "模型没有返回文字。");
    return cut ? text + "\n\n（回答到长度上限，被截断了）" : text;
  }

  async function models(c) {
    const base = cleanBase(c.base);
    const anth = c.fmt === "anthropic";
    const headers = anth ? { "x-api-key": c.key, "anthropic-version": "2023-06-01", "anthropic-dangerous-direct-browser-access": "true" } : c.key ? { Authorization: "Bearer " + c.key } : {};
    const j = await send(anth ? base.replace(/\/v1$/, "") + "/v1/models?limit=100" : base + "/models", "GET", headers);
    return (j.data || j.models || []).map((m) => m.id || m.name).filter(Boolean);
  }

  /* 从回答里取出 JSON：去掉代码围栏和前后的闲话；字符串里的真换行也修好 */
  function json(text) {
    const s = String(text), a = s.search(/[{\[]/), b = Math.max(s.lastIndexOf("}"), s.lastIndexOf("]"));
    if (a < 0 || b <= a) return null;
    const t = s.slice(a, b + 1);
    const fix = () => {
      let out = "", q = false;
      for (let i = 0; i < t.length; i++) {
        const ch = t[i];
        if (q && ch === "\\") { const n = t[i + 1] || ""; out += '"\\/bfnrtu'.includes(n) && n ? ch + n : "\\\\" + n; i++; continue; }
        if (ch === '"') q = !q;
        out += q && ch === "\n" ? "\\n" : q && ch === "\t" ? "\\t" : q && ch === "\r" ? "" : ch;
      }
      return JSON.parse(out.replace(/,(\s*[}\]])/g, "$1"));
    };
    return safe(() => JSON.parse(t), null) || safe(fix, null);
  }

  /* 要 JSON 的请求：第一次格式不对就请模型重写一次 */
  async function askJSON(opt, check) {
    let text = await call(opt), j = json(text);
    if (j && check(j)) return j;
    text = await call({ ...opt, messages: [...opt.messages, { role: "assistant", text }, { role: "user", text: "格式不对，程序读不了。请照要求只输出一个完整的 JSON，不要写别的文字。" }] });
    j = json(text);
    if (j && check(j)) return j;
    throw new AIError("format", "模型两次都没有按格式回答。换一个能力更强的模型，或再试一次。");
  }

  window.AI = { PRESETS, cfg, save, clear, ready, findHelper, call, models, json, askJSON, request, cleanBase, helperOn: () => !!helper, AIError };
})();
