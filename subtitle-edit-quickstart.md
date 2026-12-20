# Subtitle Edit：先试译两条字幕，再处理整段视频

[English](#english) · [API 快速入门](./README.md) · [Subtitle Edit 5.5.0](https://github.com/SubtitleEdit/subtitleedit/releases/tag/v5.5.0)

把下面的示例保存为 UTF-8 的 `subtitle-test.srt`，用它先检查翻译结果是否正确、字幕时间码是否保留。不需要上传原视频。

```srt
1
00:00:02,000 --> 00:00:04,000
The kettle is ready.

2
00:00:05,000 --> 00:00:07,000
Please leave the blue cup here.
```

1. 打开示例字幕，进入 **Translate → Auto-translate…**，选 **OpenAI Compatible API**。源语言选 English，目标语言自选。先不用 Advanced，以免把额外字幕上下文送往远程服务。
2. URL 填 `https://aiwmh.com/v1/chat/completions`。Model 填账号可用、支持聊天的完整模型 ID，并先核对[模型价格](https://aiwmh.com/pricing)。API Key 只填在你信任的本机应用中，不要放进命令行参数、截图或共享配置。
3. 只测试这两条。远程模型会收到送去翻译的文字，请勿用未公开的素材测试。另存为 `subtitle-test-translated.srt`，检查译文含义和两行时间码，再决定是否翻译长片。真实请求可能计费；超时后先查用量，不要反复点翻译。

**验证范围：** 用官方 Linux x64 SeConv 5.5.0 在本机模拟接口跑过两条字幕，导出时间码不变。另测确认该版本的普通引擎会把 `/v1` 自动补齐到 `/v1/chat/completions`；上面写全路径是为了让目标清楚。桌面步骤依据[官方字幕翻译文档](https://github.com/SubtitleEdit/subtitleedit/blob/v5.5.0/docs/features/auto-translate.md)，未实测桌面界面或万模汇线上调用。

## English

Save the sample above as `subtitle-test.srt` (UTF-8), then open **Translate → Auto-translate…** in Subtitle Edit and choose **OpenAI Compatible API**. Set English as the source and choose a target language. Leave Advanced off for this small test; it can send extra subtitle context to the remote endpoint.

Use `https://aiwmh.com/v1/chat/completions`, an exact chat-capable model ID available to your account, and a key entered only in a trusted local app. [Check the model price](https://aiwmh.com/pricing) first. Translate just the two non-sensitive cues, save a separate file, and compare both timestamps before processing a full subtitle file. A live request can incur charges.

Verified with the official SeConv 5.5.0 Linux x64 release against a local mock: both cue timestamps were preserved, and `/v1` was completed to `/v1/chat/completions`. The desktop instructions are documentation-based. No live WAMO request was made.
