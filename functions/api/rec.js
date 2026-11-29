/* 人生の記録を預かって、短いID（/r/xxxxxxx）を返す（Cloudflare Pages Functions）
   使うには、Pages の設定で KV 名前空間を変数名「REC」でバインドする。
   バインドがない・GitHub Pages のときは、ゲーム側が自動で長いリンク（#rec=）に切り替える。 */
const ABC = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz';
const TTL = 60 * 60 * 24 * 365 * 2; // 2年で消える

export async function onRequestPost({ request, env }) {
  if (!env.REC) return new Response('storage not configured', { status: 503 });
  let body;
  try { body = await request.json(); } catch (e) { return new Response('bad request', { status: 400 }); }
  const code = String((body && body.code) || '');
  // ゲームが作る記録コードだけ受け付ける（先頭1文字＋URLに使える文字、長さに上限）
  if (!/^[dqzp][A-Za-z0-9_-]{16,6000}$/.test(code)) return new Response('bad code', { status: 400 });
  // 同じ記録なら同じID（重複して保存しない）
  const h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(code)));
  let id = '';
  for (let i = 0; i < 7; i++) id += ABC[h[i] % 62];
  await env.REC.put(id, code, { expirationTtl: TTL });
  return Response.json({ id });
}
