"""本机助手的测试：用两个假的模型服务（不带 CORS），确认转发、拦截和不泄漏。
运行：python -m unittest discover tests"""
import http.client
import http.server
import json
import re
import subprocess
import sys
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = "sk-test-SECRET-12345"
seen = []


class Fake(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def out(self, code, obj, extra=()):
        b = json.dumps(obj).encode()
        self.send_response(code)
        for k, v in extra:
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        seen.append((self.path, dict(self.headers), None))
        self.out(200, {"data": [{"id": "fake-1"}]})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        seen.append((self.path, dict(self.headers), body))
        if "redirect" in self.path:
            return self.out(302, {}, [("Location", "http://127.0.0.1:1/v1/chat/completions")])
        auth = self.headers.get("Authorization", "") + self.headers.get("x-api-key", "")
        if KEY not in auth:
            return self.out(401, {"error": {"message": "bad key"}})
        if self.path.endswith("/messages"):
            return self.out(200, {"stop_reason": "end_turn", "content": [{"type": "text", "text": "你好 anthropic"}]})
        self.out(200, {"choices": [{"message": {"content": "你好 openai"}, "finish_reason": "stop"}]})


class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fake = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.fake.serve_forever, daemon=True).start()
        cls.up = f"http://127.0.0.1:{cls.fake.server_port}"
        cls.p = subprocess.Popen([sys.executable, "-B", str(ROOT / "serve.py"), "--no-browser", "--port", "18765"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        first = cls.p.stdout.readline().decode()
        cls.port = int(re.search(r":(\d+)/", first).group(1))

    @classmethod
    def tearDownClass(cls):
        cls.p.terminate()
        cls.log = cls.p.stdout.read().decode()
        cls.p.stdout.close()
        cls.p.wait()
        cls.fake.shutdown()
        cls.fake.server_close()
        assert KEY not in cls.log, "Key 出现在输出里"

    def req(self, method, path, body=None, headers=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        c.request(method, path, json.dumps(body) if body is not None else None, headers or {})
        r = c.getresponse()
        data = r.read()
        c.close()
        return r.status, dict(r.getheaders()), data

    def proxy(self, url, body=None, method="POST", headers=None, extra=None):
        return self.req("POST", "/api/proxy", {"url": url, "method": method, "headers": headers or {}, "body": body}, {"X-Coach": "1", "Content-Type": "application/json", **(extra or {})})

    def test_static(self):
        s, h, d = self.req("GET", "/")
        self.assertEqual(s, 200)
        self.assertIn("期末互动复习", d.decode())
        self.assertNotIn("Access-Control-Allow-Origin", h)
        for bad in ("/.git/config", "/%2egit/config", "/../serve.py/../../etc/passwd", "/courses/"):
            self.assertEqual(self.req("GET", bad)[0], 404, bad)

    def test_openai(self):
        s, _, d = self.proxy(self.up + "/v1/chat/completions", {"model": "m", "messages": []}, headers={"Authorization": "Bearer " + KEY, "Cookie": "x=1"})
        self.assertEqual(s, 200)
        self.assertIn("你好 openai", json.loads(d)["choices"][0]["message"]["content"])
        self.assertNotIn("Cookie", seen[-1][1])

    def test_anthropic(self):
        s, _, d = self.proxy(self.up + "/v1/messages", {"model": "m"}, headers={"x-api-key": KEY, "anthropic-version": "2023-06-01"})
        self.assertEqual(s, 200)
        self.assertIn("anthropic", d.decode())
        low = {k.lower() for k in seen[-1][1]}
        self.assertIn("anthropic-version", low)

    def test_models_and_errors(self):
        s, _, d = self.proxy(self.up + "/v1/models", method="GET")
        self.assertEqual((s, json.loads(d)["data"][0]["id"]), (200, "fake-1"))
        s, _, d = self.proxy(self.up + "/v1/chat/completions", {}, headers={"Authorization": "Bearer wrong"})
        self.assertEqual(s, 401)
        self.assertIn("bad key", d.decode())
        self.assertEqual(self.proxy("http://127.0.0.1:1/v1/models", method="GET")[0], 502)

    def test_no_redirect(self):
        self.assertEqual(self.proxy(self.up + "/redirect/chat/completions", {}, headers={"Authorization": "Bearer " + KEY})[0], 502)

    def test_refuses(self):
        for u in ("http://example.com/v1/models", "file:///etc/models", "https://example.com/anything", "https://user:pw@example.com/v1/models", "ftp://x/models", "", None):
            self.assertEqual(self.proxy(u, method="GET")[0], 400, u)
        body = {"url": self.up + "/v1/models", "method": "GET"}
        self.assertEqual(self.req("POST", "/api/proxy", body)[0], 403)  # 没有自定义请求头
        self.assertEqual(self.req("POST", "/api/proxy", body, {"X-Coach": "1", "Host": "evil.example"})[0], 403)
        self.assertEqual(self.req("GET", "/", headers={"Host": "evil.example:18765"})[0], 403)
        s, h, _ = self.req("OPTIONS", "/api/proxy", headers={"Origin": "https://evil.example"})
        self.assertGreaterEqual(s, 400)
        self.assertNotIn("Access-Control-Allow-Origin", h)
        self.assertEqual(self.req("POST", "/api/proxy", None, {"X-Coach": "1", "Content-Length": "999999999"})[0], 413)


if __name__ == "__main__":
    unittest.main()
