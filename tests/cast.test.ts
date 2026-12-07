import { describe, expect, it } from "vitest";
import { castKey, handleCast } from "../worker/src/cast";

describe("cast clips", () => {
  it("maps a valid clip path to its key", () => {
    expect(castKey("/cast/anaya.ogg")).toBe("anaya.ogg");
    expect(castKey("/cast/meher-2.ogg")).toBe("meher-2.ogg");
  });

  it("refuses anything that is not a flat, lower-case .ogg name", () => {
    for (const p of ["/cast/../secret.ogg", "/cast/a/b.ogg", "/cast/Anaya.ogg", "/cast/anaya.wav", "/cast/.ogg", "/cast/anaya.ogg/x"]) {
      expect(castKey(p)).toBeNull();
    }
  });

  it("answers 404 without touching R2 for a bad name, and when the bucket is missing", async () => {
    let touched = false;
    const bucket = { get: async () => { touched = true; return null; } } as unknown as R2Bucket;
    expect((await handleCast({ CAST: bucket }, "/cast/../x.ogg")).status).toBe(404);
    expect(touched).toBe(false);
    expect((await handleCast({}, "/cast/anaya.ogg")).status).toBe(404);
  });

  it("serves a stored clip as cacheable audio/ogg", async () => {
    const bucket = {
      get: async (key: string) => (key === "anaya.ogg" ? { body: "OGG", httpEtag: '"e1"' } : null),
    } as unknown as R2Bucket;
    const res = await handleCast({ CAST: bucket }, "/cast/anaya.ogg");
    expect(res.status).toBe(200);
    expect(res.headers.get("content-type")).toBe("audio/ogg");
    expect(res.headers.get("cache-control")).toContain("max-age");
    expect((await handleCast({ CAST: bucket }, "/cast/zara.ogg")).status).toBe(404);
  });
});
