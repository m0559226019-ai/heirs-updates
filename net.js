// Duels between two phones, and a world shared by three. A six-digit room code is all the players share: it names a hidden meeting place on public message relays and locks everything said there.
// Once the two phones find each other they talk directly (WebRTC); when their networks forbid that, the same words travel through the relay instead.
const RELAY = ['wss://broker.emqx.io:8084/mqtt', 'wss://broker.hivemq.com:8884/mqtt', 'wss://test.mosquitto.org:8081/mqtt'];
const ICE = [{ urls: ['stun:stun.l.google.com:19302', 'stun:stun.cloudflare.com:3478'] }];
const te = new TextEncoder(), td = new TextDecoder(), rid = n => [...crypto.getRandomValues(new Uint8Array(n))].map(x => x.toString(16).padStart(2, '0')).join('');

// the smallest useful part of MQTT 3.1.1: join, listen, speak, stay awake
const mq = (url, topic, on, up, down) => {
  let ws, tm, ok = false, buf = new Uint8Array(0); try { ws = new WebSocket(url, 'mqtt'); } catch (e) { down(); return { send() { }, close() { }, get ok() { return false; } }; } ws.binaryType = 'arraybuffer';
  const str = s => { const b = te.encode(s); return [b.length >> 8, b.length & 255, ...b]; }, pk = (h, body) => { const l = []; let n = body.length; do { let d = n % 128; n = n >> 7; if (n) d |= 128; l.push(d); } while (n); const o = new Uint8Array(1 + l.length + body.length); o[0] = h; o.set(l, 1); o.set(body, 1 + l.length); if (ws.readyState === 1) ws.send(o); };
  ws.onopen = () => pk(0x10, [...str('MQTT'), 4, 2, 0, 30, ...str('wsh' + rid(8))]);
  ws.onmessage = e => { const x = new Uint8Array(e.data), y = new Uint8Array(buf.length + x.length); y.set(buf); y.set(x, buf.length); buf = y; for (;;) { if (buf.length < 2) return; let n = 0, i = 1, m = 1, b; do { if (i >= buf.length) return; b = buf[i++]; n += (b & 127) * m; m *= 128; } while (b & 128 && i < 5); if (n > 200000) return ws.close(); if (buf.length < i + n) return; const h = buf[0] >> 4, p = buf.slice(i, i + n); buf = buf.slice(i + n);
      if (h === 2) { if (p[1]) return ws.close(); pk(0x82, [0, 1, ...str(topic), 0]); tm = setInterval(() => pk(0xc0, []), 20000); } else if (h === 9) { ok = true; up(); } else if (h === 3) { const t = p[0] << 8 | p[1]; on(p.slice(2 + t)); } } };
  ws.onclose = () => { clearInterval(tm); const w = ok; ok = false; down(w); }; ws.onerror = () => { };
  return { send(t, b) { if (ok && ws.bufferedAmount < 60000) pk(0x30, [...str(t), ...b]); }, close() { clearInterval(tm); try { ws.close(); } catch (e) { } }, get ok() { return ok; } };
};

/**
 * Open a room (its code given back) or enter one. A duel's room holds one guest; a shared world's holds `max`, each on a line of his own to the owner.
 * cb: say(state, who), word(message, who), lost(why) when all is over, left(who, why) when one guest of several goes.
 */
