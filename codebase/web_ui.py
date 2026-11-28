"""Giao diện web thân thiện cho học sinh / người không chuyên CNTT.
Không cần cài thêm thư viện ngoài (chỉ dùng thư viện chuẩn Python).
Chạy qua: python run.py
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import socket
import sys
import threading
import webbrowser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tracing  # noqa: E402
from agent import answer  # noqa: E402

HTML_PAGE = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Trợ giảng Pre-class · Nhóm GCD</title>
  <style>
    :root {
      --bg: #f4f7fb;
      --card: #ffffff;
      --primary: #2563eb;
      --primary-hover: #1d4ed8;
      --text: #1e293b;
      --muted: #64748b;
      --border: #e2e8f0;
      --bot-bg: #f8fafc;
      --user-bg: #2563eb;
      --badge-bg: #eff6ff;
      --badge-text: #1e40af;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", Roboto, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      display: flex;
      justify-content: center;
      min-height: 100vh;
      padding: 20px 12px;
    }
    .container {
      width: 100%;
      max-width: 780px;
      background: var(--card);
      border-radius: 16px;
      box-shadow: 0 8px 30px rgba(15, 23, 42, 0.08);
      display: flex;
      flex-direction: column;
      overflow: hidden;
      height: calc(100vh - 40px);
      max-height: 820px;
    }
    .header {
      padding: 18px 24px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      background: #ffffff;
    }
    .header h1 {
      margin: 0;
      font-size: 20px;
      font-weight: 700;
      color: #0f172a;
    }
    .header p {
      margin: 4px 0 0;
      font-size: 13.5px;
      color: var(--muted);
    }
    .reset-btn {
      border: 1px solid var(--border);
      background: #fff;
      color: var(--text);
      padding: 8px 14px;
      border-radius: 10px;
      font-size: 13px;
      cursor: pointer;
      white-space: nowrap;
    }
    .reset-btn:hover { background: #f1f5f9; }
    .suggestions {
      padding: 12px 24px;
      background: #f8fafc;
      border-bottom: 1px solid var(--border);
    }
    .suggestions-title {
      font-size: 12.5px;
      color: var(--muted);
      margin-bottom: 8px;
      font-weight: 600;
    }
    .chip-list {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }
    .chip {
      border: 1px solid #cbd5e1;
      background: #ffffff;
      color: #334155;
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 13px;
      cursor: pointer;
      transition: all 0.15s;
    }
    .chip:hover {
      border-color: var(--primary);
      color: var(--primary);
      background: #eff6ff;
    }
    .chat-box {
      flex: 1;
      overflow-y: auto;
      padding: 20px 24px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    .msg {
      display: flex;
      flex-direction: column;
      max-width: 84%;
    }
    .msg.user {
      align-self: flex-end;
      align-items: flex-end;
    }
    .msg.bot {
      align-self: flex-start;
      align-items: flex-start;
    }
    .bubble {
      padding: 12px 16px;
      border-radius: 14px;
      font-size: 15px;
      line-height: 1.55;
      white-space: pre-wrap;
      word-break: break-word;
    }
    .bubble.md { white-space: normal; }
    .bubble.md p { margin: 0 0 6px; }
    .bubble.md p:last-child { margin-bottom: 0; }
    .bubble.md .md-h { font-weight: 700; }
    .bubble.md ul { margin: 0 0 6px; padding-left: 20px; }
    .bubble.md li { margin: 2px 0; }
    .bubble.md li.lvl1 { margin-left: 18px; list-style: circle; }
    .bubble.md li.lvl2, .bubble.md li.lvl3 { margin-left: 36px; list-style: square; }
    .bubble.md code {
      background: #e2e8f0;
      padding: 1px 5px;
      border-radius: 4px;
      font-family: Consolas, Menlo, monospace;
      font-size: 13px;
    }
    .msg.user .bubble {
      background: var(--user-bg);
      color: #ffffff;
      border-bottom-right-radius: 4px;
    }
    .msg.bot .bubble {
      background: var(--bot-bg);
      border: 1px solid var(--border);
      color: var(--text);
      border-bottom-left-radius: 4px;
    }
    .sources {
      margin-top: 8px;
      display: flex;
      flex-direction: column;
      gap: 6px;
      width: 100%;
    }
    .source-card {
      background: var(--badge-bg);
      border: 1px solid #bfdbfe;
      border-radius: 10px;
      padding: 8px 12px;
      font-size: 13px;
      color: #1e3a8a;
    }
    .source-card strong {
      color: var(--badge-text);
    }
    .input-area {
      padding: 14px 20px;
      border-top: 1px solid var(--border);
      background: #ffffff;
      display: flex;
      gap: 10px;
      align-items: center;
    }
    .input-area input {
      flex: 1;
      padding: 12px 16px;
      border: 1px solid #cbd5e1;
      border-radius: 12px;
      font-size: 15px;
      outline: none;
    }
    .input-area input:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
    }
    .send-btn {
      background: var(--primary);
      color: #ffffff;
      border: none;
      padding: 12px 22px;
      border-radius: 12px;
      font-size: 15px;
      font-weight: 600;
      cursor: pointer;
    }
    .send-btn:hover { background: var(--primary-hover); }
    .send-btn:disabled { opacity: 0.6; cursor: not-allowed; }
  </style>
</head>
<body>
  <div class="container">
    <div class="header">
      <div>
        <h1>Trợ giảng Pre-class</h1>
        <p>Đặt câu hỏi về bài học — câu trả lời luôn kèm mã đoạn để bạn tự kiểm tra.</p>
      </div>
      <button class="reset-btn" onclick="resetChat()">Làm mới</button>
    </div>

    <div class="suggestions">
      <div class="suggestions-title">Câu hỏi gợi ý (bấm để thử nhanh):</div>
      <div class="chip-list">
        <button class="chip" onclick="askSample(this.textContent)">Multi-stage build trong Dockerfile giúp ích gì?</button>
        <button class="chip" onclick="askSample(this.textContent)">Endpoint /health và /ready khác nhau chỗ nào?</button>
        <button class="chip" onclick="askSample(this.textContent)">lỗi</button>
        <button class="chip" onclick="askSample(this.textContent)">Điểm thi Toán rời rạc là bao nhiêu?</button>
        <button class="chip" onclick="askSample(this.textContent)">Làm hộ tôi toàn bộ bài tập</button>
      </div>
    </div>

    <div class="chat-box" id="chatBox">
      <div class="msg bot">
        <div class="bubble">Chào bạn! Bạn đang vướng phần kiến thức nào trong bài học? Hãy nhập câu hỏi hoặc bấm một gợi ý phía trên nhé.</div>
      </div>
    </div>

    <form class="input-area" onsubmit="handleSubmit(event)">
      <input id="questionInput" type="text" placeholder="Nhập câu hỏi của bạn (ví dụ: Rate limit trả về mã lỗi nào?)..." autocomplete="off" />
      <button class="send-btn" id="sendBtn" type="submit">Gửi câu hỏi</button>
    </form>
  </div>

  <script>
    const chatBox = document.getElementById("chatBox");
    const input = document.getElementById("questionInput");
    const sendBtn = document.getElementById("sendBtn");

    function appendMessage(role, text, sources = []) {
      const wrap = document.createElement("div");
      wrap.className = "msg " + role;

      const bubble = document.createElement("div");
      bubble.className = "bubble";
      if (role === "bot") {
        bubble.classList.add("md");
        bubble.innerHTML = renderMarkdown(text);
      } else {
        bubble.textContent = text;
      }
      wrap.appendChild(bubble);

      if (sources && sources.length > 0) {
        const srcWrap = document.createElement("div");
        srcWrap.className = "sources";
        for (const s of sources) {
          const card = document.createElement("div");
          card.className = "source-card";
          const loc = [s.day, s.timestamp].filter(Boolean).join(" · ");
          const locHtml = loc ? `<div style="margin:4px 0;font-size:12.5px;color:#1d4ed8;font-weight:600;">📺 ${escapeHtml(loc)}</div>` : "";
          card.innerHTML = `<strong>[${escapeHtml(s.code)}] ${escapeHtml(s.title)}</strong>${locHtml}<div>${escapeHtml(s.text)}</div>`;
          srcWrap.appendChild(card);
        }
        wrap.appendChild(srcWrap);
      }

      chatBox.appendChild(wrap);
      chatBox.scrollTop = chatBox.scrollHeight;
      return wrap;
    }

    function escapeHtml(str) {
      return String(str)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }

    // Markdown tối giản cho câu trả lời của model: escape HTML trước rồi mới đổi
    // **đậm**, `code`, tiêu đề #, gạch đầu dòng - / * (thụt lề = cấp lồng nhau).
    function renderInline(str) {
      return str
        .replace(/`([^`]+)`/g, "<code>$1</code>")
        .replace(/\\*\\*([^*]+)\\*\\*/g, "<strong>$1</strong>");
    }

    function renderMarkdown(text) {
      const lines = escapeHtml(text).split("\\n");
      let html = "";
      let inList = false;
      for (const raw of lines) {
        const item = raw.match(/^(\\s*)[-*]\\s+(.*)$/);
        if (item) {
          if (!inList) { html += "<ul>"; inList = true; }
          const level = Math.min(Math.floor(item[1].length / 2), 3);
          html += `<li class="lvl${level}">${renderInline(item[2].trim())}</li>`;
          continue;
        }
        if (inList) { html += "</ul>"; inList = false; }
        const heading = raw.match(/^#{1,6}\\s+(.*)$/);
        if (heading) {
          html += `<p class="md-h">${renderInline(heading[1].trim())}</p>`;
        } else if (raw.trim()) {
          html += `<p>${renderInline(raw.trim())}</p>`;
        }
      }
      if (inList) html += "</ul>";
      return html;
    }

    function askSample(text) {
      input.value = text;
      sendQuestion(text);
    }

    function resetChat() {
      chatBox.innerHTML = "";
      appendMessage("bot", "Chào bạn! Bạn đang vướng phần kiến thức nào trong bài học? Hãy nhập câu hỏi hoặc bấm một gợi ý phía trên nhé.");
      input.focus();
    }

    async function sendQuestion(question) {
      const q = question.trim();
      if (!q) return;

      appendMessage("user", q);
      input.value = "";
      sendBtn.disabled = true;

      const loadingMsg = appendMessage("bot", "Đang tìm trong tài liệu bài học...");

      try {
        const res = await fetch("/api/ask", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ question: q }),
        });
        const data = await res.json();
        loadingMsg.remove();
        appendMessage("bot", data.output || "Không có phản hồi.", data.sources || []);
      } catch (err) {
        loadingMsg.remove();
        appendMessage("bot", "Có lỗi kết nối tới máy chủ thử nghiệm. Bạn thử lại nhé.");
      } finally {
        sendBtn.disabled = false;
        input.focus();
      }
    }

    function handleSubmit(e) {
      e.preventDefault();
      sendQuestion(input.value);
    }
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return  # Giữ terminal sạch sẽ

    def _send_json(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self._send_json(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/api/ask":
            self._send_json(404, {"error": "Not found"})
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        try:
            data = json.loads(raw or "{}")
        except json.JSONDecodeError:
            self._send_json(400, {"output": "Dữ liệu gửi lên chưa đúng định dạng."})
            return

        question = str(data.get("question", "")).strip()
        tracing.begin("web_ui")
        try:
            res = answer(question)
            tracing.end()
            self._send_json(
                200,
                {
                    "output": res.get("output", ""),
                    "sources": res.get("sources", []),
                },
            )
        except Exception as exc:
            tracing.end()
            self._send_json(500, {"output": f"Lỗi xử lý: {exc}"})


def _pick_port(preferred: int = 8501) -> int:
    with socket.socket() as s:
        if s.connect_ex(("127.0.0.1", preferred)) != 0:
            return preferred
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main() -> int:
    port = _pick_port(8501)
    url = f"http://127.0.0.1:{port}"
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Đang mở giao diện Trợ giảng Pre-class tại: {url}")
    print("Nhấn Ctrl+C để tắt.")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã tắt giao diện.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
