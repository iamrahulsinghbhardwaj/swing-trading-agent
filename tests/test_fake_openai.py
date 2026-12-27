import threading
from collections.abc import Iterator

import httpx
import pytest

from tools.fake_openai import FakeOpenAI


@pytest.fixture
def url() -> Iterator[str]:
    server = FakeOpenAI(port=0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/v1"
    server.shutdown()
    server.server_close()


def test_first_request_is_limited_then_answers(url: str) -> None:
    replies = [httpx.post(f"{url}/responses", json={}) for _ in range(2)]
    assert [r.status_code for r in replies] == [429, 200]
    assert replies[1].json()["output"][0]["type"] == "reasoning"
