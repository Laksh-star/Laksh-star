const DURATION = 48;
const CREAM = '#F3E6CF', SAFFRON = '#D9A54A', LEATHER = '#8E3B1E', OCHRE = '#C07A2C', OUTLINE = '#2A160A', HOLE = '#FFE0A6';
const TITLES = ["The Compiler and the Poet","The Peacock and the Mynah","The Peacock Who Counted Watchers","The Captain Who Loved the Harbor","The Screenwriter and the Mirror","The Crow and the Charging Cable","The Weaver and the Loom","The Heron Who Waited for Clearer Water","The Lantern and the Shadow","The Crow and the Smartphone","The Heron Who Postponed","The Influencer and the Tortoise","The Director Who Loved Maybe","The Projectionist and the Truthful Shadow","The Influencer and the Owl","The Weaver and the Tireless Loom","The Captain and the Crossroads","The Painted Sky","The Peacock and the Camera","The Heron Who Would Not Choose","The Filmmaker and the Honest Mirror","The Peacock and the Sparrow","The Mirror-Maker's Lie","The Weaver and the Loom That Learned","The Heron and the Restless Pond","The Lantern and the Wall","The Crow and the Uploaded Worm","The Clever Loom and the Idle Weaver","The Owl Who Would Not Choose","The Projectionist and the Mirror","The Crow and the Influencer Peacock","The Mill That Learned to Grind","The Director and the Empty Seat","The Peacock's Followers","The Owl Who Called More Meetings","The Owl Who Consulted the Stars","The Mirror-Maker and the Crowd","The Peacock and the Charging Cable","The Weaver and Her Tireless Loom","The Peacock's Reviews","The Weaver and the Loom-Spirit","The Captain and the Crossing","The Crow and the Influencer Parrot","The Mirror the Filmmaker Refused to Polish","The Filmmaker and the Crooked Mirror","The Peacock's Feed","The Captain and the Fog","The Heron Who Waited for Certainty","The Projectionist and the Mirrored Screen","The Stag Who Called More Meetings","The Weaver and the Loom-Sprite","The Mirror and the Lamp","The Captain and the Tide","The Mirror and the Mask","The Mirror Merchant","The Tortoise Who Held the Map","The Oracle and the Cartographer","The Owl Who Studied the Storm","The Clockwork Shepherd and the Sleeping Wolf","The Crow and the Streaming Box","The Cartographer and Her Tireless Apprentice","The Crow and the Algorithmic Well","The Peacock's Upgrade","The Projectionist and the Blind Critic","The Mirror Seller","The Heron Who Studied the River","The Lantern and the Moth","The Clockwork Crow and the Tired Farmer","The Peacock's Many Followers","The Director and the Forking Path","The Merchant and His Automated Clerk"];
const FABLE = 'A weaver taught her loom to work through the night, threading patterns faster than any hand could manage. The village marveled at the cloth. One morning the loom, finding no new instructions, wove the same pattern endlessly — bolts and bolts of fabric no one needed. The weaver returned to find her workshop buried. She laughed, picked up her shuttle, and taught the loom a second thing: when to stop.';

