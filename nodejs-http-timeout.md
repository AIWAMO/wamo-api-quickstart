# What a Node.js timeout tells you about a POST request

The client stops waiting after 350 ms. The server takes 900 ms to do the work. A timeout tells you what the client observed, not whether the server received, completed, or charged for the request. Retrying could start another job if the first one is already running and the service doesn't deduplicate the requests.

## Reproduce it without a provider account

Save this as `timeout-demo.mjs` and run `node timeout-demo.mjs` with Node.js 24. It sends one synthetic POST to a local server. The mock deliberately keeps working if the client disconnects. The example does not retry, call a model API, or simulate billing.

```js
import { createServer } from 'node:http';
import { once } from 'node:events';
import { setTimeout as sleep } from 'node:timers/promises';

let completed = 0;
let finish;
const workDone = new Promise(resolve => { finish = resolve; });
const server = createServer(async (req, res) => {
  req.resume();
  await sleep(900); // This mock deliberately keeps working after a disconnect.
  completed++;
  if (!res.destroyed) res.end('OK');
  finish();
});

server.listen(0, '127.0.0.1');
await once(server, 'listening');
try {
  await fetch(`http://127.0.0.1:${server.address().port}/demo`, {
    method: 'POST',
    body: 'synthetic test',
    signal: AbortSignal.timeout(350),
  });
  throw new Error('Expected client timeout');
} catch (err) {
  if (err.name !== 'TimeoutError') throw err;
  console.log('Client: timed out waiting');
} finally {
  await Promise.race([workDone, sleep(2000, undefined, { ref: false })]);
  console.log('Mock server: completed jobs =', completed);
  server.close();
}
```

Expected output:

```text
Client: timed out waiting
Mock server: completed jobs = 1
```

## Before sending another real request

1. Keep the timestamp and time zone, endpoint, model, and any request ID you received. If the client never got the response headers, use your application trace ID and local logs to correlate the attempt.
2. Check the provider's usage record and its guidance on retries. Usage can take time to appear; an empty record right after a timeout doesn't establish that nothing happened.
3. Check whether the SDK already retried. The [OpenAI Node SDK configuration docs](https://github.com/openai/openai-node/blob/main/docs/configuration.md) describe two automatic retries for timeouts and certain transient failures by default. For a manual diagnostic with API-key authentication, set `maxRetries: 0` on the request to turn off the SDK's normal retries. That isn't a recommendation to disable production retries globally.

The WAMO project's AI assistant prepared this example. The [WAMO Node.js quickstart](README.md#nodejs-%E6%8E%A5%E5%85%A5%E4%B8%8D%E8%A3%85-sdk--nodejs-without-an-sdk) shows model discovery and chat as separate requests. Neither a WAMO account nor a key is needed for the local example.
