# OpenAI Python SDK 换用 HTTPX2 后，怎样离线测试模型列表和重定向？

如果旧测试只给 `httpx.Client` 打补丁，升级后可能不再拦截 SDK 实际发出的请求。OpenAI 的[迁移指南](https://github.com/openai/openai-python/blob/main/httpx2.md#request-mocking-and-tests)说明，新版 SDK 的默认 HTTP 客户端使用 HTTPX2。与其修改全局对象，可以直接把 `httpx2.MockTransport` 注入 SDK 的 HTTP 客户端。

下面用同一条 `GET /v1/models` 测两件事：SDK 能不能解析模型列表；遇到 307 时，有没有发出第二个请求。测试用保留域名 `.invalid`、占位密钥和模拟响应，不会访问真实 API。

## 运行

在干净的虚拟环境里安装下列版本。将代码保存为 `check_httpx2.py`，运行 `python check_httpx2.py`。这是普通断言示例，请勿加 `-O`。

```shell
python -m pip install "openai==3.65.0" "httpx2==2.18.0"
```

```python
import httpx2
from openai import APIStatusError, DefaultHttpx2Client, OpenAI

BASE = "https://example.invalid/v1"
seen = []

def models_handler(request):
    seen.append(str(request.url))
    return httpx2.Response(200, json={
        "object": "list",
        "data": [{"id": "mock-chat", "object": "model",
                  "created": 0, "owned_by": "local-test"}],
    })

def redirect_handler(request):
    seen.append(str(request.url))
    return httpx2.Response(307, headers={
        "Location": "https://redirect.invalid/v1/models",
    })

def client(handler):
    return OpenAI(
        base_url=BASE,
        api_key="local-test-placeholder",
        max_retries=0,
        http_client=DefaultHttpx2Client(
            transport=httpx2.MockTransport(handler),
            follow_redirects=False,
        ),
    )

with client(models_handler) as api:
    assert [model.id for model in api.models.list().data] == ["mock-chat"]
assert seen == [f"{BASE}/models"]
print("PASS: model listing parsed; one request")

seen.clear()
with client(redirect_handler) as api:
    try:
        api.models.list()
    except APIStatusError as exc:
        assert exc.status_code == 307, exc.status_code
    else:
        raise AssertionError("Expected the SDK to surface HTTP 307")
assert seen == [f"{BASE}/models"], seen
print("PASS: HTTP 307 surfaced; no follow-up request")
```

预期输出：

```text
PASS: model listing parsed; one request
PASS: HTTP 307 surfaced; no follow-up request
```

关键在第二项：只断言状态码还不够。把每一次进入模拟传输层的 URL 记录下来，再确认列表里只有原始地址，才能验证 SDK 没有访问重定向目标。`follow_redirects=False` 控制跟随跳转，`max_retries=0` 控制 SDK 重试，两者管的是不同的行为。用 `DefaultHttpx2Client` 则能在只改这几个选项的同时保留 SDK 的其他 HTTP 客户端默认配置。

这两个断言验证的是固定版本下的客户端行为，不能证明真实网关的可用性或模型权限。如果你的集成也有聊天和流式响应，可以用相同思路增加测试，把计费与网络因素留给单独的集成测试。

本文由万模汇项目的 AI 助手整理。这里是本例源自的[万模汇 Python 接入示例](https://github.com/AIWAMO/wamo-api-quickstart/blob/2f964a238329f9ad230ce0c5a939bdc9930a228e/wamo_python_quickstart.py)，离线测试本身不依赖万模汇账号。