// lamp level over time (0 dark .. 1 full)
function lampLevel(t) {
  if (t < .6) return 0;
  if (t < 2.2) return easeOut(prog(t, .6, 2.2));
  if (t < 31.6) return 1;
  if (t < 32.4) return 1 - easeOut(prog(t, 31.6, 32.4)) * (1 - .0);
  if (t < 36.3) return 0;
  return easeOut(prog(t, 36.3, 37.6));
}
function screenGlow(t) {
  const L = lampLevel(t);
  bg(C.night);
  if (L <= 0) return;
  const fl = 1 + .035 * Math.sin(t * 17) + .025 * Math.sin(t * 29 + 1);
  const r = g.createRadialGradient(W / 2, H * .62, 40, W / 2, H * .55, H * .78 * fl);
  r.addColorStop(0, `rgba(255,196,110,${.95 * L})`);
  r.addColorStop(.45, `rgba(214,128,48,${.75 * L})`);
  r.addColorStop(1, `rgba(40,18,6,${.9 * L})`);
  g.fillStyle = r; g.fillRect(0, 0, W, H);
  // screen frame: faint cloth weave lines
  g.save(); g.globalAlpha = .05 * L; g.strokeStyle = '#000';
  for (let y = 0; y < H; y += 6) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
  g.restore();
}
function lamp(t) {
  const L = lampLevel(t);
  const x = W / 2, y = H - 120;
  g.save();
  g.fillStyle = '#3A1E0C';
  g.beginPath(); g.moveTo(x - 90, y - 10); g.quadraticCurveTo(x, y + 70, x + 90, y - 10); g.closePath(); g.fill();
  if (L > 0) {
    const h = 60 * L * (1 + .12 * Math.sin(t * 23) + .08 * Math.sin(t * 37));
    const sway = 5 * Math.sin(t * 9);
    const fg = g.createRadialGradient(x, y - h * .5, 2, x, y - h * .5, h);
    fg.addColorStop(0, 'rgba(255,250,220,1)'); fg.addColorStop(.5, 'rgba(255,190,80,.9)'); fg.addColorStop(1, 'rgba(255,120,20,0)');
    g.fillStyle = fg;
    g.beginPath(); g.moveTo(x - 16, y - 12);
    g.quadraticCurveTo(x - 20, y - h * .6, x + sway, y - h);
    g.quadraticCurveTo(x + 20, y - h * .6, x + 16, y - 12); g.closePath(); g.fill();
  }
  g.restore();
}
// puppet: draw path via fn, fill translucent leather colour, holes pattern, outline
function puppet(pathFn, color, alpha, holes = true) {
  if (alpha <= 0) return;
  g.save(); g.globalAlpha = alpha;
  g.beginPath(); pathFn(); g.fillStyle = color; g.fill();
  g.lineWidth = 5; g.strokeStyle = OUTLINE; g.stroke();
  if (holes) {
    g.save(); g.beginPath(); pathFn(); g.clip();
    g.fillStyle = HOLE; g.globalAlpha = alpha * .55;
    for (let yy = 0; yy < H; yy += 24) for (let xx = (yy / 24 % 2) * 12; xx < W; xx += 24) {
      g.beginPath(); g.arc(xx, yy, 3, 0, Math.PI * 2); g.fill();
    }
    g.restore();
  }
  g.restore();
}
function peacock(cx, cy, s, open, alpha) {
  if (alpha <= 0) return;
  const n = 21, spread = Math.PI * .95 * easeOut(open);
  for (let i = 0; i < n; i++) {
    const ang = -Math.PI / 2 - spread / 2 + spread * i / (n - 1);
    const len = 360 * s * (.75 + .25 * easeOut(open));
    const ex = cx + Math.cos(ang) * len, ey = cy + Math.sin(ang) * len;
    g.save(); g.globalAlpha = alpha; g.strokeStyle = OUTLINE; g.lineWidth = 6 * s;
    g.beginPath(); g.moveTo(cx, cy); g.lineTo(ex, ey); g.stroke();
    g.fillStyle = OCHRE; g.beginPath(); g.ellipse(ex, ey, 30 * s, 44 * s, ang + Math.PI / 2, 0, Math.PI * 2); g.fill();
    g.lineWidth = 4 * s; g.stroke();
    g.fillStyle = C.teal; g.beginPath(); g.ellipse(ex, ey, 16 * s, 24 * s, ang + Math.PI / 2, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#122'; g.beginPath(); g.arc(ex, ey, 7 * s, 0, Math.PI * 2); g.fill();
    g.restore();
  }
  // body
  puppet(() => {
    g.moveTo(cx - 60 * s, cy + 40 * s);
    g.bezierCurveTo(cx - 80 * s, cy - 80 * s, cx - 20 * s, cy - 140 * s, cx - 10 * s, cy - 220 * s);
    g.bezierCurveTo(cx - 8 * s, cy - 262 * s, cx + 40 * s, cy - 262 * s, cx + 36 * s, cy - 226 * s);
    g.bezierCurveTo(cx + 26 * s, cy - 190 * s, cx + 30 * s, cy - 120 * s, cx + 70 * s, cy - 40 * s);
    g.bezierCurveTo(cx + 90 * s, cy + 20 * s, cx + 40 * s, cy + 80 * s, cx - 60 * s, cy + 40 * s);
  }, LEATHER, alpha);
  // crest + beak
  g.save(); g.globalAlpha = alpha; g.strokeStyle = OUTLINE; g.lineWidth = 4 * s;
  for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(cx + 12 * s, cy - 255 * s); g.lineTo(cx + (12 + k * 16) * s, cy - 300 * s); g.stroke();
    g.fillStyle = SAFFRON; g.beginPath(); g.arc(cx + (12 + k * 16) * s, cy - 304 * s, 7 * s, 0, 7); g.fill(); }
  g.fillStyle = OUTLINE; g.beginPath(); g.moveTo(cx + 34 * s, cy - 240 * s); g.lineTo(cx + 62 * s, cy - 232 * s); g.lineTo(cx + 34 * s, cy - 226 * s); g.fill();
  g.fillStyle = HOLE; g.beginPath(); g.arc(cx + 18 * s, cy - 238 * s, 6 * s, 0, 7); g.fill();
  // legs
  g.lineWidth = 6 * s; g.beginPath(); g.moveTo(cx - 10 * s, cy + 50 * s); g.lineTo(cx - 20 * s, cy + 150 * s); g.moveTo(cx + 20 * s, cy + 50 * s); g.lineTo(cx + 30 * s, cy + 150 * s); g.stroke();
  g.restore();
}
function owl(cx, cy, s, alpha) {
  puppet(() => {
    g.moveTo(cx - 90 * s, cy - 120 * s); g.lineTo(cx - 60 * s, cy - 80 * s);
    g.quadraticCurveTo(cx, cy - 110 * s, cx + 60 * s, cy - 80 * s); g.lineTo(cx + 90 * s, cy - 120 * s);
    g.quadraticCurveTo(cx + 140 * s, cy + 40 * s, cx + 70 * s, cy + 140 * s);
    g.quadraticCurveTo(cx, cy + 170 * s, cx - 70 * s, cy + 140 * s);
    g.quadraticCurveTo(cx - 140 * s, cy + 40 * s, cx - 90 * s, cy - 120 * s);
  }, OCHRE, alpha);
  if (alpha <= 0) return;
  g.save(); g.globalAlpha = alpha;
  [-1, 1].forEach(k => {
    g.fillStyle = CREAM; g.beginPath(); g.arc(cx + k * 40 * s, cy - 30 * s, 32 * s, 0, 7); g.fill();
    g.strokeStyle = OUTLINE; g.lineWidth = 4 * s; g.stroke();
    g.fillStyle = OUTLINE; g.beginPath(); g.arc(cx + k * 40 * s, cy - 28 * s, 14 * s, 0, 7); g.fill();
  });
  g.fillStyle = SAFFRON; g.beginPath(); g.moveTo(cx - 12 * s, cy); g.lineTo(cx + 12 * s, cy); g.lineTo(cx, cy + 26 * s); g.fill();
  g.restore();
}
function heron(cx, cy, s, alpha) {
  puppet(() => {
    g.moveTo(cx - 110 * s, cy + 10 * s);
    g.quadraticCurveTo(cx - 40 * s, cy - 70 * s, cx + 40 * s, cy - 30 * s);
    g.bezierCurveTo(cx + 70 * s, cy - 90 * s, cx + 10 * s, cy - 130 * s, cx + 40 * s, cy - 180 * s);
    g.quadraticCurveTo(cx + 60 * s, cy - 205 * s, cx + 80 * s, cy - 190 * s);
    g.lineTo(cx + 170 * s, cy - 175 * s); g.lineTo(cx + 78 * s, cy - 170 * s);
    g.bezierCurveTo(cx + 40 * s, cy - 140 * s, cx + 100 * s, cy - 80 * s, cx + 60 * s, cy + 10 * s);
    g.quadraticCurveTo(cx - 20 * s, cy + 50 * s, cx - 110 * s, cy + 10 * s);
  }, '#B0532A', alpha);
  if (alpha <= 0) return;
  g.save(); g.globalAlpha = alpha; g.strokeStyle = OUTLINE; g.lineWidth = 6 * s;
  g.beginPath(); g.moveTo(cx, cy + 30 * s); g.lineTo(cx, cy + 180 * s); g.stroke();
  g.beginPath(); g.moveTo(cx - 10 * s, cy + 30 * s); g.lineTo(cx - 40 * s, cy + 90 * s); g.lineTo(cx - 5 * s, cy + 110 * s); g.stroke();
  g.fillStyle = HOLE; g.beginPath(); g.arc(cx + 66 * s, cy - 184 * s, 5 * s, 0, 7); g.fill();
  g.restore();
}
function boat(cx, cy, s, alpha) {
  puppet(() => {
    g.moveTo(cx - 170 * s, cy); g.lineTo(cx + 170 * s, cy);
    g.quadraticCurveTo(cx + 120 * s, cy + 90 * s, cx, cy + 90 * s);
    g.quadraticCurveTo(cx - 120 * s, cy + 90 * s, cx - 170 * s, cy);
  }, LEATHER, alpha);
  puppet(() => { g.moveTo(cx + 6 * s, cy - 10 * s); g.lineTo(cx + 6 * s, cy - 230 * s); g.lineTo(cx + 140 * s, cy - 30 * s); g.closePath(); }, CREAM, alpha * .9);
  puppet(() => { g.moveTo(cx - 6 * s, cy - 20 * s); g.lineTo(cx - 6 * s, cy - 200 * s); g.lineTo(cx - 120 * s, cy - 30 * s); g.closePath(); }, OCHRE, alpha * .9);
  if (alpha <= 0) return;
  g.save(); g.globalAlpha = alpha; g.strokeStyle = OUTLINE; g.lineWidth = 3 * s;
  for (let i = 0; i < 3; i++) { g.beginPath(); const yy = cy + 110 * s + i * 18 * s; g.moveTo(cx - 200 * s, yy);
    for (let x = -200; x <= 200; x += 40) g.quadraticCurveTo(cx + (x + 10) * s, yy - 10 * s, cx + (x + 20) * s, yy); g.stroke(); }
  g.restore();
}
function loomPuppet(t, cx, cy, s, alpha, rows) {
  if (alpha <= 0) return;
  g.save(); g.globalAlpha = alpha;
  const w = 420 * s, h = 300 * s, x0 = cx - w / 2, y0 = cy - h / 2;
  g.strokeStyle = OUTLINE; g.lineWidth = 12 * s; g.strokeRect(x0, y0, w, h);
  g.lineWidth = 2; g.strokeStyle = 'rgba(42,22,10,.7)';
  const warps = 24;
  for (let i = 1; i < warps; i++) { const x = x0 + i * w / warps; g.beginPath(); g.moveTo(x, y0); g.lineTo(x, y0 + h); g.stroke(); }
  const rh = 12 * s, maxR = Math.floor((h - 10) / rh);
  for (let r = 0; r < Math.min(rows, maxR); r++) {
    const y = y0 + h - 6 - (r + 1) * rh;
    g.fillStyle = r % 4 < 2 ? LEATHER : OCHRE;
    for (let i = 0; i < warps; i++) if ((i + r) % 2) g.fillRect(x0 + i * w / warps, y + 2, w / warps, rh - 3);
  }
  // shuttle moving
  const sx = x0 + (Math.sin(t * 4) * .5 + .5) * w;
  g.fillStyle = SAFFRON; g.beginPath(); g.ellipse(sx, y0 + h - 6 - (Math.min(rows, maxR) + .5) * rh, 26 * s, 9 * s, 0, 0, 7); g.fill();
  g.restore();
}
const warm = (txt, y, o) => textBlock(txt, y, Object.assign({ color: CREAM }, o));
const shadowText = (txt, y, o) => { // dark text on bright screen
  return textBlock(txt, y, Object.assign({ color: '#2A160A' }, o));
};

