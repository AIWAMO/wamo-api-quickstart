# WAMO 万模汇 API Quickstart

[官网 / Website](https://aiwmh.com/) · [接入文档 / API docs](https://aiwmh.com/docs) · [模型价格 / Model pricing](https://aiwmh.com/pricing)

## 中文：从模型列表到第一次请求

1. [注册或登录万模汇](https://aiwmh.com/sign-up)，在账号内创建 API Key。密钥只在本地配置，不要贴到 GitHub、聊天截图或前端代码。
2. OpenAI 兼容客户端的 Base URL 填 `https://aiwmh.com/v1`。先用自己的密钥请求 `GET /v1/models`，从返回结果选一个账号可访问、支持聊天的模型 ID。
3. 发请求前查看该模型的价格。将下面的 `YOUR_MODEL_ID` 换成实际 ID，向 `POST /v1/chat/completions` 发送 JSON。首次验证建议用一句无敏感信息的短提示词，并在控制台核对用量。

## English: From model discovery to your first request

1. [Create or sign in to a WAMO account](https://aiwmh.com/sign-up) and create an API key. Keep it in a private environment variable, not a repository or frontend app.
2. Set your OpenAI-compatible client’s base URL to `https://aiwmh.com/v1`. Call `GET /v1/models` with your WAMO key. Pick a chat model ID available to your account.
3. Check the model price first. Replace `YOUR_MODEL_ID` below and send the JSON to `POST /v1/chat/completions` with the headers `Authorization: Bearer YOUR_WAMO_API_KEY` and `Content-Type: application/json`.

```json
{
  "model": "YOUR_MODEL_ID",
  "messages": [{"role": "user", "content": "Reply with one word: OK."}],
  "stream": false
}
```

This example follows the project’s API documentation. It is not a response sample or a promise of free usage. Model availability and charges depend on your account and the current catalog.
