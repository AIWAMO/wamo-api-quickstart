# Vercel AI SDK 接入万模汇｜Chat Completions quickstart

开发者笔记（万模汇项目）。如果你接的是 OpenAI 兼容网关、只需要跑通一次普通文本对话，显式用 **`chatModel()`**。不要拿 Responses 路线的结果来判断 Chat Completions 能不能用。

**For Node.js / server-side code.** Pass an explicit Chat Completions model to `generateText()`. The first example below uses a local mock; it doesn't contact WAMO, need an API key, or incur usage charges.

## 1. 不用密钥，先确认 SDK 发了什么｜Run it offline first

In a clean folder with Node.js 24, install the versions used for this example:

```sh
npm install --save-exact ai@7.1.1 @ai-sdk/openai-compatible@3.0.100
```

保存为 `verify-wamo.mjs`，运行 `node verify-wamo.mjs`。自定义 `fetch` 只返回本地构造的响应；断言请求地址、认证头、请求方法和模型名。

```js
import assert from 'node:assert/strict';
import { generateText } from 'ai';
import { createOpenAICompatible } from '@ai-sdk/openai-compatible';

let calls = 0;
const wamo = createOpenAICompatible({
  name: 'wamo',
  baseURL: 'https://aiwmh.com/v1',
  apiKey: 'offline-placeholder',
  fetch: async (input, init) => {
    calls += 1;
    const request = new Request(input, init);
    assert.equal(request.url, 'https://aiwmh.com/v1/chat/completions');
    assert.equal(request.method, 'POST');
    assert.equal(request.headers.get('authorization'), 'Bearer offline-placeholder');
    const body = await request.json();
    assert.equal(body.model, 'offline-model');
    assert.equal(body.messages.at(-1).content, 'Say hello.');
    assert.notEqual(body.stream, true);
    return Response.json({
      id: 'offline-completion',
      created: 0,
      model: 'offline-model',
      object: 'chat.completion',
      choices: [{
        index: 0,
        message: { role: 'assistant', content: 'Hello from the offline fixture.' },
        finish_reason: 'stop',
      }],
      usage: { prompt_tokens: 3, completion_tokens: 6, total_tokens: 9 },
    });
  },
});

const result = await generateText({
  model: wamo.chatModel('offline-model'),
  prompt: 'Say hello.',
  maxRetries: 0,
});
assert.equal(result.text, 'Hello from the offline fixture.');
assert.equal(calls, 1);
console.log('OK: one offline POST; expected path, headers and parsed text.');
```

## 2. 真正接入时｜Make one deliberate live request

- [注册万模汇](https://aiwmh.com/sign-up?utm_source=github&utm_medium=developer_docs&utm_campaign=quickstart&utm_content=vercel_ai_sdk)，已有账号请[登录](https://aiwmh.com/sign-in)。在控制台创建 API Key，只放在服务端环境变量 `WAMO_API_KEY`；不要用前端可见的环境变量，也不要把密钥贴进命令、截图或 GitHub。
- 用 [模型列表与首次请求快速入门](./README.md) 查出当前账号可用的 **聊天模型** ID，放入 `WAMO_MODEL`。先看[计费](https://aiwmh.com/pricing)。模型列表可读不等于聊天请求一定成功。
- [Create a WAMO account](https://aiwmh.com/sign-up?utm_source=github&utm_medium=developer_docs&utm_campaign=quickstart&utm_content=vercel_ai_sdk) or [sign in](https://aiwmh.com/sign-in), then create an API key in the dashboard. Set `WAMO_API_KEY` on the server only. Use the [model-list guide](./README.md) to find a chat model available to your account, set its exact ID as `WAMO_MODEL`, and check [pricing](https://aiwmh.com/pricing).
- Save as `wamo-chat.mjs`. This example **sends a real request** and may incur charges. Run it only after checking access and pricing.

```js
import { generateText } from 'ai';
import { createOpenAICompatible } from '@ai-sdk/openai-compatible';

const key = process.env.WAMO_API_KEY?.trim();
const modelId = process.env.WAMO_MODEL?.trim();
if (!key || !modelId) throw new Error('Set WAMO_API_KEY and WAMO_MODEL on the server.');

const wamo = createOpenAICompatible({
  name: 'wamo',
  baseURL: 'https://aiwmh.com/v1',
  apiKey: key,
  fetch: (input, init) => {
    const request = new Request(input, init);
    if (request.url !== 'https://aiwmh.com/v1/chat/completions' || request.method !== 'POST') {
      throw new Error('Refusing to send the key to an unexpected endpoint.');
    }
    return fetch(request, { redirect: 'error' });
  },
});

const { text } = await generateText({
  model: wamo.chatModel(modelId),
  prompt: 'Reply with one short greeting.',
  maxRetries: 0,
  abortSignal: AbortSignal.timeout(30_000),
});
console.log(text);
```

如果报 **404**，先确认 base URL 到 `/v1` 为止，不要再追加 `/chat/completions`；再确认模型 ID。报 **401** 先查是不是同一个服务商的密钥。若超时，先查实际用量再决定是否重试；超时不证明上游没有处理。

**Verification scope:** the first snippet checks the SDK with a synthetic response. Live WAMO calls, streaming, tool calls and structured outputs were not tested here. See the [AI SDK provider reference](https://ai-sdk.dev/providers/openai-compatible-providers) and [WAMO docs](https://aiwmh.com/docs).
