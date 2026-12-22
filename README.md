# WAMO 万模汇 API Quickstart

[官网 / Website](https://aiwmh.com/) · [接入文档 / API docs](https://aiwmh.com/docs) · [模型价格 / Model pricing](https://aiwmh.com/pricing)

**先离线试 / Try offline:** [流式回复实验 / Streaming lab](./chat-stream-lab.md) · [Vercel AI SDK 本地模拟 / Local mock](./vercel-ai-sdk-quickstart.md)

**发第一次请求 / Make your first request:** [Postman](#postman-快速上手--postman-quickstart) · [Python SDK](#python-sdk-快速上手--python-sdk-quickstart)

**应用接入 / App setup:** [Subtitle Edit：试译两条字幕 / Translate two test cues](./subtitle-edit-quickstart.md)

## 中文：从模型列表到第一次请求

1. [注册万模汇](https://aiwmh.com/sign-up)；已有账号请[登录](https://aiwmh.com/sign-in)。进入账号后创建 API Key。密钥只在本地配置，不要贴到 GitHub、聊天截图或前端代码。
2. OpenAI 兼容客户端的 Base URL 填 `https://aiwmh.com/v1`。先用自己的密钥请求 `GET /v1/models`，从返回结果选一个账号可访问、支持聊天的模型 ID。
3. 发请求前查看该模型的价格。将下面的 `YOUR_MODEL_ID` 换成实际 ID，向 `POST /v1/chat/completions` 发送 JSON。首次验证建议用一句无敏感信息的短提示词，并在控制台核对用量。

## English: From model discovery to your first request

1. [Create a WAMO account](https://aiwmh.com/sign-up) or [sign in](https://aiwmh.com/sign-in), then create an API key. Keep it in a private environment variable, not a repository or frontend app.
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


## Python SDK 快速上手 / Python SDK quickstart

**安装前：** 运行 `python --version`。这个示例固定的依赖需要 Python 3.11 或更新版本；旧版本可以先用 [Postman](#postman-快速上手--postman-quickstart)。

**Before installing:** Run `python --version`. This example’s pinned dependencies require Python 3.11 or later. On an older version, use [Postman](#postman-快速上手--postman-quickstart) instead.

[下载 Python 示例 / Download the Python example](./wamo_python_quickstart.py)。在本机终端运行，密钥输入不会回显。先运行 `list`，选账号可用的聊天模型并核对[价格](https://aiwmh.com/pricing)，再运行 `chat`。该示例不自动重试、不跟随重定向。

Run locally with hidden key input. `list` only fetches the model list; run `chat` separately after checking model access and pricing. Verified with simulated responses, not live calls.

## Vercel AI SDK 快速上手 / Vercel AI SDK quickstart

[查看 Node.js 接入示例 / Open the Node.js guide](./vercel-ai-sdk-quickstart.md)。先离线验证 SDK 请求的地址、鉴权头和模型 ID。选好聊天模型并核对价格后，再单独发一次真实请求。

Verify the endpoint, authorization header, and model ID with a local mock. Choose a chat model and check pricing before sending a separate live request.

## Postman 快速上手 / Postman quickstart

[固定版本 v1.0.0 / Versioned release v1.0.0](https://github.com/AIWAMO/wamo-api-quickstart/releases/tag/postman-v1.0.0) · 适合首次接入及复现问题 / For first-time setup and reproducible troubleshooting.

[下载 v1.0.0 集合 / Download v1.0.0 collection](https://github.com/AIWAMO/wamo-api-quickstart/blob/488663ce9bc98cfbcc12a6d60136365639dbfa89/WAMO.postman_collection.json)（在文件页点 Raw 或下载按钮）。在 Postman 里导入 JSON，选中一个私有环境，将自己的 API Key 填入仅本地使用的 `wamo_api_key`。首次接入时，打开第 1 条请求（模型列表），单独点 **Send**。把 `model_id` 改成账号可用的聊天模型，核对[价格](https://aiwmh.com/pricing)，再单独发送第 2 条。不要直接点 **Run Collection**：默认会依次运行两条请求，第 2 条可能产生费用。示例未进行线上实测。

Import the JSON into Postman and set `wamo_api_key` as a local value in a private environment. For initial setup, open request 1 (model list) and select **Send**. Set the collection variable `model_id` to a chat model available to your account and check its [price](https://aiwmh.com/pricing) before sending request 2 separately. Don’t use **Run Collection** for this check: it runs both requests by default, and the second request may incur charges. The collection contains no key and was not tested against the live API.


**直接导入，无需下载文件 / Import without downloading:** 复制下面的地址，粘贴到 Postman 的 **Import** 中。Copy the URL below and paste it into **Import** in Postman.

```text
https://raw.githubusercontent.com/AIWAMO/wamo-api-quickstart/488663ce9bc98cfbcc12a6d60136365639dbfa89/WAMO.postman_collection.json
```

建议使用 Postman 桌面版。如果用网页版，请手动选择 [Desktop Agent](https://learning.postman.com/docs/getting-started/basics/about-postman-agent)，让请求从本机发出。

Use the Postman desktop app. In Postman web, manually select [Desktop Agent](https://learning.postman.com/docs/getting-started/basics/about-postman-agent) to send requests from your computer.

**已导入旧版？** 请从上面的链接重新导入。发送前确认两个请求都发往 `https://aiwmh.com`，不要把万模汇密钥用于其他域名。

**Already imported an older copy?** Reimport it from the link above. Before sending either request, confirm it targets `https://aiwmh.com`. Don’t use your WAMO key on another domain.




**改了模型 ID，还是用了旧值？** 发送前，在第 2 条请求的 Body 里把鼠标移到 `{{model_id}}` 上，核对显示的值和作用域。当前环境里的同名变量会覆盖集合变量；如果看到旧值，先切换到万模汇专用环境，再修正或移除该环境中的 `model_id`。密钥仍只保存在私有环境的本地值里。参见 [Postman 变量说明](https://learning.postman.com/latest-v-12/docs/use/send-requests/variables/use-variables)。

**Changed the model ID but still seeing the old value?** In request 2’s Body, hover over `{{model_id}}` to check its current value and scope before sending. A variable in the active environment overrides a collection variable with the same name. Select your WAMO-only environment and correct or remove its `model_id`. Keep the API key in a local value in your private environment.

**其他客户端 / Other API clients:** [Hoppscotch：导入后核对鉴权继承 / Check inherited auth](https://github.com/hoppscotch/hoppscotch/discussions/6929) · [Bruno：导入并检查本地集合 / Import and inspect the local collection](https://github.com/usebruno/bruno/discussions/10096)。只验证了导入结果，未发送真实请求。 Import output verified; no live request sent.

## Apifox 快速上手 / Apifox quickstart

1. 下载 [WAMO Postman 集合 v1.0.0](https://github.com/AIWAMO/wamo-api-quickstart/blob/488663ce9bc98cfbcc12a6d60136365639dbfa89/WAMO.postman_collection.json)。在自己的 Apifox 项目中打开 **项目设置 → 导入数据 → Postman**，上传 JSON。按 [Apifox 导入文档](https://docs.apifox.com/import-postman)，如果预览里有与集合同名的环境，勾选它，导入后切换到该环境。
2. 发送前核对 `GET https://aiwmh.com/v1/models` 与 `POST https://aiwmh.com/v1/chat/completions`，两处都只有一个 `/v1`。确认两条请求的 Bearer Token 都引用 `{{wamo_api_key}}`；若没有继承鉴权，请在请求中补上这个变量引用。只把密钥填到私有环境的[本地值](https://docs.apifox.com/global-environment-session-variables)，远程值留空，不要分享或导出密钥。 首次带密钥调试请用 Apifox 桌面端：项目的「请求代理」用「使用软件代理」，软件设置的「接口请求代理配置」选「不使用代理」，并确认当前环境的服务没有单独指定代理。本地值只决定密钥存在哪里；不要在云端 Agent 或公开文档调试页输入真实密钥。参考 [Apifox 请求代理设置](https://docs.apifox.com/request-proxy-debugging)。
3. 先获取模型列表，把 `model_id` 设成账号可用的聊天模型 ID，再核对[价格](https://aiwmh.com/pricing)后发送一条不含敏感信息的短文本。此集合在 Apifox 中的导入和线上调用尚未实测。

In your Apifox project, go to **Project Settings → Import Data → Postman** and upload the same JSON. If an environment with the collection name is offered, import and select it. Verify both URLs above contain exactly one `/v1` and both requests use Bearer `{{wamo_api_key}}`. Set the key as a local value only, leave the remote value blank, and do not share or export the key. For a first request with a real key, use Apifox Desktop. In the project, select **Use app proxy** (`使用软件代理`), set the app’s API request proxy to **No proxy** (`不使用代理`), and check that the selected environment’s service does not override it. A local value only controls storage. Do not enter a real key in a cloud agent or a public documentation runner. See [Apifox’s request proxy settings](https://docs.apifox.com/request-proxy-debugging). List your available models first, set `model_id` to an available chat model, and check [pricing](https://aiwmh.com/pricing) before sending. These steps follow Apifox’s documentation; this import and live calls were not tested.


## Windows PowerShell：不用安装 SDK / No SDK needed

在同一个 PowerShell 窗口运行以下两段。输入密钥时不会回显，也不用把密钥写进命令或脚本。不要打印或分享 `$headers`。

Run both blocks in the same PowerShell window. Enter your WAMO key at the hidden prompt, not in a command or script. Do not print or share `$headers`.

### 1. 获取模型 ID / List model IDs

```powershell
$base = 'https://aiwmh.com/v1'
$key = Read-Host 'WAMO API key' -AsSecureString
$headers = @{ Authorization = 'Bearer ' + ([System.Net.NetworkCredential]::new('', $key)).Password }
$models = Invoke-RestMethod -UseBasicParsing -Method Get -Uri "$base/models" -Headers $headers -TimeoutSec 30 -MaximumRedirection 0
$models.data | Select-Object -ExpandProperty id
```

### 2. 发送一条短文本 / Send one short message

从列表选一个支持聊天的模型 ID，先核对[模型价格](https://aiwmh.com/pricing)。请求超时后，重试前先核对用量。模型列表能打开不代表聊天请求一定成功。

Choose an available chat model ID and check [pricing](https://aiwmh.com/pricing) first. If the chat request times out, check usage before retrying. A successful model-list request does not guarantee chat access.

```powershell
$modelId = Read-Host 'Chat model ID'
$body = @{
  model = $modelId
  messages = @(@{ role = 'user'; content = 'Reply with one word: OK.' })
  stream = $false
} | ConvertTo-Json -Depth 5
$result = Invoke-RestMethod -UseBasicParsing -Method Post -Uri "$base/chat/completions" -Headers $headers -ContentType 'application/json; charset=utf-8' -Body $body -TimeoutSec 60 -MaximumRedirection 0
$result.choices[0].message.content
Remove-Variable -Name key,headers -ErrorAction SilentlyContinue
```

第一步返回 401 时，检查是不是用的万模汇密钥、密钥是否有效；若第二步失败，先核对模型 ID、聊天能力和账号权限。用完关闭窗口。示例依据 [PowerShell 文档](https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/invoke-restmethod?view=powershell-5.1)和[万模汇文档](https://aiwmh.com/docs)编写，未使用真实密钥在线实测。

For a 401 in step 1, check that your key belongs to WAMO and is active. For a failure in step 2, check the model ID, chat support, and account access. Close the window when finished. The examples follow the linked docs and were not tested with a live WAMO key.


## Open WebUI 接入 / Open WebUI setup

1. 在自己管理的 Open WebUI 中，进入管理员的 **Settings → Connections**，在 **OpenAI API** 下添加连接。Base URL 填 `https://aiwmh.com/v1`，不要填 `/docs`、`/models` 或 `/chat/completions`。确认域名后，在连接设置中输入万模汇 API Key，不要把密钥贴到聊天、截图或公共实例。
2. 先点 **Verify Connection**。只想在选择器中显示一个或几个模型时，用 **Model IDs** 填入账号的 `GET /v1/models` 返回的确切 ID。若校验出现 `401` 或 `403`，先核对密钥和权限；手填 ID 并不能解决鉴权错误。
3. 核对[模型价格](https://aiwmh.com/pricing)后，再发送一条不含敏感信息的简短文本。模型列表能读到不代表该模型能聊天，也不代表工具调用、图片或流式响应都兼容。

In an Open WebUI instance you administer, add an **OpenAI API** connection under **Settings → Connections** and set its URL to `https://aiwmh.com/v1`. Enter the WAMO key only in the private connection settings. Verify the connection first; use **Model IDs** to filter to exact IDs your key can see. If you get `401` or `403`, check the key and permissions rather than working around the error by manually entering a model ID. Check [pricing](https://aiwmh.com/pricing) before sending one short, non-sensitive chat prompt.

依据 [Open WebUI 兼容连接文档](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-openai-compatible/) 和[万模汇文档](https://aiwmh.com/docs)编写，未用真实账户进行端到端测试。 This guide follows the linked integration docs; a live WAMO connection in Open WebUI was not tested.


## All API Hub：先看模型列表 / List models first

1. 如果你已经使用 All API Hub，在扩展设置里打开 **API 凭据库 → 添加 API 凭据**，类型选 **OpenAI Compatible**，Base URL 填 `https://aiwmh.com/v1`。核对域名后，只在自己信任的浏览器配置中输入万模汇 API Key；这一步不需要站点管理令牌或 Cookie。
2. 如果只是查模型，把这个凭据的余额与用量查询设为 **禁用**。保存后在凭据卡片点 **在模型列表中打开**。先不要点 **测试 API** 或 **CLI 兼容性测试**：生成类测试可能计费。能读到模型列表，也不等于该模型能聊天或支持特定 CLI。
3. 扩展会在本地保存完整密钥；界面遮罩不等于加密。不要分享导出内容、备份或含密钥的链接。如果不需要同步，不要把此凭据加入 WebDAV 备份。

In All API Hub, add an **OpenAI Compatible** credential profile with base URL `https://aiwmh.com/v1`. Use a WAMO API key, not an account management token or cookie. For model discovery only, disable balance and usage queries and choose **Open in Model List**, not an API or CLI test. Generative tests can incur charges. The extension stores the full key locally, and exports or backups can contain it. Keep them private.

配置依据 [All API Hub 凭据库文档](https://all-api-hub.qixing1217.top/api-credential-profiles.html)和[万模汇 API 文档](https://aiwmh.com/docs)整理，未用真实账号实测。 The configuration is documentation-based; it was not tested with a live WAMO account.

## Node.js 接入：不装 SDK / Node.js without an SDK

只在本机或服务端运行。通过私有进程环境设置 `WAMO_API_KEY`，不要写进脚本、前端代码或仓库。把下方脚本保存为 `wamo-smoke.mjs`。用 `list` 查看模型 ID；从中选一个账号可用的聊天模型并核对[价格](https://aiwmh.com/pricing)，再运行 `chat`。`chat` 可能计费，超时后先核对用量再重试。

Run this locally or on your server, never in a browser bundle. Provide `WAMO_API_KEY` through a private process environment and save the script as `wamo-smoke.mjs`. Run `list` first. Choose an available chat model and check its [price](https://aiwmh.com/pricing) before running `chat`, which can incur charges. If it times out, check usage before retrying.

```sh
node wamo-smoke.mjs list
```

```sh
node wamo-smoke.mjs chat "YOUR_MODEL_ID"
```

```js
// Server-side Node.js only. This script does not retry or follow redirects.
const [action, model, ...extra] = process.argv.slice(2);
if (
  extra.length ||
  !((action === 'list' && model === undefined) || (action === 'chat' && model?.trim()))
) {
  console.error('Usage: node wamo-smoke.mjs list | chat "MODEL_ID"');
  process.exit(2);
}
const key = process.env.WAMO_API_KEY?.trim();
if (!key) {
  console.error('Set WAMO_API_KEY in your private process environment.');
  process.exit(2);
}

const chat = action === 'chat';
const path = chat ? '/v1/chat/completions' : '/v1/models';
const headers = { Authorization: `Bearer ${key}` };
if (chat) headers['Content-Type'] = 'application/json';

try {
  const response = await fetch(`https://aiwmh.com${path}`, {
    method: chat ? 'POST' : 'GET',
    headers,
    redirect: 'manual',
    signal: AbortSignal.timeout(30_000),
    ...(chat ? { body: JSON.stringify({
      model,
      messages: [{ role: 'user', content: 'Reply with one word: OK.' }],
      stream: false,
    }) } : {}),
  });
  if (!response.ok) {
    await response.body?.cancel();
    console.error(`HTTP ${response.status} on ${path}; no retry or redirect.`);
    if (chat && (response.status === 504 || response.status === 524)) {
      console.error('Check usage before retrying; the server may have completed the request.');
    }
    process.exitCode = 1;
  } else {
    const json = await response.json();
    if (chat) {
      const answer = json.choices?.[0]?.message?.content;
      if (typeof answer !== 'string' || !answer.trim()) throw new Error('Invalid chat response');
      console.log(answer);
    } else {
      if (!Array.isArray(json.data)) throw new Error('Invalid model list');
      for (const modelInfo of json.data) {
        if (typeof modelInfo?.id === 'string') console.log(modelInfo.id);
      }
    }
  }
} catch {
  console.error(`Request failed or returned an unexpected response on ${path}.`);
  if (chat) console.error('Check usage before retrying; the server may have completed the request.');
  process.exitCode = 1;
}
```

在 Node.js 24 上通过模拟响应验证，未使用真实密钥调用万模汇。 / Verified against mock responses on Node.js 24; no live WAMO request was made.

请求超时后，先查用量再决定是否重试。[Node.js 本地复现实验 / Reproduce a POST timeout locally](./nodejs-http-timeout.md)（英文，无需密钥 / English, no key needed）。

## 接入排查与技术支持 / Troubleshooting and support

**查得到模型，但对话报错？** 先从 `GET /v1/models` 复制完整 ID，再到[模型广场](https://aiwmh.com/pricing)按 ID 搜索，核对账号可用分组、接口类型和价格。`/v1/chat/completions` 与 `/v1/responses` 不是同一个接口，模型在目录中可见也不代表你的密钥有权限调用。

**报错怎么反馈？** 联系[万模汇技术支持](mailto:support@aiwmh.com)，附上出错时间和时区、客户端及版本、请求路径、完整模型 ID、HTTP 状态码、请求 ID（如果有）和脱敏报错。不要发送 API Key、Authorization 请求头、完整日志或原始提示词。

**Model listed but chat fails?** Copy the exact ID returned by `GET /v1/models`. Look it up in the [model catalog](https://aiwmh.com/pricing) to check the group, endpoint type, and price. `/v1/chat/completions` and `/v1/responses` are different; a public listing does not grant your key access.

**Need help?** Contact [WAMO technical support](mailto:support@aiwmh.com) with the time and time zone, client version, endpoint path, exact model ID, HTTP status, request ID (if present), and a redacted error. Leave out API keys, authorization headers, full logs, and original prompts.


## Pydantic AI 接入 / Pydantic AI quickstart

Pydantic AI 2.83.0：第三方兼容接口建议使用 `OpenAICompatibleProvider` 和 `OpenAIChatModel`，而不是默认的 Responses API。基础地址填 `https://aiwmh.com/v1`，不要填完整的 `/chat/completions`。参见 [官方兼容接口说明](https://github.com/pydantic/pydantic-ai/blob/main/docs/models/compatible-apis.md)。

For a third-party Chat Completions endpoint, use `OpenAICompatibleProvider` with `OpenAIChatModel`. This keeps the provider distinct from OpenAI and avoids assuming Responses API support. Choose a chat model ID visible to your own account via the model-list step above; check [pricing](https://aiwmh.com/pricing) before running the following live example.

使用 Python 3.12 的独立虚拟环境 / In a Python 3.12 virtual environment:

```bash
python -m pip install "pydantic-ai-slim[openai]==2.83.0" "openai==3.74.1" "httpx2==2.18.1"
```

下面会请求真实接口，可能计费。先核对模型及价格，不要填写或分享任何其他服务的密钥。 This example makes a real, potentially billable request. Enter your WAMO key only at the local hidden prompt.

```python
import asyncio
import os
from getpass import getpass

os.environ["PYDANTIC_AI_NO_VERSION_CHECK"] = "1"

import httpx2
from openai import AsyncOpenAI
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai_compatible import OpenAICompatibleProvider

async def main():
    model_id = input("Available chat model ID: ").strip()
    if not model_id or input("Checked model price? Type yes: ") != "yes":
        return
    key = getpass("WAMO API key: ")
    if not key:
        return
    async with httpx2.AsyncClient(follow_redirects=False, trust_env=False) as http:
        client = AsyncOpenAI(base_url="https://aiwmh.com/v1", api_key=key,
                             http_client=http, max_retries=0, timeout=30)
        model = OpenAIChatModel(model_id, provider=OpenAICompatibleProvider(
            "wamo", openai_client=client))
        agent = Agent(model, retries=0)
        result = await agent.run("Reply with one word: OK.")
        print(result.output)

asyncio.run(main())
```

**离线验证 / Offline verification (2026-12-23):** 使用上述固定版本和模拟 HTTP transport 验证：`/v1` 与 `/v1/` 均生成 `/v1/chat/completions`；仅填域名会漏掉 `/v1`，填完整聊天路径会重复拼接。模拟 401、429 在关闭重试后各只发送一次；普通模拟响应解析出 `OK`。模型 ID 保留斜杠。未联机验证真实模型、工具调用或 Responses API。

The same pinned packages were checked with a mock HTTP transport: `/v1` and `/v1/` resolve correctly, a bare host omits `/v1`, and a full chat path is appended twice. Mock 401 and 429 each produced one request with retries disabled. A simulated reply returned `OK`. Model IDs containing a slash were preserved. No live WAMO call was made; tool calling and Responses API compatibility were not tested. The sample disables automatic HTTP redirects and environment-proxy inheritance; check usage before retrying a timed-out request.


## R / RStudio 与 Positron 接入 / R and Positron quickstart

面向数据分析开发者：先在本地用虚构数据做一次文本请求，不要把原始客户数据、代码库或数据表传给模型。For data-analysis developers, start with a synthetic summary, not a real customer dataset or source tree. [注册 / Sign up](https://aiwmh.com/sign-up) · [登录 / Sign in](https://aiwmh.com/sign-in). Create a WAMO key and choose an available Chat Completions model from the model-list step above; check its account-specific [price](https://aiwmh.com/pricing) before connecting or calling a model.

### Positron / Posit Assistant (2026.11+)

在命令面板运行 **Posit Assistant: Configure AI Providers**，选择 **Add provider or engine → Add custom provider…**，名称填 WAMO，类型选 OpenAI Compatible。Base URL 填 `https://aiwmh.com/v1`，只在可信的本地凭据输入框填自己的 WAMO Key。新版建议独立自定义 Provider，而不是旧版单一的 OpenAI Compatible 项；2026.10 已迁移旧设置到 `providers.json`。不要在 JSON 中写入密钥。

In Positron 2026.11+, open **Posit Assistant: Configure AI Providers**, select **Add provider or engine → Add custom provider…**, name it WAMO and select OpenAI Compatible. Use `https://aiwmh.com/v1` (not the complete chat endpoint); enter the key in the trusted client credential field, not in the provider JSON file. Use a separate custom entry rather than repurposing the legacy singleton. Selecting or saving a provider does not prove that chat or agent tools work; use a synthetic project and review what data the assistant can access. Agent steps may incur additional calls and costs.

[Positron provider docs](https://positron.posit.co/assistant-providers.html) · [Posit Assistant custom providers](https://assistant.posit.co/docs/getting-started/providers/#custom-providers). GUI and live requests have not been tested. / 此路径依据当前官方文档整理，未实测界面或线上请求。

### R / ellmer 0.5.2 (Chat Completions)

使用 `chat_openai_compatible()` 而非 `chat_openai()`：后者在新版 ellmer 中调用 Responses API。安装 ellmer（此例按 0.5.2 源码核对），在安全的本地进程环境中设置 `WAMO_API_KEY`，不要在脚本或项目的 .Renviron 里填写实际密钥。用完关闭本地进程。

Use `chat_openai_compatible()` rather than `chat_openai()`, which targets Responses in current ellmer. Install ellmer, provide `WAMO_API_KEY` through your private local process environment, not in source or a project .Renviron, and choose the exact chat model ID. Run only after confirming price; this sends a potentially billable request.

```r
# install.packages("ellmer")
wamo_example <- function() {
  if (utils::packageVersion("ellmer") != "0.5.2")
    stop("Review the installed ellmer version before using this example.")
  credentials <- function() {
    key <- Sys.getenv("WAMO_API_KEY")
    if (!nzchar(key)) stop("Set WAMO_API_KEY in your private environment.")
    key
  }
  model <- trimws(readline("Available chat model ID: "))
  if (!nzchar(model) || readline("Price checked? Type yes: ") != "yes")
    return(invisible(NULL))
  old <- options(ellmer_max_tries = 1, ellmer_timeout_s = 30)
  on.exit(options(old), add = TRUE)
  chat <- ellmer::chat_openai_compatible(
    base_url = "https://aiwmh.com/v1", name = "WAMO",
    model = model, credentials = credentials, echo = "none"
  )
  # Synthetic aggregate values; no files or real rows are uploaded.
  demo <- c(12, 18, 24)
  prompt <- sprintf("Synthetic test: n=%d, mean=%.1f. Summarize in one sentence.",
                    length(demo), mean(demo))
  print(chat$chat(prompt))
}
wamo_example()
```

**Source review (2026-12-23) / 源码核对：** [ellmer v0.5.2 provider](https://github.com/tidyverse/ellmer/blob/v0.5.2/R/provider-openai-compatible.R) appends `/chat/completions` and adds Bearer auth; [request helper](https://github.com/tidyverse/ellmer/blob/v0.5.2/R/httr2.R) defaults to up to three tries, limited to one here; [Chat implementation](https://github.com/tidyverse/ellmer/blob/v0.5.2/R/chat.R) uses non-streaming for `echo = "none"`. On a timeout or 429, verify usage before retrying. No R runtime or live WAMO test was performed; no tool-calling, structured-output, or price-estimate guarantee. 这里只核对源码，未在 R 运行时或真实接口实测；出现超时或 429 先查用量，再决定是否重试。实际费用以万模汇控制台为准，不以 SDK 的估算为准。
