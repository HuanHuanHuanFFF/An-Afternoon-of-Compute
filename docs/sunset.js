"use strict";
(() => {
  const menu = document.querySelector(".menu");
  document.addEventListener("click", e => {
    if (!menu.contains(e.target) || e.target.closest("a")) menu.open = false;
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && menu.open) {
      menu.open = false;
      menu.querySelector("summary").focus();
    }
  });
  const lookup = document.querySelector(".search");
  document.addEventListener("keydown", event => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k" && !event.altKey) {
      event.preventDefault();
      lookup.click();
    }
  });
  const input = document.querySelector("#catalog input");
  if (input) {
    lookup.addEventListener("click", event => {
      event.preventDefault();
      window.scrollTo(0,0);
      input.focus({preventScroll:true});
      input.select();
    });
  }
  const canvas = document.querySelector(".hero canvas");
  if (!canvas) return;
  function oldBookmark() {
    const hash = location.hash;
    if (hash === "#topics") location.replace("topics/");
    else if (hash === "#catalog" || hash === "#q" || new URLSearchParams(location.search).has("q")) {
      location.replace("catalog/" + location.search + (hash === "#q" ? "#q" : ""));
    }
  }
  oldBookmark();
  window.addEventListener("hashchange", oldBookmark);
  const ctx = canvas.getContext("2d");
  if (!ctx || !window.ResizeObserver) return;
  const hero = canvas.parentElement;
  const rail = document.querySelector(".rail");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  const compact = matchMedia("(max-width: 760px)");
  const {PI, sin, cos, min, max} = Math;
  const clamp = v => min(1, max(0, v));
  const ease = v => clamp(v) ** 2 * (3 - 2 * clamp(v));
  const tau = PI * 2;
  const paper = "#050e19";
  let w, h, dpr, radius, cx, art, disk, lastScroll, frame = 0, time = 0, lastTick = 0;
  function stops(g, colors) {
    for (const [p,c] of colors) g.addColorStop(p,c);
    return g;
  }
  // Etch the disk once per size. Adjacent contours drift in and out of phase.
  function etch(r) {
    const tile = document.createElement("canvas");
    const s = Math.ceil(r * dpr * 2);
    tile.width = tile.height = s;
    const c = tile.getContext("2d");
    c.translate(s/2,s/2);
    c.scale(s/2,s/2);
    c.beginPath();
    c.arc(0,0,1,0,tau);
    c.clip();
    c.fillStyle = stops(c.createLinearGradient(0,-1,0,1), [
      [0,"#ffae3a"],[.18,"#ad3f0c"],[.54,"#5a1d0d"],[1,"#fb7f10"]]);
    c.fillRect(-1,-1,2,2);
    const step = 2 / max(64, Math.round(r * .71));
    for (let i=-1.15; i<1.15; i+=step) {
      c.beginPath();
      for(let k=-140;k<=140;k++) {
        const x = k/140;
        const y = i + .054*sin(4*x+3*i) + .032*cos(8*x-5*i) + .021*sin(9*i+2*x);
        c.lineTo(x,y);
      }
      c.lineWidth = step*.78;
      c.strokeStyle = "#2e0e0baf";
      c.stroke();
      c.lineWidth = step*.34;
      c.strokeStyle = i<-.55 ? "#ffca56" : "#ff8a23";
      c.stroke();
    }
    const shade = c.createRadialGradient(0,0,0,0,0,1);
    c.fillStyle = stops(shade,[[0,"#ef461600"],[.89,"#ff822000"],[1,"#ffbd4080"]]);
    c.fillRect(-1,-1,2,2);
    return tile;
  }

  function size() {
    w = canvas.clientWidth;
    h = canvas.clientHeight;
    if (!w || !h) return;
    dpr = min(devicePixelRatio || 1, 2, 3200 / w);
    canvas.width = Math.round(w*dpr);
    canvas.height = Math.round(h*dpr);
    ctx.setTransform(dpr,0,0,dpr,0,0);
    art = compact.matches ? h - hero.querySelector(".intro").offsetHeight - hero.querySelector(".intro").offsetTop : h;
    cx = compact.matches ? w/2 : w/2 + min(w*.171,250);
    rail.style.setProperty("--axis", (cx-w/2)+"px");
    radius = min(art*.314, w*(compact.matches ? .322 : .155));
    disk = etch(radius);
    lastScroll = -1;
    request();
  }
  function glow(x,y,rx,ry,colors) {
    ctx.save();
    ctx.translate(x,y);
    ctx.scale(rx,ry);
    ctx.fillStyle = stops(ctx.createRadialGradient(0,0,0,0,0,1),colors);
    ctx.fillRect(-1,-1,2,2);
    ctx.restore();
  }
  function sky(horizon, sink, edge) {
    const r = radius, cy = horizon - r*(.62 - 1.7*sink);
    const alpha = 1 - ease((sink-.84)/.16);
    if (!alpha) return;
    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.beginPath();
    ctx.moveTo(0,0);
    for (let k=0;k<edge.length;k++) ctx.lineTo(k*w/(edge.length-1),edge[k]);
    ctx.lineTo(w,0);
    ctx.closePath();
    ctx.clip();
    glow(cx,cy,1.55*r,1.55*r,[[0,"#ff8a14aa"],[.63,"#fe691a32"],[.75,"#dc601115"],[1,"#ba4c0400"]]);
    ctx.drawImage(disk,cx-r,cy-r,r*2,r*2);
    ctx.restore();
  }
  // The surface is a family of depth contours. Each carries its own reflected
  // light, so the gold moves with the crest and leaves the troughs dark.
  function seascape(y, depth, strength, sink) {
    if (strength <= 0) return;
    const narrow = compact.matches;
    const reach = narrow ? min(w*1.49,860) : min(w,1700);
    const t = time*.00019;
    const lines = Math.round(art * .325);
    const samples = Math.ceil(w / (narrow ? 3 : 5));
    const amp = min(depth*.248,reach*.062)*strength;
    // Precompute the shared harmonics once per column. The water stays
    // below the type on wide screens and flattens close to the horizon.
    const columns = [];
    for (let k=0;k<=samples;k++) {
      const x = w*k/samples, u = (x-cx)/reach;
      const away = ease(Math.abs(u)*4.8);
      const left = narrow ? 0 : 1-ease((x-cx+reach*.51)/(reach*.36));
      const a = amp*(.18+.82*away)*(1-left*.62);
      columns.push([x, left*depth*.225, a*sin(17*u+t), a*cos(17*u+t),
        a*sin(33*u-1.3*t), a*cos(33*u-1.3*t), a*cos(10*u-.6*t)]);
    }
    // Clip the lower rim of the disk along the very first water contour.
    const contour = new Float32Array(samples+1);
    ctx.save();
    for (let i=0;i<lines;i++) {
      const f = i/lines, s = f*(.62+.38*f);
      const base = y + depth*(.94*s-.014);
      const fall = 1-ease((f-.52)/.48);
      const a = .89*cos(8*s+.8), b = .85*sin(8*s+.8);
      const c = .36*cos(14*s-.5), d = -.36*sin(14*s-.5);
      const e = .41*sin(9*s-1.1);
      for (let k=0;k<=samples;k++) {
        const p = columns[k];
        const wave = a*p[2]+b*p[3]+c*p[4]+d*p[5]+e*p[6];
        contour[k] = base + p[1]*(1-s) + (wave - amp*.19)*(1-.6*s);
      }
      if (!i) sky(y,sink,contour);
      ctx.beginPath();
      for (let k=0;k<=samples;k++) ctx.lineTo(columns[k][0],contour[k]);
      const glint = (.5+.5*cos(87*s+2.5*sin(23*s+t)+t))**3;
      const center = cx + radius*(.10*sin(18*s+t)+.046*cos(42*s-1.7*t));
      const width = radius*(.88-.42*s+.16*sin(24*s-t));
      const ink = ctx.createLinearGradient(center-width,0,center+width,0);
      const water = "#57c6c1";
      ink.addColorStop(0,water);
      ink.addColorStop(.24,"#9baca1");
      ink.addColorStop(.42,"#ff9e27");
      ink.addColorStop(.50,glint>.52 ? "#fff5ac" : "#ffbc4b");
      ink.addColorStop(.58,"#ff9e27");
      ink.addColorStop(.76,"#9baca1");
      ink.addColorStop(1,water);
      ctx.strokeStyle = ink;
      ctx.globalAlpha = strength*fall*(.28+.095*cos(22*s-t)+.1*glint);
      ctx.lineWidth = .68;
      ctx.stroke();
      // Reuse just the illuminated segment of this contour for specular light.
      const shine = center + radius*.052*sin(62*s-t);
      const spread = width*(.26+.37*glint);
      const start = max(0,Math.floor((shine-spread)*samples/w));
      const end = min(samples,Math.ceil((shine+spread)*samples/w));
      ctx.beginPath();
      for (let k=start;k<=end;k++) ctx.lineTo(columns[k][0],contour[k]);
      ctx.strokeStyle = stops(ctx.createLinearGradient(shine-spread,0,shine+spread,0),
        [[0,"#ffa83200"],[.5,"#ffe287"],[1,"#ffa83200"]]);
      ctx.globalAlpha = strength*fall*(.19+.76*glint);
      ctx.lineWidth = .75+.34*glint;
      ctx.stroke();
    }
    if (!narrow) {
      ctx.globalAlpha = 1;
      ctx.fillStyle = stops(ctx.createLinearGradient(0,0,cx,0),
        [[0,paper+"94"],[.45,paper+"78"],[.8,paper+"00"]]);
      ctx.fillRect(0,0,cx,h);
    }
    ctx.restore();
  }

  function draw(scroll) {
    const remaining = h - scroll;
    // The hero scrolls in normal flow. Only the artwork inside it changes.
    const p = reduce.matches ? 0 : clamp(1-remaining/art);
    const sink = 1 - (1-p)**1.62;
    const horizon = h-art*.414*(1-p);
    ctx.clearRect(0,0,w+1,h+1);
    seascape(horizon,h-horizon,1-ease((p-.53)/.45),sink);
    if (p>.66) {
      ctx.globalAlpha=ease((p-.66)/.29);
      const lineY = horizon;
      glow(cx,lineY,radius*.76,8,[[0,"#ffb535"],[1,"#ff8d0000"]]);
      ctx.fillStyle="#58dac7";
      ctx.fillRect((w-hero.clientWidth)/2,lineY,hero.clientWidth,1);
      ctx.globalAlpha=1;
    }
  }
  function request() {
    if(!frame && !document.hidden) frame=requestAnimationFrame(render);
  }
  function render(now) {
    frame=0;
    if (!disk || document.hidden) return;
    const scroll=min(h,max(0,window.scrollY));
    const changed=lastScroll!==scroll;
    if(changed) {
      lastScroll=scroll;
      rail.style.setProperty("--glow",ease((scroll-h+art*.13)/(art*.13)));
      hero.style.setProperty("--copy",compact.matches ? 1 : 1-ease((scroll/h-.16)*2));
    }
    if(scroll>=h) return;
    const moving=!reduce.matches;
    if(changed || now-lastTick>=32) {
      if(moving) time+=min(60,now-lastTick);
      lastTick=now;
      draw(scroll);
      canvas.style.background="none";
    }
    if(moving) request();
  }
  reduce.addEventListener("change",()=>{lastScroll=-1;request()});
  window.addEventListener("scroll",request,{passive:true});
  document.addEventListener("visibilitychange",request);
  new ResizeObserver(size).observe(canvas);
})();
