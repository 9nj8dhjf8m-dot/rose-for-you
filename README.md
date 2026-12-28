
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Для тебя ❤️</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  background: #050008;
  color: white;
  min-height: 100vh;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-family: Arial, sans-serif;
}
h1 {
  color: #ffb6c9;
  font-size: 34px;
  margin-bottom: 12px;
  text-shadow: 0 0 18px #ff1768;
  animation: glow 2s infinite alternate;
}
canvas {
  width: min(95vw, 600px);
  height: min(75vh, 600px);
}
@keyframes glow {
  from { opacity: .7; }
  to { opacity: 1; text-shadow: 0 0 30px #ff1768; }
}
</style>
</head>
<body>
<h1>Для тебя! ❤️</h1>
<canvas id="rose"></canvas>
<script>
const canvas = document.getElementById("rose");
const ctx = canvas.getContext("2d");
let w, h, particles = [];

function resize() {
  const dpr = window.devicePixelRatio || 1;
  w = canvas.clientWidth;
  h = canvas.clientHeight;
  canvas.width = w * dpr;
  canvas.height = h * dpr;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  createRose();
}

function createRose() {
  particles = [];
  const cx = w / 2;
  const cy = h / 2 - 15;
  for (let i = 0; i < 2600; i++) {
    const t = Math.random() * Math.PI * 2;
    const r = Math.sqrt(Math.random());
    const petal = 1 + 0.22 * Math.cos(5 * t);
    const x = Math.cos(t) * r * petal;
    const y = Math.sin(t) * r * petal;
    particles.push({
      x: cx + x * Math.min(w, h) * 0.31,
      y: cy + y * Math.min(w, h) * 0.31,
      size: Math.random() * 2 + 0.5,
      phase: Math.random() * 6.28,
      speed: Math.random() * 2 + 0.5
    });
  }
  for (let i = 0; i < 500; i++) {
    const y = Math.random() * h * 0.55;
    const x = cx + (Math.random() - 0.5) * 13;
    particles.push({
      x, y: cy + y * 0.65,
      size: Math.random() * 1.8 + 0.5,
      phase: Math.random() * 6.28,
      speed: Math.random() * 2 + 0.5,
      green: true
    });
  }
}

function draw(time) {
  ctx.clearRect(0, 0, w, h);
  const cx = w / 2;
  const cy = h / 2 - 15;

  particles.forEach(p => {
    const pulse = 0.45 + 0.55 *
      Math.abs(Math.sin(time * 0.001 * p.speed + p.phase));
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.size * pulse, 0, Math.PI * 2);
    ctx.fillStyle = p.green
      ? `rgba(70,255,130,${pulse})`
      : `rgba(255,${35 + Math.floor(pulse * 90)},${100 + Math.floor(pulse * 100)},${pulse})`;
    ctx.shadowBlur = 10 * pulse;
    ctx.shadowColor = p.green ? "#39ff80" : "#ff1768";
    ctx.fill();
  });

  ctx.shadowBlur = 0;
  requestAnimationFrame(draw);
}

window.addEventListener("resize", resize);
resize();
requestAnimationFrame(draw);
</script>
</body>
</html>
