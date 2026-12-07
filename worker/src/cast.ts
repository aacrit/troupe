// Audition clips for the cast, served from R2 (media never goes in git).
// GET /cast/<id>.ogg only: the name is checked before R2 is touched, so a
// request can never read outside the cast's flat list of clips.

export interface CastEnv {
  CAST?: R2Bucket;
}

const CLIP = /^\/cast\/([a-z0-9-]{1,40})\.ogg$/;

/** The clip's R2 key for a request path, or null if the path is not a valid clip name. */
export function castKey(pathname: string): string | null {
  const m = CLIP.exec(pathname);
  return m ? `${m[1]}.ogg` : null;
}

export async function handleCast(env: CastEnv, pathname: string): Promise<Response> {
  const key = castKey(pathname);
  if (!key || !env.CAST) return new Response("Not found", { status: 404 });
  const obj = await env.CAST.get(key);
  if (!obj) return new Response("Not found", { status: 404 });
  return new Response(obj.body, {
    headers: {
      "content-type": "audio/ogg",
      // Clips are immutable per name: a new take ships under a new name.
      "cache-control": "public, max-age=86400",
      etag: obj.httpEtag,
    },
  });
}
