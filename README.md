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


## Postman 快速上手 / Postman quickstart

[下载集合 / Download collection](./WAMO.postman_collection.json)（在文件页点 Raw 或下载按钮）。在 Postman 里导入 JSON，选中一个私有环境，将自己的 API Key 填入仅本地使用的 `wamo_api_key`。先运行模型列表请求，再把 `model_id` 改成账号可用的聊天模型。发送聊天请求前请核对价格。示例未进行线上实测。

Import the JSON into Postman and set `wamo_api_key` as a local value in a private environment. Run the model list request first, set the collection variable `model_id`, then check the price before sending chat. The collection contains no key and was not tested against the live API.


**直接导入，无需下载文件 / Import without downloading:** 复制下面的地址，粘贴到 Postman 的 **Import** 中。Copy the URL below and paste it into **Import** in Postman.

```text
https://raw.githubusercontent.com/AIWAMO/wamo-api-quickstart/main/WAMO.postman_collection.json
```


## Apifox 快速上手 / Apifox quickstart

1. 下载 [WAMO Postman 集合](./WAMO.postman_collection.json)。在自己的 Apifox 项目中打开 **项目设置 → 导入数据 → Postman**，上传 JSON。按 [Apifox 导入文档](https://docs.apifox.com/import-postman)，如果预览里有与集合同名的环境，勾选它，导入后切换到该环境。
2. 发送前核对 `GET https://aiwmh.com/v1/models` 与 `POST https://aiwmh.com/v1/chat/completions`，两处都只有一个 `/v1`。确认两条请求的 Bearer Token 都引用 `{{wamo_api_key}}`；若没有继承鉴权，请在请求中补上这个变量引用。只把密钥填到私有环境的[本地值](https://docs.apifox.com/global-environment-session-variables)，远程值留空，不要分享或导出密钥。
3. 先获取模型列表，把 `model_id` 设成账号可用的聊天模型 ID，再核对[价格](https://aiwmh.com/pricing)后发送一条不含敏感信息的短文本。此集合在 Apifox 中的导入和线上调用尚未实测。

In your Apifox project, go to **Project Settings → Import Data → Postman** and upload the same JSON. If an environment with the collection name is offered, import and select it. Verify both URLs above contain exactly one `/v1` and both requests use Bearer `{{wamo_api_key}}`. Set the key as a local value only, leave the remote value blank, and do not share or export the key. List your available models first, set `model_id` to an available chat model, and check [pricing](https://aiwmh.com/pricing) before sending. These steps follow Apifox’s documentation; this import and live calls were not tested.
