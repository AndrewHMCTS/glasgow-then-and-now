import { describe, expect, it } from "vitest";
import { SseParser, readSse } from "./sse";

describe("SseParser", () => {
  it("handles events split across chunks", () => {
    const p = new SseParser();
    expect(p.push('event: text\ndata: {"delta":"Hel')).toEqual([]);
    expect(p.push('lo"}\n\nevent: done\ndata: {}\n\n')).toEqual([
      { event: "text", data: { delta: "Hello" } },
      { event: "done", data: {} },
    ]);
  });

  it("skips malformed data and comment-only blocks", () => {
    const p = new SseParser();
    expect(p.push(": ping\n\nevent: x\ndata: {nope\n\nevent: y\ndata: 1\n\n")).toEqual([
      { event: "y", data: 1 },
    ]);
  });
});

describe("readSse", () => {
  it("reads a byte stream", async () => {
    const bytes = new TextEncoder().encode('event: meta\r\ndata: {"conversation_id":"c"}\r\n\r\n');
    const body = new ReadableStream<Uint8Array>({
      start(c) {
        c.enqueue(bytes.slice(0, 10));
        c.enqueue(bytes.slice(10));
        c.close();
      },
    });
    const out = [];
    for await (const e of readSse(body)) out.push(e);
    expect(out).toEqual([{ event: "meta", data: { conversation_id: "c" } }]);
  });
});
