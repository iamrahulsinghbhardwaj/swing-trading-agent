"""A stand-in for the Responses API: a 429 first, then a normal answer. Free, and needs no key.

Run it with: uv run python -m tools.fake_openai
Restart it before testing the second client, because only the first request gets the 429.
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any

HOST, PORT = "127.0.0.1", 8765

ANSWER: dict[str, Any] = {
    "id": "resp_fake",
    "object": "response",
    "created_at": 0,
    "model": "gpt-6-luna",
    "status": "completed",
    "parallel_tool_calls": True,
    "tool_choice": "auto",
    "tools": [],
    "output": [
        {"id": "rs_fake", "type": "reasoning", "summary": []},
        {
            "id": "msg_fake",
            "type": "message",
            "role": "assistant",
            "status": "completed",
            "content": [{"type": "output_text", "text": "A stand-in answer.", "annotations": []}],
        },
    ],
    "usage": {
        "input_tokens": 120,
        "input_tokens_details": {"cached_tokens": 0},
        "output_tokens": 45,
        "output_tokens_details": {"reasoning_tokens": 40},
        "total_tokens": 165,
    },
}
LIMITED = {"error": {"message": "Slow down.", "type": "rate_limit_error", "code": "rate_limit"}}


class FakeOpenAI(HTTPServer):
    def __init__(self, port: int = PORT) -> None:
        super().__init__((HOST, port), Handler)
        self.requests_seen = 0


class Handler(BaseHTTPRequestHandler):
    server: FakeOpenAI  # pyright: ignore[reportIncompatibleVariableOverride]

    def do_POST(self) -> None:
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        self.server.requests_seen += 1
        first = self.server.requests_seen == 1
        status, payload = (429, LIMITED) if first else (200, ANSWER)
        print(f"request {self.server.requests_seen}: {self.path} -> {status}", flush=True)
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        """Silence the default log. do_POST prints a clearer line."""


if __name__ == "__main__":
    print(f"Listening on http://{HOST}:{PORT}/v1. Stop with Ctrl+C.", flush=True)
    try:
        FakeOpenAI().serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