export const link = async (code, host, cb, max = 1) => {
  const relays = window.WSH_RELAY || RELAY, raw = await crypto.subtle.digest('SHA-256', te.encode('heirs-of-the-meteors/5/' + code)), base = await crypto.subtle.importKey('raw', te.encode('wsh5' + code), 'PBKDF2', false, ['deriveKey']), key = await crypto.subtle.deriveKey({ name: 'PBKDF2', salt: raw, iterations: 60000, hash: 'SHA-256' }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
  const room = 'wsh5/' + [...new Uint8Array(raw)].slice(0, 12).map(x => x.toString(16).padStart(2, '0')).join(''), me = rid(6), door = id => room + '/g/' + id, mine = host ? room + '/h' : door(me);
  const all = new Map(), rs = []; let dead = false, downs = 0, n = 0, tick = 0, tk = performance.now(), told = 0, full = 0, sending = Promise.resolve(); const any = () => [...all.values()].some(s => s.live);
  // sealed one after another, so words keep their order
  const post = (to, k, d) => { const t = te.encode(JSON.stringify({ f: me, i: n++, k, d })), iv = crypto.getRandomValues(new Uint8Array(12)); sending = sending.then(async () => { const c = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, t)), o = new Uint8Array(12 + c.length); o.set(iv); o.set(c, 12); for (const r of rs) r.send(host ? door(to) : room + '/h', o); }).catch(() => { }); };
  // one line between the owner and a guest
  const line = id => {
    let pc = null, fast = null, sure = null, late = 0, over = false; const seen = new Set(), tell = (k, d) => post(id, k, d);
    const go = d => { if (over || S.live && S.direct === d) return; const was = S.live; S.live = true; S.direct = d; S.last = performance.now(); clearTimeout(late); if (!was) cb.say(d ? 'direct' : 'relay', id); };
    const chan = c => { if (c.label === 'fast') fast = c; else { sure = c; c.onopen = () => go(true); c.onclose = () => { if (S.live && !over) S.direct = false; }; } c.onmessage = e => { if (over) return; S.last = performance.now(); try { cb.word(JSON.parse(e.data), id); } catch (q) { } }; };
    const ready = async () => { if (pc.iceGatheringState !== 'complete') await new Promise(r => { const t = setTimeout(r, 2500); pc.addEventListener('icegatheringstatechange', () => { if (pc.iceGatheringState === 'complete') { clearTimeout(t); r(); } }); }); return { type: pc.localDescription.type, sdp: pc.localDescription.sdp }; };
    const make = () => { cb.say('found', id); late = setTimeout(() => { if (!S.live) { tell('via'); go(false); } }, 9000); try { pc = new RTCPeerConnection({ iceServers: ICE }); } catch (e) { pc = null; } return pc; };
    const offer = async () => { if (pc) return; if (!make()) return tell('offer', null); chan(pc.createDataChannel('sure')); chan(pc.createDataChannel('fast', { ordered: false, maxRetransmits: 0 })); await pc.setLocalDescription(await pc.createOffer()); tell('offer', await ready()); };
    const answer = async d => { if (pc || !make() || !d) return; pc.ondatachannel = e => chan(e.channel); await pc.setRemoteDescription(d); await pc.setLocalDescription(await pc.createAnswer()); tell('ans', await ready()); };
    const S = { id, live: false, direct: false, last: performance.now(), tell,
      hear(o) { if (seen.has(o.i)) return; seen.add(o.i); if (seen.size > 900) seen.delete(seen.values().next().value); S.last = performance.now(); if (o.k === 'bye') return part(S, 'bye'); if (o.k === 'join') return offer(); if (o.k === 'offer') return answer(o.d); if (o.k === 'ans') return pc && pc.signalingState === 'have-local-offer' && pc.setRemoteDescription(o.d).catch(() => { }); if (o.k === 'via') return void (S.live || go(false)); if (o.k === 'w') { if (!S.live) go(false); cb.word(o.d, id); } },
      send(d, quick) { if (over || !S.live) return; if (S.direct && sure && sure.readyState === 'open') { const c = quick && fast && fast.readyState === 'open' ? fast : sure; if (!quick || c.bufferedAmount < 4000) try { c.send(JSON.stringify(d)); } catch (e) { } } else tell('w', d); },
      bye() { if (sure && sure.readyState === 'open') try { sure.send('{"k":"bye"}'); } catch (e) { } tell('bye'); },
      shut() { over = true; S.live = false; clearTimeout(late); setTimeout(() => { try { pc && pc.close(); } catch (e) { } }, 400); } };
    all.set(id, S); return S;
  };
  const lost = why => { if (dead) return; close(); cb.lost(why); };
  const part = (S, why) => { if (dead || all.get(S.id) !== S) return; if (!host || max === 1) return lost(why); const was = S.live; S.shut(); all.delete(S.id); if (was) cb.left(S.id, why); };
  const hear = o => { if (dead || !o || o.f === me) return; let S = all.get(o.f); if (!S) { if (host) { if (o.k !== 'join') return; if (all.size >= max) return post(o.f, 'full'); } else { if (all.size) return; if (o.k === 'full') { full = full || performance.now(); if (performance.now() - full > 8500) lost('full'); return; } if (o.k !== 'offer') return; } S = line(o.f); } S.hear(o); };
  const open1 = async b => { try { hear(JSON.parse(td.decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b.slice(0, 12) }, key, b.slice(12))))); } catch (e) { } };
  const close = () => { if (dead) return; dead = true; clearInterval(tick); for (const r of rs) setTimeout(() => r.close(), 400); for (const s of all.values()) s.shut(); };
  // a relay that drops is called again, so a room stays open as long as its owner plays
  const dial = i => { rs[i] = mq(relays[i], mine, open1, () => { if (!told++) cb.say('open'); if (!host && !all.size) post('', 'join'); }, () => { if (dead) return; if (++downs >= relays.length && !told) return lost('relay'); setTimeout(() => dead || dial(i), 3000 + 1000 * Math.min(12, downs)); }); };
  relays.forEach((u, i) => dial(i));
  tick = setInterval(() => { const t = performance.now(); if (!host && !all.size) post('', 'join'); if (t - tk > 4000) for (const s of all.values()) s.last = Math.max(s.last, t - 3000); tk = t; for (const s of [...all.values()]) if (t - s.last > (s.live ? 14000 : 30000)) part(s, 'gone'); }, 1500);
  return { get direct() { return any() && [...all.values()].every(s => !s.live || s.direct); }, get live() { return any(); }, send(d, quick, to) { if (dead) return; for (const s of all.values()) if (to === undefined || s.id === to) s.send(d, quick); }, leave() { if (dead) return; for (const s of all.values()) s.bye(); sending.then(close); } };
};
export const newCode = () => String(100000 + crypto.getRandomValues(new Uint32Array(1))[0] % 900000);
