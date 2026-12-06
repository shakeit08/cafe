// 달콤 머지 카페 — 이어하기 코드 서버 (클라우드플레어 Worker)
//  POST /api/save  (본문: 저장 내용 JSON 글자)  → { code }   · 7일 보관
//  POST /api/load  (본문: 코드 8자)             → { save }   · 한 번 불러오면 지움
const ABC = '23456789ABCDEFGHJKMNPQRSTUVWXYZ';
const TTL = 7 * 24 * 3600, MAX = 400 * 1024;
const ALLOW = ['https://shakeit08.github.io'];
const cors = req => { const o = req.headers.get('Origin') || ''; return ALLOW.includes(o) ? { 'Access-Control-Allow-Origin': o, 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400', Vary: 'Origin' } : {}; };
const json = (req, o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...cors(req) } });
const newCode = () => { const b = crypto.getRandomValues(new Uint8Array(8)); let s = ''; for (const x of b) s += ABC[x % ABC.length]; return s; };
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (!url.pathname.startsWith('/api/')) return new Response('Not found', { status: 404 });
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(req) });
    if (req.method !== 'POST') return json(req, { error: 'method' }, 405);
    const body = await req.text();
    try {
      if (url.pathname === '/api/save') {
        if (!body || body.length > MAX) return json(req, { error: 'size' }, 413);
        let o = null; try { o = JSON.parse(body); } catch (_) { }
        if (!o || typeof o !== 'object' || Array.isArray(o)) return json(req, { error: 'bad' }, 400);
        for (let i = 0; i < 5; i++) {
          const c = newCode();
          if (await env.SAVES.get('c:' + c)) continue;
          await env.SAVES.put('c:' + c, body, { expirationTtl: TTL });
          return json(req, { code: 'CAFE-' + c.slice(0, 4) + '-' + c.slice(4) });
        }
        return json(req, { error: 'busy' }, 503);
      }
      if (url.pathname === '/api/load') {
        const c = body.toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/^CAFE/, '');
        if (c.length !== 8) return json(req, { error: 'bad' }, 400);
        const v = await env.SAVES.get('c:' + c);
        if (!v) return json(req, { error: 'none' }, 404);
        await env.SAVES.delete('c:' + c);
        return json(req, { save: v });
      }
    } catch (e) {
      // 무료 한도(하루 쓰기 횟수)를 넘으면 여기로 옴
      return json(req, { error: 'limit' }, 429);
    }
    return json(req, { error: 'path' }, 404);
  },
};
