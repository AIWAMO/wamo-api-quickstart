"""WAMO Python SDK quickstart | 万模汇 Python SDK 快速接入

Install in a virtual environment: python -m pip install openai==3.65.0 httpx2==2.18.0
Run from a local terminal:
    python wamo_python_quickstart.py list
    python wamo_python_quickstart.py chat YOUR_MODEL_ID

List first; before chat, verify account access and https://aiwmh.com/pricing.
Chat can incur charges. Enter the key at the hidden prompt, not in a command.
先查模型，再核对价格并单独发对话。密钥只在终端隐藏提示中输入。
Docs / 文档: https://aiwmh.com/docs
"""

import argparse
from getpass import GetPassWarning, getpass
import sys
import warnings

import httpx2
from openai import APIConnectionError, APIStatusError, APITimeoutError, OpenAI

BASE_URL = "https://aiwmh.com/v1"


def run(client, command, model=None):
    if command == "list":
        # Read the initial page only; never iterate into follow-up requests.
        models = client.models.list().data
        for item in models:
            print(item.id)
        if not models:
            print("No models on the first page / 首页没有返回模型。")
        return
    result = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Reply with one word: OK."}],
        stream=False,
    )
    text = result.choices[0].message.content if result.choices else None
    if not isinstance(text, str) or not text.strip():
        raise ValueError("No text in the first choice / 第一个候选没有文本。")
    print(text)


def main(argv=None, *, transport=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="list models / 获取模型列表")
    chat = sub.add_parser("chat", help="send one potentially billable chat / 发一条可能计费的对话")
    chat.add_argument("model")
    args = parser.parse_args(argv)
    model = getattr(args, "model", None)
    if model is not None and not model.strip():
        parser.error("model ID must not be blank / 模型 ID 不能为空")
    try:
        with warnings.catch_warnings():
            # Abort instead of falling back to a visible prompt.
            warnings.simplefilter("error", GetPassWarning)
            key = getpass("WAMO API key / 万模汇密钥: ").strip()
    except (EOFError, GetPassWarning, KeyboardInterrupt):
        print("Use a terminal with hidden input / 请在支持隐藏输入的终端运行。", file=sys.stderr)
        return 2
    if not key:
        print("An API key is required / 需要 API 密钥。", file=sys.stderr)
        return 2
    try:
        with OpenAI(api_key=key, base_url=BASE_URL, max_retries=0, timeout=30.0,
                    http_client=httpx2.Client(follow_redirects=False, transport=transport)) as client:
            run(client, args.command, model)
    except APITimeoutError:
        print("Timed out; no retry / 请求超时，未重试。", file=sys.stderr)
        if args.command == "chat":
            print("Check usage before retrying / 重试前先查用量。", file=sys.stderr)
        return 1
    except APIStatusError as exc:
        print(f"HTTP {exc.status_code}; no retry / 未重试。", file=sys.stderr)
        if args.command == "chat" and exc.status_code >= 500:
            print("Check usage before retrying / 重试前先查用量。", file=sys.stderr)
        return 1
    except APIConnectionError:
        print("Connection failed; no retry / 连接失败，未重试。", file=sys.stderr)
        if args.command == "chat":
            print("Check usage before retrying / 重试前先查用量。", file=sys.stderr)
        return 1
    except (AttributeError, TypeError, ValueError):
        print("Unexpected response / 返回格式不符合预期。", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
