// Entrega los MP4 con soporte de rangos (206). Safari en iPhone y el salto dentro del video lo necesitan.
export async function onRequestGet(context) {
  const range = context.request.headers.get('Range');
  const req = new Request(context.request.url, { headers: {} });
  const res = await context.env.ASSETS.fetch(req);
  if (res.status !== 200 || !(res.headers.get('Content-Type') || '').startsWith('video/')) return res;
  const headers = new Headers(res.headers);
  headers.set('Accept-Ranges', 'bytes');
  headers.set('Cache-Control', 'public, max-age=604800');
  const m = range && /^bytes=(\d*)-(\d*)$/.exec(range.trim());
  if (!m || (m[1] === '' && m[2] === '')) return new Response(res.body, { status: 200, headers });
  const buf = await res.arrayBuffer();
  const size = buf.byteLength;
  let start = m[1] === '' ? Math.max(0, size - Number(m[2])) : Number(m[1]);
  let end = m[1] === '' || m[2] === '' ? size - 1 : Math.min(Number(m[2]), size - 1);
  headers.delete('Content-Length');
  if (start > end || start >= size) {
    headers.set('Content-Range', `bytes */${size}`);
    return new Response(null, { status: 416, headers });
  }
  headers.set('Content-Range', `bytes ${start}-${end}/${size}`);
  headers.set('Content-Length', String(end - start + 1));
  return new Response(buf.slice(start, end + 1), { status: 206, headers });
}
