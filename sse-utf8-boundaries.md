# 中文流式输出乱码？先分清 UTF-8 字节块和 SSE 事件

网页冒出 `�`，或者偶尔在 `JSON.parse` 出错，不一定要换模型。网络给你的一个字节块，既可能切断一个汉字，也可能切断一个 SSE 事件。下面用一段合成的 Chat Completions 文本流，把两个问题放在同一次离线实验里。

1. **先解码字节。** 用同一个 `TextDecoderStream` 处理连续的 UTF‑8 字节。不要把每一块都当成独立字符串。
2. **再切事件。** SSE 用空行结束一个事件。跨块保留未读完的行与事件；同一事件中的多行 `data:` 用换行连接。
3. **最后取正文。** 拿到完整事件后再解析 JSON。只追加字符串型 `delta.content`；收到示例协议里的 `[DONE]` 才按正常结束处理，EOF 本身不当作这条合成流的成功结束信号。

## 本地复现

把下面代码保存为 `sse-utf8-demo.mjs`，用 Node.js 24 运行 `node sse-utf8-demo.mjs`。不用安装依赖、连网络或填密钥。它验证同一输入在所有两块切分和逐字节切分下，都应该得到同一条回复。

```js
import assert from 'node:assert/strict';

const enc = new TextEncoder();
const bytes = enc.encode([
  ': keep-alive\r\n\r\n',
  'data: {"choices":[{"delta":{"content":\r\n',
  'data: "你好🌍"}}]}\r\n\r\n',
  'data: {"choices":[{"delta":{"role":"assistant"}}]}\n\n',
  'data: {"choices":[]}\r\r',
  'data: {"choices":[{"delta":{"content":"！"}}]}\r\n\r\n',
  'data: [DONE]\r\n\r\n',
].join(''));

async function readText(chunks) {
  const input = new ReadableStream({
    start(controller) {
      for (const chunk of chunks) controller.enqueue(chunk);
      controller.close();
    },
  });
  const decoded = input.pipeThrough(new TextDecoderStream('utf-8'));
  let line = '', data = [], afterCR = false, text = '', done = false;
  function finishLine() {
    if (line === '') {
      if (data.length) {
        const payload = data.join('\n');
        data = [];
        if (payload === '[DONE]') {
          done = true;
        } else {
          const part = JSON.parse(payload).choices?.[0]?.delta?.content;
          if (typeof part === 'string') text += part;
        }
      }
    } else {
      const colon = line.indexOf(':');
      const field = colon < 0 ? line : line.slice(0, colon);
      if (field === 'data') {
        const value = colon < 0 ? '' : line.slice(colon + 1);
        data.push(value.startsWith(' ') ? value.slice(1) : value);
      }
    }
    line = '';
  }
  for await (const chunk of decoded) {
    for (const ch of chunk) {
      if (afterCR) {
        afterCR = false;
        if (ch === '\n') continue;
      }
      if (ch === '\r' || ch === '\n') {
        finishLine();
        if (done) return { text, done };
        afterCR = ch === '\r';
      } else {
        line += ch;
      }
    }
  }
  // EOF does not dispatch an event without its closing blank line.
  return { text, done };
}

const want = { text: '你好🌍！', done: true };
assert.deepEqual(await readText([bytes]), want);
for (let i = 1; i < bytes.length; i += 1) {
  assert.deepEqual(await readText([bytes.slice(0, i), bytes.slice(i)]), want);
}
assert.deepEqual(await readText(Array.from(bytes, b => Uint8Array.of(b))), want);
assert.deepEqual(await readText([enc.encode('data: [DONE]\n')]), { text: '', done: false });
const han = enc.encode('你');
assert.notEqual(
  [han.slice(0, 1), han.slice(1)].map(c => new TextDecoder().decode(c)).join(''),
  '你',
);
console.log(`OK: ${bytes.length - 1} possible splits, byte-by-byte, EOF, and negative control`);
```

这是调试练习，不是通用 SSE 客户端：只取 `data`，不实现重连、事件 ID、命名事件，不处理真实服务的身份验证或错误事件。生产应用应限制缓存大小、处理取消与断流，并按所用接口的文档判断结束信号；不要把这个练习直接作为生产解析器。

**English:** Byte chunks are not SSE events. Decode one byte stream, buffer lines until the blank event separator, and only then parse JSON. The fixture tests every two-chunk split without network access or credentials.

- 想先看普通和流式回复取正文的区别：[点开浏览器离线实验](./chat-stream-lab.md)
- 想接入万模汇：[从模型列表到首次调用](./README.md) · [接口文档](https://aiwmh.com/docs)
- 参考：[WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html#parsing-an-event-stream) · [WHATWG Encoding](https://encoding.spec.whatwg.org/#interface-textdecoderstream)
