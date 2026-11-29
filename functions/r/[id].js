/* 短いリンク /r/xxxxxxx を開いたら、預かった記録を入れたゲームのページへ移動する */
export async function onRequestGet({ params, env, request }) {
  const home = new URL('/', request.url);
  const id = String(params.id || '');
  if (!env.REC || !/^[A-Za-z0-9]{4,12}$/.test(id)) return Response.redirect(home.toString(), 302);
  const code = await env.REC.get(id);
  if (code) home.hash = 'rec=' + code;
  return Response.redirect(home.toString(), 302);
}
