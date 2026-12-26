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
  const canvas = document.querySelector(".hero canvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx || !window.ResizeObserver) return;
  const hero = canvas.parentElement;
  const rail = document.querySelector(".rail");
  const motion = hero.querySelector("button");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  const compact = matchMedia("(max-width: 760px)");
  const {PI, sin, cos, min, max, exp} = Math;
  const clamp = v => min(1, max(0, v));
  const ease = v => clamp(v) ** 2 * (3 - 2 * clamp(v));
  const tau = PI * 2;
  const paper = "#050e19";
  let w, h, dpr, radius, cx, art, disk, lastScroll, frame = 0, time = 0, lastTick = 0;
  let paused = false;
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
  function sky(horizon, sink) {
    const r = radius, cy = horizon - r*(.62 - 1.7*sink);
    const alpha = 1 - ease((sink-.84)/.16);
    if (!alpha) return;
    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.beginPath();
    ctx.rect(0,0,w,horizon);
    ctx.clip();
    glow(cx,cy,1.55*r,1.55*r,[[0,"#ff8a14aa"],[.63,"#fe691a32"],[.75,"#dc601115"],[1,"#ba4c0400"]]);
    if (!compact.matches) {
      // A fine orbital trace and fixed points of light.
      ctx.strokeStyle = "#ffb35465";
      ctx.lineWidth = .7;
      ctx.beginPath();
      ctx.ellipse(cx,cy,r*1.54,r*1.11,-.32,3.53,5.87);
      ctx.stroke();
      for(let i=1; i<=33; i++) {
        ctx.fillStyle = i%3 ? "#ffcc7899" : "#fff3df";
        ctx.beginPath();
        ctx.arc(cx+r*2.24*sin(i*31),cy+r*1.28*cos(i*17),.42+(i%5)*.18,0,tau);
        ctx.fill();
      }
    }
    ctx.drawImage(disk,cx-r,cy-r,r*2,r*2);
    ctx.restore();
  }
  function ocean(y, depth, strength) {
    const narrow = compact.matches;
    const reach = narrow ? min(w*1.36,750) : min(w,1650);
    const amp = min(depth*.36,reach*.089)*strength;
    const t = time*.00031;
    const lines = narrow ? 16 : 25;
    const samples = Math.ceil(w/(narrow?3:5));
    // Each ribbon interpolates between two sums of harmonics. Attenuate near
    // the reflection and under the title to preserve the silhouette and type.
    const ink = stops(ctx.createLinearGradient(cx-radius,0,cx+radius,0),[
      [0,"#46cfc6"],[.24,"#6ca9a0"],[.46,"#ffac42"],[.52,"#ffde78"],[.79,"#5faeaf"],[1,"#50e7de"]]);
    const surface = [];
    for(let k=0;k<=samples;k++) {
      const x = k*w/samples, u = (x-cx)/reach;
      const l = narrow ? 1 : .15+.85*ease((u+.4)/.29);
      const a = amp*(.13+.87*ease(Math.abs(u)*5));
      surface.push([x,
        a*(.96*sin(17*u+t)+.48*cos(32*u-t*.7)-.51) * l,
        a*(.83*sin(21*u-1.8-t*.72)+.37*sin(42*u+2+t)-.36) * l,
        a*(.81*cos(24*u+.8+t*.8)+.53*sin(12*u-t)) * l,
        l*a*(.62*sin(29*u-1-t*.93)+.35*sin(16*u+t)),
        a*(.45*sin(22*u+t)+.35*cos(39*u+t*.6))]);
    }
    const offsets = [0,.19,.35,.55,.79];
    ctx.save();
    for(let band=0;band<4;band++){
      for(let i=0;i<lines;i++) {
        const f = i/(lines-1), b = band+1;
        const base = y+depth*(offsets[band]*(1-f)+offsets[band+1]*f);
        ctx.beginPath();
        for(const p of surface) {
          const bow = f*(1-f)*amp*(band%2 ? -.73 : .64);
          ctx.lineTo(p[0],base+p[b]*(1-f)+p[b+1]*f+bow);
        }
        const alpha = (.24+.46*(1-f)**2) * (band===3 ? 1-f : 1);
        ctx.globalAlpha=alpha*strength*(narrow ? .93 : .83);
        ctx.strokeStyle=ink;
        ctx.lineWidth=i ? .75 : 1;
        ctx.stroke();
      }
    }
    ctx.restore();
    if (!narrow) {
      ctx.fillStyle = stops(ctx.createLinearGradient(0,0,cx,0),[[0,paper+"bf"],[.48,paper+"92"],[.8,paper+"00"]]);
      ctx.fillRect(0,0,cx,h);
    }
    // Broken specular highlights across the water, using fixed phases.
    ctx.save();
    ctx.globalAlpha = strength;
    glow(cx,y,radius*.72,radius*.19,[[0,"#ffdf81ec"],[.23,"#ff981096"],[1,"#fa601000"]]);
    glow(cx,y+depth*.25,radius*.55,depth*.56,[[0,"#ff97194a"],[1,"#ff760000"]]);
    for(let i=0;i<55;i++){
      const f=i/55;
      const x=cx+radius*.087*sin(i*13+t)*sin(i*54-t*.65);
      const ry=y+depth*.65*f;
      const dx=radius*(.22+.32*cos(i*123+t)**2)*(1-.35*f);
      ctx.fillStyle=stops(ctx.createLinearGradient(x-dx,ry,x+dx,ry),[
        [0,"#ff940000"],[.5,"#ffdd70"],[1,"#ff8a0200"]]);
      ctx.globalAlpha=strength*(1-f)*(.30+.70*cos(i*53-t*.7)**4);
      ctx.fillRect(x-dx,ry,dx*2,.6+1.8*sin(i*5+t)**4);
    }
    ctx.restore();
  }

  function draw(scroll) {
    const rest = reduce.matches || paused;
    const remaining = h - scroll;
    // The hero scrolls in normal flow. Only the artwork inside it changes.
    const p = rest ? 0 : clamp(1-remaining/art);
    const sink = 1 - (1-p)**1.62;
    const horizon = h-art*.414*(1-p);
    ctx.clearRect(0,0,w+1,h+1);
    sky(horizon,sink);
    ocean(horizon,h-horizon,1-ease((p-.53)/.45));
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
      // Let the typography leave with the document. The last link stays usable.
      hero.style.setProperty("--copy",compact.matches ? 1 : 1-ease((scroll/h-.16)*2));
      motion.style.visibility = scroll/h >= .25 ? "hidden" : "";
      hero.style.setProperty("--controls",1-ease(scroll/h*4));
    }
    if(scroll>=h) return;
    const moving=!reduce.matches && !paused;
    if(changed || now-lastTick>=32) {
      if(moving) time+=min(60,now-lastTick);
      lastTick=now;
      draw(scroll);
      canvas.style.background="none";
    }
    if(moving) request();
  }
  function controls() {
    motion.hidden=reduce.matches;
    motion.title=paused ? "Play waves" : "Pause waves";
    motion.setAttribute("aria-label",motion.title);
    motion.querySelector("path").setAttribute("d",paused?"M7 5l7 5-7 5Z":"M7 5v10M13 5v10");
    lastScroll=-1;
    request();
  }
  motion.addEventListener("click",()=>{paused=!paused;controls()});
  reduce.addEventListener("change",controls);
  window.addEventListener("scroll",request,{passive:true});
  document.addEventListener("visibilitychange",request);
  new ResizeObserver(size).observe(canvas);
  controls();
})();
