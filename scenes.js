// @soloaimentor Reel scene library. Each scene type turns a script entry into HTML + animation.
// Text markers in strings: word*l = lime, word*o = orange, word*c = cyan, word*v = violet, word*g = green.
(function () {
const COL = {l: 'var(--lime)', o: 'var(--orange)', c: 'var(--cyan)', v: 'var(--vio)', g: 'var(--green)', r: 'var(--coral)', y: 'var(--yel)'};
const CHECK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
function word(w) { const m = w.match(/^(.*)\*([a-z])$/); return m ? `<span class="w" style="color:${COL[m[2]]}">${esc(m[1])}</span>` : `<span class="w">${esc(w)}</span>`; }
const swatch = ['var(--cyan)', 'var(--vio)', 'var(--coral)', 'var(--lime)', 'var(--yel)', 'var(--green)'];

const SCENES = {
  // Big kinetic headline. p.lines: [["STOP","ASKING"],["CLAUDE*o","FOR"]], p.strike: {line: 2, on: "post"}
  hook(i, p, c) {
    const lines = p.lines.map((ln, k) => `<div style="position:relative;display:inline-block">${ln.map(word).join(' ')}${p.strike && p.strike.line === k ? `<div class="strike" id="hk${i}s" style="left:-10px;right:-10px;top:58px"></div>` : ''}</div>`).join('<br>');
    return {html: `<div class="big" style="position:relative;margin-top:-80px;font-size:${p.size || 128}px">${lines}</div>`,
      anim(tl) {
        c.$$(`#s${i} .w`).forEach((w, k) => { const t = c.S[i] + .05 + k * .09; tl.fromTo(w, {y: 80, opacity: 0, scale: .6}, {y: 0, opacity: 1, scale: 1, duration: .45, ease: c.back}, t); if (k % 2 === 0) c.cue('pop', t, .6); });
        if (p.strike) { const t = c.wt(i, p.strike.on) + .15; tl.fromTo(`#hk${i}s`, {scaleX: 0}, {scaleX: 1, duration: .28, ease: 'power2.out'}, t); c.cue('swipe', t);
          tl.to(`#s${i} .big`, {x: 14, duration: .05, yoyo: true, repeat: 5, ease: 'none'}, t + .28); c.cue('thud', t + .28); }
      }};
  },
  // Chat window. p.old (crossed out), p.ask, p.reply, p.tiles (count), cues: p.on_ask, p.on_reply
  chat(i, p, c) {
    const tiles = p.tiles ? `<div class="tiles">${'<div class="tile"></div>'.repeat(p.tiles)}</div>` : '';
    return {html: `<div class="card chat"><div class="bar"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i></div>
      ${p.old ? `<div class="bub me" id="c${i}o">${esc(p.old)}<div class="strike" id="c${i}os" style="left:20px;right:20px;top:50%;height:10px"></div></div>` : ''}
      <div class="bub me2" id="c${i}a">${esc(p.ask)}</div>
      <div class="bub ai" id="c${i}r">${esc(p.reply)}${tiles}</div></div>`,
      anim(tl) {
        const S = c.S[i];
        if (p.old) { tl.fromTo(`#c${i}o`, {opacity: 0, y: 30}, {opacity: 1, y: 0, duration: .3, ease: c.back}, S + .05);
          tl.fromTo(`#c${i}os`, {scaleX: 0}, {scaleX: 1, duration: .25}, S + .4); c.cue('swipe', S + .4, .7); tl.to(`#c${i}o`, {opacity: .35, duration: .2}, S + .65); }
        const ta = p.on_ask ? c.wt(i, p.on_ask) - .1 : S + (p.old ? .8 : .1);
        tl.fromTo(`#c${i}a`, {opacity: 0, scale: .5, transformOrigin: 'right center'}, {opacity: 1, scale: 1, duration: .45, ease: c.back}, ta); c.cue('pop', ta);
        const tr = p.on_reply ? c.wt(i, p.on_reply) : ta + .5;
        tl.fromTo(`#c${i}r`, {opacity: 0, y: 40}, {opacity: 1, y: 0, duration: .4, ease: c.back}, tr); c.cue('pop', tr, .8);
        c.$$(`#c${i}r .tile`).forEach((el, k) => { const t = tr + .25 + k * .06; tl.fromTo(el, {scale: 0}, {scale: 1, duration: .35, ease: c.back}, t); c.cue('tick', t, .5); });
      }};
  },
  // App card with a toggle and files sliding in. p.label, p.title, p.files: ["audience.md",...], p.on_toggle
  filecard(i, p, c) {
    return {html: `<div class="card proj"><div class="label">${esc(p.label)}</div>
      <div class="row" style="margin-top:14px"><div class="title">${esc(p.title)}</div><div class="tog" id="tg${i}"><div class="knob" id="kn${i}"></div></div></div>
      ${p.files.map((f, k) => `<div class="file" id="f${i}_${k}"><div class="ficon" style="background:${swatch[k % 6]}"></div>${esc(f)}</div>`).join('')}</div>`,
      anim(tl) {
        const tt = p.on_toggle ? c.wt(i, p.on_toggle) : c.S[i] + .5;
        tl.to(`#kn${i}`, {x: 66, duration: .35, ease: c.spring}, tt); tl.to(`#tg${i}`, {backgroundColor: '#22C55E', boxShadow: '0 0 40px rgba(34,197,94,.6)', duration: .2}, tt); c.cue('click', tt);
        p.files.forEach((f, k) => { const t = tt + .35 + k * .22; tl.fromTo(`#f${i}_${k}`, {x: 300, opacity: 0}, {x: 0, opacity: 1, duration: .45, ease: c.back}, t); c.cue('pop', t, .7); });
      }};
  },
  // Rows that each get a check mark on a spoken word. p.label, p.items: [{text, on}]
  checklist(i, p, c) {
    return {html: `<div style="width:900px"><div class="label" style="text-align:center;margin-bottom:20px">${esc(p.label || '')}</div>
      ${p.items.map((it, k) => `<div class="file card" id="k${i}_${k}" style="font-size:${p.size || 56}px;padding:40px"><div class="ficon" style="background:${swatch[k % 6]}"></div>${esc(it.text)}<div class="check fx" id="ck${i}_${k}">${CHECK}</div></div>`).join('')}</div>`,
      anim(tl) {
        p.items.forEach((it, k) => { const t = c.S[i] + .05 + k * .12; tl.fromTo(`#k${i}_${k}`, {y: 60, opacity: 0}, {y: 0, opacity: 1, duration: .4, ease: c.back}, t);
          const tc = it.on ? c.wt(i, it.on) : t + .5 + k * .3; tl.fromTo(`#ck${i}_${k}`, {scale: 0, rotation: -90}, {scale: 1, rotation: 0, duration: .45, ease: c.spring}, tc); c.cue('ding', tc, .8);
          tl.to(`#k${i}_${k}`, {borderColor: 'rgba(34,197,94,.7)', duration: .2}, tc); });
      }};
  },
  // Typewriter prompt card with a Run button. p.label, p.note, p.text, p.button
  prompt(i, p, c) {
    const st = {n: 0};
    c.frame(() => { const el = document.getElementById(`ty${i}`); if (el) el.textContent = p.text.slice(0, Math.round(st.n)); });
    return {html: `<div class="card prm"><div class="row"><div class="label">${esc(p.label)}</div><div class="pill" style="font-size:28px;color:var(--mut)">${esc(p.note || '')}</div></div>
      <div class="mono"><span id="ty${i}"></span><span class="caret"></span></div><div class="pill run" id="rn${i}">${esc(p.button || 'Run')} &#9654;</div></div>`,
      anim(tl) {
        const t0 = c.S[i] + .2, dur = Math.min(1.6, p.text.length * .018);
        tl.to(st, {n: p.text.length, duration: dur, ease: 'none'}, t0);
        for (let k = 0; k < Math.round(dur / .082); k++) c.cue('type', t0 + k * .082, .45);
        const tr = t0 + dur + .1; tl.to(`#rn${i}`, {scale: .9, duration: .08, yoyo: true, repeat: 1}, tr); c.cue('click', tr);
      }};
  },
  // Week calendar with tags popping on words. p.title, p.days: [{d:"MON", tag:"TEACH", color:"c", on:"teach"}], p.counter_label
  calendar(i, p, c) {
    const cnt = {n: 0};
    c.frame(() => { const el = document.getElementById(`cn${i}`); if (el) el.textContent = Math.round(cnt.n); });
    return {html: `<div class="card cal"><div class="row"><div class="title" style="font-size:52px">${esc(p.title)}</div><div class="pill count" id="cc${i}"><b id="cn${i}">0</b>&nbsp;${esc(p.counter_label || 'posts planned')}</div></div>
      <div class="days">${p.days.map((d, k) => `<div class="day"><div class="dn">${esc(d.d)}</div><div class="lines"><div></div><div style="width:${55 + (k * 7) % 30}%"></div><div></div></div><div class="tag" id="tg${i}_${k}" style="background:${COL[d.color] || 'var(--lime)'}">${esc(d.tag)}</div></div>`).join('')}</div></div>`,
      anim(tl) {
        const seen = {}; const order = p.days.map((d, k) => [k, d.on]);
        p.days.forEach((d, k) => tl.set(`#tg${i}_${k}`, {scale: 0}, c.S[i]));
        order.sort((a, b) => c.wt(i, a[1]) - c.wt(i, b[1]));
        order.forEach(([k, w], n) => { const t = c.wt(i, w) + (seen[w] ? .18 * seen[w] : 0); seen[w] = (seen[w] || 0) + 1;
          tl.to(`#tg${i}_${k}`, {scale: 1, duration: .4, ease: c.back}, t); c.cue('blip', t, .8); tl.to(cnt, {n: n + 1, duration: .15, ease: 'none'}, t); });
        const last = Math.max(...p.days.map(d => c.wt(i, d.on))) + .3; tl.to(`#cc${i}`, {scale: 1.12, duration: .12, yoyo: true, repeat: 1}, last); c.cue('ding', last);
      }};
  },
  // Two bars: slow way struck out, fast way glowing. p.label, p.slow:{text,value,unit,on}, p.fast:{...}, p.badge, p.strike_on
  compare(i, p, c) {
    const a = {n: 0}, b = {n: 0}; const fw = Math.max(12, Math.round(100 * p.fast.value / p.slow.value));
    c.frame(() => { const ea = document.getElementById(`na${i}`), eb = document.getElementById(`nb${i}`); if (ea) { ea.textContent = Math.round(a.n) + ' ' + p.slow.unit; eb.textContent = Math.round(b.n) + ' ' + p.fast.unit; } });
    return {html: `<div class="card cmp"><div class="label">${esc(p.label)}</div>
      <div style="margin-top:40px"><div class="lab2">${esc(p.slow.text)}</div><div class="track"><div class="fill" id="fa${i}" style="width:100%;background:#4A4A56"></div><div class="tnum" id="na${i}"></div></div>
      <div class="strike" id="sa${i}" style="position:relative;margin-top:-58px;height:14px;width:100%"></div></div>
      <div style="margin-top:70px"><div class="lab2">${esc(p.fast.text)}</div><div class="track"><div class="fill" id="fb${i}" style="width:${fw}%;background:var(--lime);box-shadow:0 0 40px rgba(200,255,61,.6)"></div><div class="tnum" id="nb${i}" style="color:#0A0A0C"></div></div></div>
      <div style="display:flex;justify-content:center;margin-top:56px"><div class="pill badge" id="bd${i}">${esc(p.badge)}</div></div></div>`,
      anim(tl) {
        const tf = c.wt(i, p.fast.on), ts = c.wt(i, p.slow.on);
        tl.fromTo(`#fb${i}`, {scaleX: 0}, {scaleX: 1, duration: .6, ease: 'power3.out'}, tf); tl.to(b, {n: p.fast.value, duration: .6, ease: 'power2.out'}, tf); c.cue('riserS', tf, .6);
        tl.fromTo(`#fa${i}`, {scaleX: 0}, {scaleX: 1, duration: .9, ease: 'power2.out'}, ts); tl.to(a, {n: p.slow.value, duration: .9, ease: 'power2.out'}, ts);
        const tk = c.wt(i, p.strike_on || p.slow.on) + .1; tl.fromTo(`#sa${i}`, {scaleX: 0}, {scaleX: 1, duration: .25}, tk); c.cue('swipe', tk); tl.to(`#fa${i}`, {opacity: .45, duration: .2}, tk + .2);
        tl.fromTo(`#bd${i}`, {scale: 0}, {scale: 1, duration: .5, ease: c.spring}, tk + .35); c.cue('ding', tk + .35);
      }};
  },
  // Phone with a filling grid + progress bars. p.bars: [{text, max, color}], p.done
  progress(i, p, c) {
    const P = p.bars.map(b => ({n: 0, m: b.max}));
    c.frame(() => P.forEach((x, k) => { const e = document.getElementById(`pn${i}_${k}`); if (e) { e.textContent = Math.round(x.n) + '/' + x.m; e.style.color = x.n >= x.m ? '#22C55E' : '#9A9CAB'; } }));
    const cells = p.cells || ['c', 'l', 'v', 'c', 'l', 'v', 'r'];
    return {html: `<div style="display:flex;align-items:center"><div class="phone" id="ph${i}"><div class="notch"></div><div class="grid">${cells.map(k => `<div class="gcell" style="background:${COL[k]}"></div>`).join('')}</div></div>
      <div class="prog">${p.bars.map((b, k) => `<div class="pr"><div class="prl"><span>${esc(b.text)}</span><span id="pn${i}_${k}">0/${b.max}</span></div><div class="ptr"><div class="pf" id="pf${i}_${k}" style="background:${COL[b.color] || 'var(--lime)'}"></div></div></div>`).join('')}
      <div class="pill" id="dn${i}" style="font-size:40px;margin-top:10px"><div class="check">${CHECK}</div>${esc(p.done || 'Done')}</div></div></div>`,
      anim(tl) {
        const S = c.S[i];
        tl.fromTo(`#ph${i}`, {rotationY: -25, x: -60}, {rotationY: 0, x: 0, duration: .6, ease: 'power3.out'}, S);
        c.$$(`#ph${i} .gcell`).forEach((el, k) => { const t = S + .25 + k * .1; tl.fromTo(el, {scale: 0, opacity: 0}, {scale: 1, opacity: 1, duration: .35, ease: c.back}, t); c.cue('tick', t, .45); });
        P.forEach((x, k) => { const t = S + .35 + k * .32; tl.fromTo(`#pf${i}_${k}`, {scaleX: 0}, {scaleX: 1, duration: .55, ease: 'power2.inOut'}, t); tl.to(x, {n: x.m, duration: .55, ease: 'none'}, t); c.cue('blip', t + .55, .7); });
        const td = S + .35 + P.length * .32 + .4; tl.fromTo(`#dn${i}`, {scale: 0, opacity: 0}, {scale: 1, opacity: 1, duration: .5, ease: c.spring}, td); c.cue('chime', td);
      }};
  },
  // Big stat + rising bars. p.top:{value, unit}, p.bottom:{value, unit}, p.on
  stat(i, p, c) {
    const n = {n: 0};
    c.frame(() => { const e = document.getElementById(`sn${i}`); if (e) e.textContent = Math.round(n.n); });
    return {html: `<div style="text-align:center"><div class="statnum" id="st${i}"><span style="color:#fff">${esc(p.top.value)}</span> <span style="font-size:110px;color:var(--mut);letter-spacing:0">${esc(p.top.unit)}</span></div>
      <div class="bars">${[38, 48, 58, 66, 76, 87, 100].map(h => `<div class="b" style="height:${h}%"></div>`).join('')}</div>
      <div style="font-weight:700;font-size:92px;margin-top:40px"><span id="sn${i}" style="color:var(--green)">0</span> ${esc(p.bottom.unit)}</div></div>`,
      anim(tl) {
        const t = c.wt(i, p.on); c.cue('riser', c.S[i] - .9, .8);
        c.$$(`#s${i} .b`).forEach((el, k) => { const tb = t - .25 + k * .07; tl.fromTo(el, {scaleY: 0}, {scaleY: 1, duration: .5, ease: c.back}, tb); c.cue('tick', tb, .5); });
        tl.to(n, {n: p.bottom.value, duration: .6, ease: 'power2.out'}, t - .2); c.cue('bass', t + .35);
        tl.fromTo(`#st${i}`, {scale: .7}, {scale: 1, duration: .5, ease: c.back}, c.S[i] + .05);
      }};
  },
  // Numbered step cards popping on words. p.label, p.steps: [{text, on}]
  steps(i, p, c) {
    return {html: `<div style="width:920px"><div class="label" style="text-align:center;margin-bottom:24px">${esc(p.label || '')}</div>
      ${p.steps.map((s, k) => `<div class="file card" id="sp${i}_${k}" style="font-size:52px;padding:36px 40px"><div class="stepn" style="background:${swatch[k % 6]}">${k + 1}</div>${esc(s.text)}</div>`).join('')}</div>`,
      anim(tl) { p.steps.forEach((s, k) => {
        const t0 = c.S[i] + .08 + k * .14; tl.fromTo(`#sp${i}_${k}`, {x: -260, opacity: 0}, {x: 0, opacity: .38, duration: .5, ease: c.back}, t0); c.cue('tick', t0, .5);
        const t = s.on ? c.wt(i, s.on) - .05 : t0 + .6 + k * .3;
        tl.to(`#sp${i}_${k}`, {opacity: 1, scale: 1.04, borderColor: 'rgba(200,255,61,.6)', boxShadow: '0 0 50px rgba(200,255,61,.25), 0 40px 90px rgba(0,0,0,.65)', duration: .3, ease: c.back}, t);
        tl.to(`#sp${i}_${k}`, {scale: 1, duration: .3}, t + .3); c.cue('pop', t, .8); }); }};
  },
  // Call to action. p.keyword, p.sub
  cta(i, p, c) {
    c.isCta(i);
    const follow = !p.keyword;
    const top = follow
      ? `<div style="font-weight:700;font-size:86px" id="cm${i}">Follow</div><div class="wk" id="wk${i}" style="margin-top:20px;font-size:96px;padding:28px 70px">@soloaimentor</div>`
      : `<div style="font-weight:700;font-size:86px" id="cm${i}">Comment</div><div class="wk" id="wk${i}" style="margin-top:20px">${esc(p.keyword)}</div>`;
    return {html: top + `<div style="font-weight:500;font-size:46px;color:var(--mut);margin-top:40px" id="cs${i}">${esc(p.sub || '')}</div>`,
      cls: 'cta',
      anim(tl) {
        const S = c.S[i];
        tl.to('#spw', {top: 470, scale: 1.8, duration: .7, ease: 'back.out(1.4)'}, S); c.cue('swoosh', S);
        tl.fromTo(`#cm${i}`, {y: 50, opacity: 0}, {y: 0, opacity: 1, duration: .4, ease: c.back}, S + .25);
        const tk = c.wt(i, follow ? 'follow' : 'comment') + .15; tl.fromTo(`#wk${i}`, {scale: 0}, {scale: 1, duration: .6, ease: c.spring}, tk); c.cue('pop', tk); c.cue('bass', follow ? tk + .3 : c.wt(i, p.keyword.toLowerCase()), .6);
        tl.fromTo(`#cs${i}`, {opacity: 0}, {opacity: 1, duration: .4}, tk + .5);
        tl.to('#handle', {opacity: 0, duration: .3}, S);
      }};
  },
};
window.SCENES = SCENES;
})();
