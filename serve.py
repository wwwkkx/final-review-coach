#!/usr/bin/env python3
"""本机助手：打开网页，并把 AI 请求从你的电脑转发给你填的模型服务。

为什么需要它：很多模型服务不允许网页直接调用（浏览器的 CORS 限制）。
它只用 Python 标准库，只监听 127.0.0.1，别的电脑连不进来；不保存、不打印 Key 和内容。

用法：python serve.py            打开浏览器
      python serve.py --port 9000 --no-browser
"""
import argparse
import http.server
import json
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCAL = {"localhost", "127.0.0.1", "::1"}
PATHS = re.compile(r"/(chat/completions|messages|models)$")  # 只转发这三种接口
MAX_BODY = 40 * 1024 * 1024
TIMEOUT = 300
SEND = {"content-type", "authorization", "x-api-key", "anthropic-version"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """不跟着跳转走，免得 Key 被带到别的网站。"""

    def redirect_request(self, *a, **k):
        return None


def check_url(url):
    u = urllib.parse.urlsplit(str(url))
    if not u.hostname or u.username or not PATHS.search(u.path):
        return "地址不对：只能转发 /chat/completions、/messages、/models"
    if u.scheme == "https" or (u.scheme == "http" and u.hostname in LOCAL):
        return ""
    return "地址要用 https://（本机模型可以用 http://localhost）"


class Handler(http.server.SimpleHTTPRequestHandler):
    server_version = "final-review-coach"
    sys_version = ""
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript; charset=utf-8", ".svg": "image/svg+xml", ".md": "text/plain; charset=utf-8", "": "application/octet-stream"}

    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, *a):
        pass  # 什么都不记

    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def host_ok(self):
        host = self.headers.get("Host", "")
        name = host.rsplit(":", 1)[0].strip("[]")
        return name in LOCAL

    def reply(self, code, obj):
        body = obj if isinstance(obj, bytes) else json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if not self.host_ok():
            return self.reply(403, {"error": "只接受本机访问"})
        path = urllib.parse.unquote(self.path.split("?")[0])
        if path == "/api/health":
            return self.reply(200, {"ok": True, "app": "final-review-coach"})
        if any(p.startswith(".") for p in path.split("/") if p):
            return self.reply(404, {"error": "没有这个文件"})
        super().do_GET()

    def list_directory(self, path):
        self.reply(404, {"error": "没有这个文件"})

    def do_POST(self):
        # 自定义请求头让别的网站发不过来：浏览器会先问 OPTIONS，而这里从不答应
        if not self.host_ok() or self.headers.get("X-Coach") != "1":
            return self.reply(403, {"error": "只接受这个网页发来的请求"})
        if self.path != "/api/proxy":
            return self.reply(404, {"error": "没有这个接口"})
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= MAX_BODY:
                return self.reply(413, {"error": "内容太大"})
            req = json.loads(self.rfile.read(size))
            url, method = req["url"], req.get("method", "POST")
            headers = {k: v for k, v in (req.get("headers") or {}).items() if k.lower() in SEND}
        except (ValueError, KeyError, TypeError, AttributeError):
            return self.reply(400, {"error": "请求格式不对"})
        bad = check_url(url)
        if bad or method not in ("GET", "POST"):
            return self.reply(400, {"error": bad or "方法不对"})
        data = json.dumps(req["body"], ensure_ascii=False).encode() if method == "POST" and req.get("body") is not None else None
        try:
            r = urllib.request.Request(url, data=data, headers={**headers, "User-Agent": "final-review-coach"}, method=method)
            handlers = [NoRedirect]
            if urllib.parse.urlsplit(url).hostname in LOCAL:
                handlers.append(urllib.request.ProxyHandler({}))
            with urllib.request.build_opener(*handlers).open(r, timeout=TIMEOUT) as res:
                return self.reply(res.status, res.read())
        except urllib.error.HTTPError as e:
            code = e.code if e.code >= 400 else 502
            body = e.read()
            return self.reply(code, body if body.strip().startswith(b"{") else {"error": f"对方返回 {e.code}"})
        except (urllib.error.URLError, OSError, ssl.SSLError, ValueError) as e:
            why = getattr(e, "reason", e)
            return self.reply(502, {"error": f"连不上模型服务：{type(why).__name__}。检查网络、地址，或电脑的代理设置。"})


def main():
    ap = argparse.ArgumentParser(description="期末互动复习的本机助手")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    if sys.stdout and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    http.server.ThreadingHTTPServer.allow_reuse_address = sys.platform != "win32"
    for port in range(a.port, a.port + 10):
        try:
            srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
            break
        except OSError:
            continue
    else:
        sys.exit("找不到空的端口，换一个：python serve.py --port 9000")
    url = f"http://localhost:{port}/"
    print(f"已经打开：{url}\n复习时不要关掉这个窗口。要结束就按 Ctrl+C，或直接关掉窗口。", flush=True)
    if not a.no_browser:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n已结束")


if __name__ == "__main__":
    main()
