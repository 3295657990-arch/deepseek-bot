#!/usr/bin/env python3
"""Ask DeepSeek a question and print the answer.

Usage:
    DEEPSEEK_API_KEY=sk-... python3 scripts/ask_deepseek.py "你的问题"

Environment:
    DEEPSEEK_API_KEY  required, your DeepSeek API key
    DEEPSEEK_MODEL    optional, default deepseek-chat
    DEEPSEEK_BASE     optional, default https://api.deepseek.com
"""

import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_BASE = "https://api.deepseek.com"
DEFAULT_MODEL = "deepseek-chat"


def ask(question: str) -> str:
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        sys.exit("missing DEEPSEEK_API_KEY")

    base = os.environ.get("DEEPSEEK_BASE", DEFAULT_BASE).rstrip("/")
    model = os.environ.get("DEEPSEEK_MODEL", DEFAULT_MODEL)

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "你是一个严谨、简洁的中文助手。"},
            {"role": "user", "content": question},
        ],
        "stream": False,
    }
    req = urllib.request.Request(
        f"{base}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:500]
        sys.exit(f"DeepSeek API error {exc.code}: {detail}")
    except urllib.error.URLError as exc:
        sys.exit(f"cannot reach DeepSeek API: {exc.reason}")

    return data["choices"][0]["message"]["content"].strip()


def main() -> None:
    question = " ".join(sys.argv[1:]).strip() or "用一句话介绍你自己"
    print(ask(question))


if __name__ == "__main__":
    main()
