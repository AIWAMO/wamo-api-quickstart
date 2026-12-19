# HTTP 200，网页没字？用离线实验看懂 Chat Completions 文本

[直接下载中文版 HTML](https://github.com/AIWAMO/wamo-api-quickstart/releases/download/stream-lab-v1.0.0/chat-stream-lab.html)或[英文版 HTML](https://github.com/AIWAMO/wamo-api-quickstart/releases/download/stream-lab-v1.0.0/chat-stream-lab-en.html)，再用浏览器打开。无需密钥、依赖、账号或服务器。打开文件本身不会请求联网；点击末尾的外部链接才会离开示例。

1. 选「普通回复」：读取 `choices[0].message.content`，整句一次出现。
2. 选「流式回复」：点「读取下一段」。有文本的 `choices[0]?.delta?.content` 逐段追加；只有角色、结束标记或用量的事件不追加。
3. HTTP 200 只说明请求获得了成功响应，不代表你的界面已经取对字段。这个离线实验模拟的是常见的纯文本 Chat Completions 结构，不涵盖 SSE 分帧、工具调用或 Responses API。

**中文乱码或 JSON 偶发解析失败？** 下一步做 [UTF-8 分块与 SSE 事件实验 / UTF-8 and SSE boundary lab](./sse-utf8-boundaries.md)，用 Node.js 离线复现。

[万模汇：从模型列表到首次调用](./README.md) · [接口文档](https://aiwmh.com/docs)

**English:** [Download the English HTML](https://github.com/AIWAMO/wamo-api-quickstart/releases/download/stream-lab-v1.0.0/chat-stream-lab-en.html) and open the saved file in your browser. Select **Full response** or **Streamed response**; use **Read next event** to step through the stream. No account, API key, network request, or billing is needed for the simulation.
