/* ═══════════════════════════════════════════════════════════
   DataEDU — Interactive Demos
   All live visualizations for ML & AI learning
═══════════════════════════════════════════════════════════ */

// ── Color palette (matches CSS variables) ─────────────
const C = {
  bg0: '#06060F',
  bg1: '#0E0E1C',
  bg2: '#14142A',
  bg3: '#1C1C38',
  teal: '#00D4AA',
  violet: '#9D4EDD',
  coral: '#FF6B9D',
  amber: '#FFB703',
  lime: '#B7FF00',
  frost: '#A8EDEA',
  text1: '#EEF0FF',
  text2: '#9498C8',
  text3: '#5A5E8A',
  grid: 'rgba(148,152,200,0.06)',
};

// ── Math helpers ────────────────────────────────────────
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const lerp = (a, b, t) => a + (b - a) * t;
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

// ── Canvas helpers ──────────────────────────────────────
function makeCanvas(w, h) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  c.className = 'demo-canvas';
  return c;
}

function drawGrid(ctx, w, h, step = 40) {
  ctx.strokeStyle = C.grid;
  ctx.lineWidth = 1;
  for (let x = 0; x < w; x += step) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
  }
  for (let y = 0; y < h; y += step) {
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
  }
}

function drawAxes(ctx, cx, cy, w, h) {
  ctx.strokeStyle = C.text3;
  ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(0, cy); ctx.lineTo(w, cy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx, 0); ctx.lineTo(cx, h); ctx.stroke();
}

// ── Demo Router ─────────────────────────────────────────
function initDemo(type, containerId) {
  const container = document.getElementById(containerId);
  if (!container) return;

  const demos = {
    'probability-sim': initProbabilityDemo,
    'distribution-explorer': initDistributionDemo,
    'statistics-viz': initStatisticsDemo,
    'linear-algebra-viz': initLinearAlgebraDemo,
    'derivative-viz': initDerivativeDemo,
    'ml-types': initMLTypesDemo,
    'linear-regression': initLinearRegressionDemo,
    'logistic-regression': initLogisticDemo,
    'decision-tree-viz': initDecisionTreeDemo,
    'kmeans-viz': initKMeansDemo,
    'bias-variance': initBiasVarianceDemo,
    'confusion-matrix': initConfusionMatrixDemo,
    'roc-curve': initROCDemo,
    'bias-variance-detail': initBiasVarianceDemo,
    'cross-val-viz': initCrossValDemo,
    'perceptron-viz': initPerceptronDemo,
    'activation-functions': initActivationFunctionsDemo,
    'neural-net-viz': initNeuralNetDemo,
    'gradient-descent-anim': initGradientDescentDemo,
    'backprop-viz': initGradientDescentDemo,
    'cnn-viz': initCNNDemo,
    'regularization-viz': initRegularizationDemo,
    'attention-viz': initAttentionDemo,
    'llm-viz': initLLMDemo,
    'embedding-viz': initEmbeddingDemo,
    'rl-viz': initRLDemo,
    'numpy-viz': initNumPyDemo,
    'pandas-viz': initPandasDemo,
    'chart-viz': initChartDemo,
    'pipeline-viz': initPipelineDemo,
    'deployment-viz': initDeploymentDemo,
  };

  const fn = demos[type];
  if (fn) {
    container.innerHTML = '';
    fn(container);
  } else {
    container.innerHTML = `<div class="demo-loading">
      <div style="font-size:3rem">🎮</div>
      <p style="color:var(--text-2)">Demo: <code>${type}</code></p>
      <p style="color:var(--text-3);font-size:0.8rem">Interactive visualization</p>
    </div>`;
  }
}

// ═══════════════════════════════════════════════════════
// 1. PROBABILITY SIMULATOR
// ═══════════════════════════════════════════════════════
function initProbabilityDemo(container) {
  let flips = 0, heads = 0, animId = null, running = false;

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <button class="demo-btn primary" id="flip-btn">Flip Coin</button>
      <button class="demo-btn" id="flip100-btn">Flip ×100</button>
      <button class="demo-btn" id="prob-reset">Reset</button>
      <span class="demo-info" id="prob-stats">Total: 0 | Heads: 0 | P(H) = —</span>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="prob-canvas" width="680" height="340" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>Flips</label><span id="ps-flips">0</span></div>
      <div class="stat-item"><label>Heads</label><span id="ps-heads">0</span></div>
      <div class="stat-item"><label>P(Heads)</label><span id="ps-prob">—</span></div>
      <div class="stat-item"><label>True P(H)</label><span style="color:var(--amber)">0.5000</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('prob-canvas');
  const ctx = canvas.getContext('2d');
  const history = [];

  function draw() {
    const W = canvas.width, H = canvas.height;
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);
    drawGrid(ctx, W, H, 50);

    if (history.length < 2) return;

    // Draw convergence line
    const padL = 60, padB = 40, padT = 30, padR = 20;
    const gW = W - padL - padR, gH = H - padT - padB;

    // True probability line
    ctx.strokeStyle = C.amber;
    ctx.lineWidth = 1.5;
    ctx.setLineDash([6, 4]);
    const py = padT + gH * 0.5;
    ctx.beginPath(); ctx.moveTo(padL, py); ctx.lineTo(W - padR, py); ctx.stroke();
    ctx.setLineDash([]);

    // Label
    ctx.fillStyle = C.amber;
    ctx.font = '11px JetBrains Mono, monospace';
    ctx.fillText('P = 0.5', W - padR - 50, py - 6);

    // Convergence line
    ctx.strokeStyle = C.teal;
    ctx.lineWidth = 2;
    ctx.beginPath();
    history.forEach((p, i) => {
      const x = padL + (i / (history.length - 1)) * gW;
      const y = padT + (1 - p) * gH;
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    });
    ctx.stroke();

    // Fill under line
    ctx.fillStyle = 'rgba(0,212,170,0.06)';
    ctx.lineTo(padL + gW, padT + gH);
    ctx.lineTo(padL, padT + gH);
    ctx.closePath();
    ctx.fill();

    // Current dot
    const lastP = history[history.length - 1];
    const lx = padL + gW;
    const ly = padT + (1 - lastP) * gH;
    ctx.fillStyle = C.teal;
    ctx.beginPath();
    ctx.arc(lx, ly, 5, 0, Math.PI * 2);
    ctx.fill();

    // Axes labels
    ctx.fillStyle = C.text3;
    ctx.font = '11px Space Grotesk, sans-serif';
    ctx.fillText('0.0', padL - 28, padT + gH + 4);
    ctx.fillText('0.5', padL - 28, padT + gH * 0.5 + 4);
    ctx.fillText('1.0', padL - 28, padT + 4);
    ctx.fillText('Number of flips', padL + gW / 2 - 50, H - 5);
    ctx.fillText(Math.floor(flips / 2).toString(), padL + gW / 2, padT + gH + 14);
    ctx.fillText(flips.toString(), padL + gW, padT + gH + 14);
  }

  function doFlip() {
    flips++;
    if (Math.random() < 0.5) heads++;
    const p = heads / flips;
    history.push(p);

    document.getElementById('ps-flips').textContent = flips;
    document.getElementById('ps-heads').textContent = heads;
    document.getElementById('ps-prob').textContent = p.toFixed(4);
    document.getElementById('prob-stats').textContent =
      `Total: ${flips} | Heads: ${heads} | P(H) = ${p.toFixed(4)}`;
    draw();
  }

  function flip100() {
    let i = 0;
    const id = setInterval(() => {
      doFlip();
      if (++i >= 100) clearInterval(id);
    }, 12);
  }

  function reset() {
    flips = 0; heads = 0; history.length = 0;
    document.getElementById('ps-flips').textContent = '0';
    document.getElementById('ps-heads').textContent = '0';
    document.getElementById('ps-prob').textContent = '—';
    document.getElementById('prob-stats').textContent = 'Total: 0 | Heads: 0 | P(H) = —';
    draw();
  }

  document.getElementById('flip-btn').onclick = doFlip;
  document.getElementById('flip100-btn').onclick = flip100;
  document.getElementById('prob-reset').onclick = reset;
  draw();
}

// ═══════════════════════════════════════════════════════
// 2. NORMAL DISTRIBUTION EXPLORER
// ═══════════════════════════════════════════════════════
function initDistributionDemo(container) {
  let mu = 0, sigma = 1;

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <label class="demo-label">Mean (μ)
        <input type="range" id="dist-mu" class="demo-input" min="-3" max="3" step="0.1" value="0">
        <span id="dist-mu-val">0.0</span>
      </label>
      <label class="demo-label">Std Dev (σ)
        <input type="range" id="dist-sigma" class="demo-input" min="0.3" max="3" step="0.1" value="1">
        <span id="dist-sigma-val">1.0</span>
      </label>
      <button class="demo-btn" id="dist-reset">Reset</button>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="dist-canvas" width="680" height="340" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>Mean (μ)</label><span id="dist-s-mu">0.00</span></div>
      <div class="stat-item"><label>Std Dev (σ)</label><span id="dist-s-sigma">1.00</span></div>
      <div class="stat-item"><label>68% range</label><span id="dist-s-68">-1.00 to 1.00</span></div>
      <div class="stat-item"><label>95% range</label><span id="dist-s-95">-2.00 to 2.00</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('dist-canvas');
  const ctx = canvas.getContext('2d');

  const normal = (x, m, s) => (1 / (s * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * ((x - m) / s) ** 2);

  function draw() {
    const W = canvas.width, H = canvas.height;
    const padL = 50, padR = 30, padT = 30, padB = 40;
    const gW = W - padL - padR, gH = H - padT - padB;
    const xMin = -6, xMax = 6;
    const peakY = normal(mu, mu, sigma);
    const yMax = peakY * 1.15;

    const toX = x => padL + ((x - xMin) / (xMax - xMin)) * gW;
    const toY = y => padT + gH - (y / yMax) * gH;

    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);
    drawGrid(ctx, W, H, 60);

    // Shade regions (68%, 95%, 99.7%)
    const regions = [
      { lo: mu - 3 * sigma, hi: mu + 3 * sigma, color: 'rgba(157,78,221,0.08)' },
      { lo: mu - 2 * sigma, hi: mu + 2 * sigma, color: 'rgba(157,78,221,0.12)' },
      { lo: mu - sigma,     hi: mu + sigma,     color: 'rgba(0,212,170,0.15)' },
    ];

    regions.forEach(({ lo, hi, color }) => {
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.moveTo(toX(lo), toY(0));
      for (let x = lo; x <= hi; x += 0.05) {
        ctx.lineTo(toX(x), toY(normal(x, mu, sigma)));
      }
      ctx.lineTo(toX(hi), toY(0));
      ctx.closePath();
      ctx.fill();
    });

    // Vertical lines at σ boundaries
    const lines = [
      { x: mu - sigma, label: 'μ-σ', color: C.teal },
      { x: mu + sigma, label: 'μ+σ', color: C.teal },
      { x: mu - 2 * sigma, label: 'μ-2σ', color: C.violet },
      { x: mu + 2 * sigma, label: 'μ+2σ', color: C.violet },
    ];

    lines.forEach(({ x, label, color }) => {
      if (x < xMin || x > xMax) return;
      ctx.strokeStyle = color + '80';
      ctx.lineWidth = 1;
      ctx.setLineDash([4, 4]);
      ctx.beginPath();
      ctx.moveTo(toX(x), toY(0));
      ctx.lineTo(toX(x), padT);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = color;
      ctx.font = '10px JetBrains Mono, monospace';
      ctx.fillText(label, toX(x) - 15, padT + 12);
    });

    // Mean line
    ctx.strokeStyle = C.amber;
    ctx.lineWidth = 1.5;
    ctx.setLineDash([5, 3]);
    ctx.beginPath();
    ctx.moveTo(toX(mu), toY(0));
    ctx.lineTo(toX(mu), padT);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = C.amber;
    ctx.font = '10px JetBrains Mono, monospace';
    ctx.fillText('μ', toX(mu) + 4, padT + 12);

    // Draw the bell curve
    ctx.strokeStyle = C.teal;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    let first = true;
    for (let x = xMin; x <= xMax; x += 0.05) {
      const px = toX(x), py = toY(normal(x, mu, sigma));
      if (first) { ctx.moveTo(px, py); first = false; }
      else ctx.lineTo(px, py);
    }
    ctx.stroke();

    // X axis
    ctx.strokeStyle = C.text3;
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(padL, toY(0)); ctx.lineTo(W - padR, toY(0)); ctx.stroke();

    // X labels
    ctx.fillStyle = C.text3;
    ctx.font = '11px Space Grotesk, sans-serif';
    for (let x = -6; x <= 6; x += 2) {
      ctx.fillText(x.toString(), toX(x) - 5, toY(0) + 16);
    }

    // 68-95-99.7 labels
    ctx.fillStyle = C.teal;
    ctx.font = '11px Space Grotesk, sans-serif';
    ctx.fillText('68%', toX(mu) - 12, toY(peakY * 0.35));
    ctx.fillStyle = C.violet;
    ctx.fillText('95%', toX(mu) - 12, toY(peakY * 0.15));

    // Stats update
    document.getElementById('dist-s-mu').textContent = mu.toFixed(2);
    document.getElementById('dist-s-sigma').textContent = sigma.toFixed(2);
    document.getElementById('dist-s-68').textContent =
      `${(mu - sigma).toFixed(2)} to ${(mu + sigma).toFixed(2)}`;
    document.getElementById('dist-s-95').textContent =
      `${(mu - 2 * sigma).toFixed(2)} to ${(mu + 2 * sigma).toFixed(2)}`;
  }

  const muInput = document.getElementById('dist-mu');
  const sigmaInput = document.getElementById('dist-sigma');

  muInput.addEventListener('input', () => {
    mu = parseFloat(muInput.value);
    document.getElementById('dist-mu-val').textContent = mu.toFixed(1);
    draw();
  });
  sigmaInput.addEventListener('input', () => {
    sigma = parseFloat(sigmaInput.value);
    document.getElementById('dist-sigma-val').textContent = sigma.toFixed(1);
    draw();
  });
  document.getElementById('dist-reset').onclick = () => {
    mu = 0; sigma = 1;
    muInput.value = '0'; sigmaInput.value = '1';
    document.getElementById('dist-mu-val').textContent = '0.0';
    document.getElementById('dist-sigma-val').textContent = '1.0';
    draw();
  };
  draw();
}

// ═══════════════════════════════════════════════════════
// 3. LINEAR REGRESSION (interactive)
// ═══════════════════════════════════════════════════════
function initLinearRegressionDemo(container) {
  let points = [];

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <button class="demo-btn primary" id="lr-clear">Clear Points</button>
      <button class="demo-btn" id="lr-add-sample">Add Sample Data</button>
      <span class="demo-info">Click on the chart to add data points</span>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="lr-canvas" width="680" height="360" class="demo-canvas" style="cursor:crosshair"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>Slope (β₁)</label><span id="lr-slope">—</span></div>
      <div class="stat-item"><label>Intercept (β₀)</label><span id="lr-intercept">—</span></div>
      <div class="stat-item"><label>R² Score</label><span id="lr-r2">—</span></div>
      <div class="stat-item"><label>Points</label><span id="lr-n">0</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('lr-canvas');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const pad = 50;
  const gW = W - 2 * pad, gH = H - 2 * pad;

  function toCanvas(x, y) {
    return { x: pad + x * gW, y: pad + (1 - y) * gH };
  }
  function toData(cx, cy) {
    return { x: (cx - pad) / gW, y: 1 - (cy - pad) / gH };
  }

  function computeRegression(pts) {
    const n = pts.length;
    if (n < 2) return null;
    const mx = pts.reduce((s, p) => s + p.x, 0) / n;
    const my = pts.reduce((s, p) => s + p.y, 0) / n;
    const num = pts.reduce((s, p) => s + (p.x - mx) * (p.y - my), 0);
    const den = pts.reduce((s, p) => s + (p.x - mx) ** 2, 0);
    if (den === 0) return null;
    const b1 = num / den;
    const b0 = my - b1 * mx;
    const yhat = pts.map(p => b0 + b1 * p.x);
    const ssTot = pts.reduce((s, p) => s + (p.y - my) ** 2, 0);
    const ssRes = pts.reduce((s, p, i) => s + (p.y - yhat[i]) ** 2, 0);
    const r2 = ssTot ? 1 - ssRes / ssTot : 0;
    return { b0, b1, r2 };
  }

  function draw() {
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);
    drawGrid(ctx, W, H, 60);

    // Axes
    ctx.strokeStyle = C.text3;
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(pad, pad); ctx.lineTo(pad, H - pad); ctx.lineTo(W - pad, H - pad); ctx.stroke();

    // Points
    points.forEach(p => {
      const { x, y } = toCanvas(p.x, p.y);
      ctx.fillStyle = C.teal;
      ctx.beginPath();
      ctx.arc(x, y, 6, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = 'rgba(0,212,170,0.2)';
      ctx.beginPath();
      ctx.arc(x, y, 10, 0, Math.PI * 2);
      ctx.fill();
    });

    const reg = computeRegression(points);
    if (reg) {
      // Regression line
      const { b0, b1, r2 } = reg;
      const x0 = 0, x1 = 1;
      const y0 = b0, y1 = b0 + b1;
      const c0 = toCanvas(x0, clamp(y0, -0.2, 1.2));
      const c1 = toCanvas(x1, clamp(y1, -0.2, 1.2));

      ctx.strokeStyle = C.coral;
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(c0.x, c0.y);
      ctx.lineTo(c1.x, c1.y);
      ctx.stroke();

      // Residuals
      ctx.strokeStyle = 'rgba(255,183,3,0.35)';
      ctx.lineWidth = 1;
      ctx.setLineDash([3, 3]);
      points.forEach(p => {
        const yPred = b0 + b1 * p.x;
        const c = toCanvas(p.x, p.y);
        const cp = toCanvas(p.x, yPred);
        ctx.beginPath(); ctx.moveTo(c.x, c.y); ctx.lineTo(cp.x, cp.y); ctx.stroke();
      });
      ctx.setLineDash([]);

      // Equation label
      ctx.fillStyle = C.coral;
      ctx.font = '13px JetBrains Mono, monospace';
      ctx.fillText(`y = ${b1.toFixed(3)}x + ${b0.toFixed(3)}`, pad + 10, pad + 20);
      ctx.fillStyle = C.amber;
      ctx.fillText(`R² = ${r2.toFixed(4)}`, pad + 10, pad + 38);

      document.getElementById('lr-slope').textContent = b1.toFixed(4);
      document.getElementById('lr-intercept').textContent = b0.toFixed(4);
      document.getElementById('lr-r2').textContent = r2.toFixed(4);
    } else {
      document.getElementById('lr-slope').textContent = '—';
      document.getElementById('lr-intercept').textContent = '—';
      document.getElementById('lr-r2').textContent = '—';
    }

    document.getElementById('lr-n').textContent = points.length;

    // Empty state
    if (points.length === 0) {
      ctx.fillStyle = C.text3;
      ctx.font = '14px Space Grotesk, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText('Click anywhere to add data points', W / 2, H / 2);
      ctx.textAlign = 'left';
    }
  }

  canvas.addEventListener('click', e => {
    const rect = canvas.getBoundingClientRect();
    const scaleX = W / rect.width;
    const scaleY = H / rect.height;
    const cx = (e.clientX - rect.left) * scaleX;
    const cy = (e.clientY - rect.top) * scaleY;
    if (cx < pad || cx > W - pad || cy < pad || cy > H - pad) return;
    const p = toData(cx, cy);
    if (p.x < 0 || p.x > 1 || p.y < 0 || p.y > 1) return;
    points.push(p);
    draw();
  });

  document.getElementById('lr-clear').onclick = () => { points = []; draw(); };

  document.getElementById('lr-add-sample').onclick = () => {
    points = [];
    const b0 = 0.2, b1 = 0.55;
    for (let i = 0; i < 18; i++) {
      const x = Math.random() * 0.9 + 0.05;
      const y = b0 + b1 * x + (Math.random() - 0.5) * 0.15;
      points.push({ x, y: clamp(y, 0.02, 0.98) });
    }
    draw();
  };

  draw();
}

// ═══════════════════════════════════════════════════════
// 4. K-MEANS CLUSTERING
// ═══════════════════════════════════════════════════════
function initKMeansDemo(container) {
  let pts = [], centroids = [], k = 3, step = 0;
  const colors = [C.teal, C.coral, C.violet, C.amber, C.lime];

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <label class="demo-label">K (clusters)
        <input type="range" id="km-k" class="demo-input" min="2" max="5" step="1" value="3">
        <span id="km-k-val">3</span>
      </label>
      <button class="demo-btn primary" id="km-init">Generate Data</button>
      <button class="demo-btn" id="km-step">Step →</button>
      <button class="demo-btn" id="km-run">Auto-Run</button>
      <span class="demo-info" id="km-info">Step 0 — Press Init first</span>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="km-canvas" width="680" height="360" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>K</label><span id="km-s-k">3</span></div>
      <div class="stat-item"><label>Iteration</label><span id="km-s-iter">0</span></div>
      <div class="stat-item"><label>Inertia</label><span id="km-s-inertia">—</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('km-canvas');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const pad = 40;

  function generateData() {
    pts = [];
    const numClusters = k + Math.round(Math.random());
    for (let ci = 0; ci < numClusters; ci++) {
      const cx = pad + Math.random() * (W - 2 * pad);
      const cy = pad + Math.random() * (H - 2 * pad);
      const n = 20 + Math.floor(Math.random() * 30);
      for (let i = 0; i < n; i++) {
        pts.push({
          x: clamp(cx + (Math.random() - 0.5) * 120, pad, W - pad),
          y: clamp(cy + (Math.random() - 0.5) * 100, pad, H - pad),
          cluster: -1
        });
      }
    }
    // Random centroids
    centroids = [];
    const shuffled = [...pts].sort(() => Math.random() - 0.5);
    for (let i = 0; i < k; i++) {
      centroids.push({ x: shuffled[i].x, y: shuffled[i].y });
    }
    step = 0;
    assign();
    draw();
  }

  function assign() {
    pts.forEach(p => {
      let minD = Infinity, closest = 0;
      centroids.forEach((c, i) => {
        const d = Math.hypot(p.x - c.x, p.y - c.y);
        if (d < minD) { minD = d; closest = i; }
      });
      p.cluster = closest;
    });
  }

  function moveCentroids() {
    let moved = false;
    centroids = centroids.map((c, i) => {
      const cluster = pts.filter(p => p.cluster === i);
      if (!cluster.length) return c;
      const nx = cluster.reduce((s, p) => s + p.x, 0) / cluster.length;
      const ny = cluster.reduce((s, p) => s + p.y, 0) / cluster.length;
      if (Math.abs(nx - c.x) + Math.abs(ny - c.y) > 0.5) moved = true;
      return { x: nx, y: ny };
    });
    return moved;
  }

  function getInertia() {
    return pts.reduce((s, p) => {
      const c = centroids[p.cluster];
      return s + Math.hypot(p.x - c.x, p.y - c.y) ** 2;
    }, 0);
  }

  function doStep() {
    if (pts.length === 0) { generateData(); return; }
    step++;
    const moved = moveCentroids();
    assign();
    draw();
    document.getElementById('km-s-iter').textContent = step;
    document.getElementById('km-s-inertia').textContent = getInertia().toFixed(0);
    document.getElementById('km-info').textContent =
      moved ? `Step ${step} — Centroids moved` : `Step ${step} — Converged! ✓`;
    return moved;
  }

  let autoId = null;
  document.getElementById('km-run').onclick = () => {
    if (autoId) { clearInterval(autoId); autoId = null; document.getElementById('km-run').textContent = 'Auto-Run'; return; }
    document.getElementById('km-run').textContent = 'Stop';
    autoId = setInterval(() => {
      const moved = doStep();
      if (!moved) { clearInterval(autoId); autoId = null; document.getElementById('km-run').textContent = 'Auto-Run'; }
    }, 600);
  };
  document.getElementById('km-step').onclick = doStep;
  document.getElementById('km-init').onclick = generateData;
  document.getElementById('km-k').addEventListener('input', function() {
    k = parseInt(this.value);
    document.getElementById('km-k-val').textContent = k;
    document.getElementById('km-s-k').textContent = k;
    generateData();
  });

  function draw() {
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);
    drawGrid(ctx, W, H, 60);

    // Voronoi-ish background (approximate)
    pts.forEach(p => {
      const col = colors[p.cluster % colors.length];
      ctx.fillStyle = col + '18';
      ctx.beginPath();
      ctx.arc(p.x, p.y, 12, 0, Math.PI * 2);
      ctx.fill();
    });

    // Points
    pts.forEach(p => {
      const col = colors[p.cluster % colors.length];
      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.arc(p.x, p.y, 4, 0, Math.PI * 2);
      ctx.fill();
    });

    // Lines from points to centroids
    pts.forEach(p => {
      const c = centroids[p.cluster];
      ctx.strokeStyle = colors[p.cluster % colors.length] + '25';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(p.x, p.y);
      ctx.lineTo(c.x, c.y);
      ctx.stroke();
    });

    // Centroids
    centroids.forEach((c, i) => {
      const col = colors[i % colors.length];
      ctx.fillStyle = col;
      ctx.strokeStyle = C.bg0;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(c.x, c.y, 10, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      // Cross mark
      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(c.x - 5, c.y); ctx.lineTo(c.x + 5, c.y);
      ctx.moveTo(c.x, c.y - 5); ctx.lineTo(c.x, c.y + 5);
      ctx.stroke();
      ctx.fillStyle = C.text1;
      ctx.font = 'bold 11px Space Grotesk';
      ctx.fillText(`K${i + 1}`, c.x + 13, c.y + 4);
    });

    if (pts.length === 0) {
      ctx.fillStyle = C.text3;
      ctx.font = '14px Space Grotesk';
      ctx.textAlign = 'center';
      ctx.fillText('Click "Generate Data" to start', W / 2, H / 2);
      ctx.textAlign = 'left';
    }
  }

  draw();
}

// ═══════════════════════════════════════════════════════
// 5. GRADIENT DESCENT ANIMATION
// ═══════════════════════════════════════════════════════
function initGradientDescentDemo(container) {
  let lr = 0.15, x = -3.5, animId = null, history = [];

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <label class="demo-label">Learning Rate (α)
        <input type="range" id="gd-lr" class="demo-input" min="0.01" max="0.9" step="0.01" value="0.15">
        <span id="gd-lr-val">0.15</span>
      </label>
      <button class="demo-btn primary" id="gd-play">▶ Play</button>
      <button class="demo-btn" id="gd-reset">Reset</button>
      <button class="demo-btn" id="gd-step">Step</button>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="gd-canvas" width="680" height="360" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>x (position)</label><span id="gd-x">-3.500</span></div>
      <div class="stat-item"><label>f(x) = Loss</label><span id="gd-fx">—</span></div>
      <div class="stat-item"><label>Gradient</label><span id="gd-grad">—</span></div>
      <div class="stat-item"><label>Iterations</label><span id="gd-iter">0</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('gd-canvas');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;

  // f(x) = 0.3x⁴ - 2x² + 0.5x + 3 — has local and global minima
  const f = x => 0.3 * x ** 4 - 2 * x ** 2 + 0.5 * x + 3;
  const df = x => 1.2 * x ** 3 - 4 * x + 0.5;

  const xMin = -4, xMax = 4;
  const yMin = -1, yMax = 12;

  function toC(xi, yi) {
    const pad = 50;
    return {
      x: pad + ((xi - xMin) / (xMax - xMin)) * (W - 2 * pad),
      y: (H - pad) - ((yi - yMin) / (yMax - yMin)) * (H - 2 * pad)
    };
  }

  function draw() {
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);
    drawGrid(ctx, W, H, 60);

    // Draw function curve
    ctx.strokeStyle = C.teal;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    let first = true;
    for (let xi = xMin; xi <= xMax; xi += 0.05) {
      const { x: px, y: py } = toC(xi, f(xi));
      if (py < 0 || py > H) { first = true; continue; }
      if (first) { ctx.moveTo(px, py); first = false; }
      else ctx.lineTo(px, py);
    }
    ctx.stroke();

    // Fill under curve
    ctx.fillStyle = 'rgba(0,212,170,0.04)';
    ctx.beginPath();
    for (let xi = xMin; xi <= xMax; xi += 0.05) {
      const { x: px, y: py } = toC(xi, f(xi));
      if (xi === xMin) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.lineTo(toC(xMax, yMin).x, toC(xMax, yMin).y);
    ctx.lineTo(toC(xMin, yMin).x, toC(xMin, yMin).y);
    ctx.closePath();
    ctx.fill();

    // Path history
    if (history.length > 1) {
      ctx.strokeStyle = C.amber + '60';
      ctx.lineWidth = 1.5;
      ctx.setLineDash([3, 3]);
      ctx.beginPath();
      history.forEach((xi, i) => {
        const { x: px, y: py } = toC(xi, f(xi));
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      });
      ctx.stroke();
      ctx.setLineDash([]);
    }

    // Tangent line at current x
    const slope = df(x);
    const b = f(x) - slope * x;
    const tx0 = x - 0.5, tx1 = x + 0.5;
    const tc0 = toC(tx0, slope * tx0 + b);
    const tc1 = toC(tx1, slope * tx1 + b);
    ctx.strokeStyle = C.coral + '90';
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(tc0.x, tc0.y);
    ctx.lineTo(tc1.x, tc1.y);
    ctx.stroke();

    // Ball at current position
    const { x: bx, y: by } = toC(x, f(x));
    ctx.fillStyle = C.coral;
    ctx.shadowColor = C.coral;
    ctx.shadowBlur = 15;
    ctx.beginPath();
    ctx.arc(bx, by, 8, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;

    // Arrow showing gradient step direction
    const stepSize = -lr * df(x);
    const nx = x + stepSize;
    const nc = toC(nx, f(nx));
    ctx.strokeStyle = C.amber;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(bx, by);
    ctx.lineTo(nc.x, nc.y - 10);
    ctx.stroke();

    // Axes
    const axisY = toC(0, 0).y;
    ctx.strokeStyle = C.text3;
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(40, axisY); ctx.lineTo(W - 20, axisY); ctx.stroke();

    // X labels
    ctx.fillStyle = C.text3;
    ctx.font = '11px Space Grotesk';
    for (let xi = -4; xi <= 4; xi++) {
      const { x: px } = toC(xi, 0);
      ctx.fillText(xi.toString(), px - 4, axisY + 16);
    }

    // Stats
    document.getElementById('gd-x').textContent = x.toFixed(4);
    document.getElementById('gd-fx').textContent = f(x).toFixed(4);
    document.getElementById('gd-grad').textContent = df(x).toFixed(4);
    document.getElementById('gd-iter').textContent = history.length - 1;
  }

  function step() {
    x = x - lr * df(x);
    history.push(x);
    draw();
  }

  function reset() {
    x = -3.5;
    history = [x];
    if (animId) { cancelAnimationFrame(animId); animId = null; }
    document.getElementById('gd-play').textContent = '▶ Play';
    draw();
  }

  let playing = false;
  function play() {
    if (!playing) {
      playing = true;
      document.getElementById('gd-play').textContent = '⏸ Pause';
      const loop = () => {
        if (!playing) return;
        step();
        if (Math.abs(df(x)) < 0.001 || history.length > 200) {
          playing = false;
          document.getElementById('gd-play').textContent = '▶ Play';
          return;
        }
        animId = setTimeout(loop, 120);
      };
      loop();
    } else {
      playing = false;
      document.getElementById('gd-play').textContent = '▶ Play';
    }
  }

  document.getElementById('gd-play').onclick = play;
  document.getElementById('gd-step').onclick = step;
  document.getElementById('gd-reset').onclick = reset;
  document.getElementById('gd-lr').addEventListener('input', function() {
    lr = parseFloat(this.value);
    document.getElementById('gd-lr-val').textContent = lr.toFixed(2);
  });

  history.push(x);
  draw();
}

// ═══════════════════════════════════════════════════════
// 6. NEURAL NETWORK VISUALIZER
// ═══════════════════════════════════════════════════════
function initNeuralNetDemo(container) {
  let layers = [3, 4, 4, 2];
  let animPhase = 0;

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <label class="demo-label">Hidden Neurons
        <input type="range" id="nn-h" class="demo-input" min="2" max="8" step="1" value="4">
        <span id="nn-h-val">4</span>
      </label>
      <label class="demo-label">Hidden Layers
        <input type="range" id="nn-l" class="demo-input" min="1" max="4" step="1" value="2">
        <span id="nn-l-val">2</span>
      </label>
      <button class="demo-btn primary" id="nn-signal">Send Signal ▶</button>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="nn-canvas" width="680" height="380" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>Layers</label><span id="nn-s-layers">4</span></div>
      <div class="stat-item"><label>Neurons</label><span id="nn-s-neurons">13</span></div>
      <div class="stat-item"><label>Parameters</label><span id="nn-s-params">—</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('nn-canvas');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;

  let activations = null;
  let signalAnim = null;

  function countParams(ls) {
    let p = 0;
    for (let i = 0; i < ls.length - 1; i++) {
      p += ls[i] * ls[i + 1] + ls[i + 1];
    }
    return p;
  }

  function getNeuronPos(layerIdx, neuronIdx, ls) {
    const xPad = 80, yPad = 40;
    const gW = W - 2 * xPad, gH = H - 2 * yPad;
    const x = xPad + (layerIdx / (ls.length - 1)) * gW;
    const nCount = ls[layerIdx];
    const startY = H / 2 - ((nCount - 1) / 2) * (gH / (Math.max(...ls) + 1));
    const spacing = gH / (Math.max(...ls) + 1);
    const y = H / 2 - ((nCount - 1) / 2) * Math.min(spacing, 60) + neuronIdx * Math.min(spacing, 60);
    return { x, y };
  }

  function draw(activeLayer = -1) {
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);

    // Connections
    for (let li = 0; li < layers.length - 1; li++) {
      for (let ni = 0; ni < layers[li]; ni++) {
        for (let nj = 0; nj < layers[li + 1]; nj++) {
          const p1 = getNeuronPos(li, ni, layers);
          const p2 = getNeuronPos(li + 1, nj, layers);
          const active = li < activeLayer;
          const weight = Math.random() > 0.5 ? 1 : -1;
          ctx.strokeStyle = active
            ? (weight > 0 ? C.teal + 'CC' : C.coral + 'CC')
            : 'rgba(148,152,200,0.07)';
          ctx.lineWidth = active ? 1.5 : 0.8;
          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.lineTo(p2.x, p2.y);
          ctx.stroke();
        }
      }
    }

    // Layer labels
    const labels = ['Input', ...Array(layers.length - 2).fill('Hidden'), 'Output'];
    layers.forEach((_, li) => {
      const pos = getNeuronPos(li, 0, layers);
      ctx.fillStyle = C.text3;
      ctx.font = '10px Space Grotesk';
      ctx.textAlign = 'center';
      ctx.fillText(labels[Math.min(li, labels.length - 1)], pos.x, 20);
      ctx.fillText(`${layers[li]}`, pos.x, H - 10);
      ctx.textAlign = 'left';
    });

    // Neurons
    layers.forEach((n, li) => {
      for (let ni = 0; ni < n; ni++) {
        const { x, y } = getNeuronPos(li, ni, layers);
        const isActive = li <= activeLayer;
        const act = activations && activations[li] && activations[li][ni] !== undefined
          ? activations[li][ni] : 0;

        // Glow
        if (isActive) {
          const grad = ctx.createRadialGradient(x, y, 0, x, y, 20);
          grad.addColorStop(0, C.teal + '40');
          grad.addColorStop(1, 'transparent');
          ctx.fillStyle = grad;
          ctx.beginPath(); ctx.arc(x, y, 20, 0, Math.PI * 2); ctx.fill();
        }

        // Neuron circle
        ctx.fillStyle = isActive
          ? `rgba(${hexToRgb(C.teal)}, ${0.3 + 0.5 * act})`
          : C.bg3;
        ctx.strokeStyle = isActive ? C.teal : C.text3 + '40';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.arc(x, y, 12, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Activation value
        if (isActive) {
          ctx.fillStyle = C.teal;
          ctx.font = 'bold 9px JetBrains Mono';
          ctx.textAlign = 'center';
          ctx.fillText(act.toFixed(2), x, y + 3);
          ctx.textAlign = 'left';
        }
      }
    });
  }

  function hexToRgb(hex) {
    const r = parseInt(hex.slice(1, 3), 16);
    const g = parseInt(hex.slice(3, 5), 16);
    const b = parseInt(hex.slice(5, 7), 16);
    return `${r},${g},${b}`;
  }

  function updateStats() {
    const total = layers.reduce((s, n) => s + n, 0);
    document.getElementById('nn-s-layers').textContent = layers.length;
    document.getElementById('nn-s-neurons').textContent = total;
    document.getElementById('nn-s-params').textContent = countParams(layers).toLocaleString();
  }

  function sendSignal() {
    activations = layers.map(n => Array.from({ length: n }, () => Math.random()));
    let li = 0;
    if (signalAnim) clearInterval(signalAnim);
    signalAnim = setInterval(() => {
      draw(li);
      li++;
      if (li >= layers.length) {
        clearInterval(signalAnim);
        setTimeout(() => {
          activations = null;
          draw(-1);
        }, 800);
      }
    }, 400);
  }

  function rebuild() {
    const h = parseInt(document.getElementById('nn-h').value);
    const l = parseInt(document.getElementById('nn-l').value);
    layers = [3, ...Array(l).fill(h), 2];
    document.getElementById('nn-h-val').textContent = h;
    document.getElementById('nn-l-val').textContent = l;
    updateStats();
    draw(-1);
  }

  document.getElementById('nn-h').addEventListener('input', rebuild);
  document.getElementById('nn-l').addEventListener('input', rebuild);
  document.getElementById('nn-signal').onclick = sendSignal;

  updateStats();
  draw(-1);
}

// ═══════════════════════════════════════════════════════
// 7. ACTIVATION FUNCTIONS
// ═══════════════════════════════════════════════════════
function initActivationFunctionsDemo(container) {
  let selected = 'relu';
  const fns = {
    sigmoid: { f: x => 1 / (1 + Math.exp(-x)), label: 'σ(x) = 1/(1+e⁻ˣ)', color: C.teal },
    tanh:    { f: x => Math.tanh(x), label: 'tanh(x)', color: C.violet },
    relu:    { f: x => Math.max(0, x), label: 'max(0, x)', color: C.coral },
    leaky:   { f: x => x > 0 ? x : 0.1 * x, label: 'max(0.1x, x)', color: C.amber },
    swish:   { f: x => x / (1 + Math.exp(-x)), label: 'x·σ(x)', color: C.lime },
  };

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      ${Object.keys(fns).map(k =>
        `<button class="demo-btn ${k === selected ? 'active' : ''}" data-fn="${k}" id="af-${k}">
          ${k.charAt(0).toUpperCase() + k.slice(1)}
        </button>`).join('')}
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="af-canvas" width="680" height="340" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>Function</label><span id="af-name">ReLU</span></div>
      <div class="stat-item"><label>Formula</label><span id="af-formula" style="font-family:monospace">max(0,x)</span></div>
      <div class="stat-item"><label>f(0)</label><span id="af-f0">0.0000</span></div>
      <div class="stat-item"><label>f(1)</label><span id="af-f1">1.0000</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('af-canvas');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const pad = 50;
  const xRange = [-5, 5], yRange = [-1.5, 1.5];

  const toC = (xi, yi) => ({
    x: pad + ((xi - xRange[0]) / (xRange[1] - xRange[0])) * (W - 2 * pad),
    y: (H - pad) - ((yi - yRange[0]) / (yRange[1] - yRange[0])) * (H - 2 * pad)
  });

  function draw() {
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);
    drawGrid(ctx, W, H, 60);

    const fn = fns[selected];

    // Zero lines
    const origin = toC(0, 0);
    ctx.strokeStyle = C.text3;
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(pad, origin.y); ctx.lineTo(W - pad, origin.y); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(origin.x, pad); ctx.lineTo(origin.x, H - pad); ctx.stroke();

    // X labels
    ctx.fillStyle = C.text3;
    ctx.font = '11px Space Grotesk';
    for (let xi = -4; xi <= 4; xi += 2) {
      const { x } = toC(xi, 0);
      ctx.fillText(xi.toString(), x - 4, origin.y + 16);
    }
    for (let yi = -1; yi <= 1; yi++) {
      const { y } = toC(0, yi);
      ctx.fillText(yi.toFixed(1), origin.x - 32, y + 4);
    }

    // Function curve
    ctx.strokeStyle = fn.color;
    ctx.lineWidth = 3;
    ctx.shadowColor = fn.color;
    ctx.shadowBlur = 8;
    ctx.beginPath();
    let first = true;
    for (let xi = xRange[0]; xi <= xRange[1]; xi += 0.05) {
      const yi = fn.f(xi);
      const { x, y } = toC(xi, yi);
      if (y < 0 || y > H) { first = true; continue; }
      if (first) { ctx.moveTo(x, y); first = false; }
      else ctx.lineTo(x, y);
    }
    ctx.stroke();
    ctx.shadowBlur = 0;

    // Highlight at x=0
    const y0 = fn.f(0);
    const dotC = toC(0, y0);
    ctx.fillStyle = fn.color;
    ctx.beginPath();
    ctx.arc(dotC.x, dotC.y, 6, 0, Math.PI * 2);
    ctx.fill();

    // Formula label
    ctx.fillStyle = fn.color;
    ctx.font = 'bold 13px JetBrains Mono, monospace';
    ctx.fillText(fn.label, pad + 10, pad + 24);

    document.getElementById('af-name').textContent = selected;
    document.getElementById('af-formula').textContent = fn.label;
    document.getElementById('af-f0').textContent = fn.f(0).toFixed(4);
    document.getElementById('af-f1').textContent = fn.f(1).toFixed(4);
  }

  Object.keys(fns).forEach(k => {
    document.getElementById(`af-${k}`).onclick = () => {
      document.querySelectorAll('.demo-btn[data-fn]').forEach(b => b.classList.remove('active'));
      document.getElementById(`af-${k}`).classList.add('active');
      selected = k;
      draw();
    };
  });

  draw();
}

// ═══════════════════════════════════════════════════════
// 8. CONFUSION MATRIX
// ═══════════════════════════════════════════════════════
function initConfusionMatrixDemo(container) {
  let threshold = 0.5;

  // Simulated classifier outputs
  const trueLabels = Array.from({ length: 200 }, (_, i) => (i < 100 ? 1 : 0));
  const scores = trueLabels.map(y =>
    y === 1 ? Math.random() * 0.6 + 0.3 : Math.random() * 0.6 + 0.1
  );

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <label class="demo-label">Classification Threshold
        <input type="range" id="cm-thresh" class="demo-input" min="0.01" max="0.99" step="0.01" value="0.5">
        <span id="cm-thresh-val">0.50</span>
      </label>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="cm-canvas" width="680" height="360" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>Precision</label><span id="cm-prec">—</span></div>
      <div class="stat-item"><label>Recall</label><span id="cm-rec">—</span></div>
      <div class="stat-item"><label>F1 Score</label><span id="cm-f1">—</span></div>
      <div class="stat-item"><label>Accuracy</label><span id="cm-acc">—</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('cm-canvas');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;

  function compute(thresh) {
    let TP = 0, FP = 0, TN = 0, FN = 0;
    scores.forEach((s, i) => {
      const pred = s >= thresh ? 1 : 0;
      const actual = trueLabels[i];
      if (pred === 1 && actual === 1) TP++;
      else if (pred === 1 && actual === 0) FP++;
      else if (pred === 0 && actual === 0) TN++;
      else FN++;
    });
    const prec = TP + FP ? TP / (TP + FP) : 0;
    const rec = TP + FN ? TP / (TP + FN) : 0;
    const f1 = prec + rec ? 2 * prec * rec / (prec + rec) : 0;
    const acc = (TP + TN) / trueLabels.length;
    return { TP, FP, TN, FN, prec, rec, f1, acc };
  }

  function draw() {
    const m = compute(threshold);
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);

    // Layout: confusion matrix on left, score distribution on right
    const cellSize = 110;
    const matX = 80, matY = 80;

    // Score distribution histogram on right
    const hX = matX + cellSize * 2 + 60;
    const hW = W - hX - 30;
    const hH = H - 80;
    const buckets = 20;
    const bucketCounts = [Array(buckets).fill(0), Array(buckets).fill(0)];
    scores.forEach((s, i) => {
      const b = Math.min(Math.floor(s * buckets), buckets - 1);
      bucketCounts[trueLabels[i]][b]++;
    });
    const maxCount = Math.max(...bucketCounts[0], ...bucketCounts[1]);
    ctx.fillStyle = C.text3;
    ctx.font = '11px Space Grotesk';
    ctx.fillText('Score Distribution', hX, 55);
    ctx.fillText('Positive (actual)', hX, 68);
    ctx.fillText('Negative (actual)', hX + 120, 68);

    bucketCounts.forEach((bc, cls) => {
      bc.forEach((count, bi) => {
        const bx = hX + (bi / buckets) * hW;
        const bh = (count / maxCount) * (hH - 30);
        const by = 70 + (hH - 30) - bh;
        ctx.fillStyle = (cls === 1 ? C.teal : C.coral) + '80';
        ctx.fillRect(bx, by, hW / buckets - 1, bh);
      });
    });

    // Threshold line on histogram
    const tLineX = hX + threshold * hW;
    ctx.strokeStyle = C.amber;
    ctx.lineWidth = 2;
    ctx.setLineDash([5, 3]);
    ctx.beginPath(); ctx.moveTo(tLineX, 70); ctx.lineTo(tLineX, 70 + hH - 30); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = C.amber;
    ctx.font = '10px Space Grotesk';
    ctx.fillText(`τ=${threshold.toFixed(2)}`, tLineX + 3, 70);

    // Confusion Matrix
    const cells = [
      { label: 'TP', value: m.TP, color: C.teal, r: 0, c: 0 },
      { label: 'FP', value: m.FP, color: C.coral, r: 0, c: 1 },
      { label: 'FN', value: m.FN, color: C.coral, r: 1, c: 0 },
      { label: 'TN', value: m.TN, color: C.teal, r: 1, c: 1 },
    ];

    // Headers
    ctx.fillStyle = C.text2;
    ctx.font = '11px Space Grotesk';
    ctx.textAlign = 'center';
    ctx.fillText('Pred Positive', matX + cellSize * 0.5, matY - 12);
    ctx.fillText('Pred Negative', matX + cellSize * 1.5, matY - 12);
    ctx.save();
    ctx.translate(matX - 20, matY + cellSize);
    ctx.rotate(-Math.PI / 2);
    ctx.fillText('Actual', 0, 0);
    ctx.restore();

    cells.forEach(({ label, value, color, r, c }) => {
      const x = matX + c * cellSize;
      const y = matY + r * cellSize;
      const alpha = Math.min(0.5, value / 60);
      ctx.fillStyle = color + Math.round(alpha * 255).toString(16).padStart(2, '0');
      ctx.strokeStyle = color + '60';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.roundRect(x + 4, y + 4, cellSize - 8, cellSize - 8, 8);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = color;
      ctx.font = 'bold 28px Space Grotesk';
      ctx.fillText(value, x + cellSize / 2, y + cellSize / 2 + 4);
      ctx.fillStyle = C.text3;
      ctx.font = '11px Space Grotesk';
      ctx.fillText(label, x + cellSize / 2, y + cellSize / 2 + 22);
    });

    ctx.textAlign = 'left';

    // Actual labels
    ctx.fillStyle = C.text2;
    ctx.font = '11px Space Grotesk';
    ctx.fillText('Actual +', matX - 65, matY + cellSize * 0.5 + 4);
    ctx.fillText('Actual −', matX - 65, matY + cellSize * 1.5 + 4);

    // Update stats
    document.getElementById('cm-prec').textContent = m.prec.toFixed(4);
    document.getElementById('cm-rec').textContent = m.rec.toFixed(4);
    document.getElementById('cm-f1').textContent = m.f1.toFixed(4);
    document.getElementById('cm-acc').textContent = m.acc.toFixed(4);
  }

  document.getElementById('cm-thresh').addEventListener('input', function() {
    threshold = parseFloat(this.value);
    document.getElementById('cm-thresh-val').textContent = threshold.toFixed(2);
    draw();
  });

  draw();
}

// ═══════════════════════════════════════════════════════
// 9. BIAS-VARIANCE TRADEOFF
// ═══════════════════════════════════════════════════════
function initBiasVarianceDemo(container) {
  let degree = 1;

  // True function: y = sin(x)
  const trueF = x => Math.sin(x) + 0.1;
  const noisyData = Array.from({ length: 20 }, () => {
    const x = Math.random() * Math.PI * 2;
    return { x, y: trueF(x) + (Math.random() - 0.5) * 0.4 };
  }).sort((a, b) => a.x - b.x);

  container.innerHTML = `
  <div class="demo-wrap">
    <div class="demo-controls">
      <label class="demo-label">Model Complexity (degree)
        <input type="range" id="bv-deg" class="demo-input" min="1" max="15" step="1" value="1">
        <span id="bv-deg-val">1</span>
      </label>
    </div>
    <div class="demo-canvas-wrap">
      <canvas id="bv-canvas" width="680" height="360" class="demo-canvas"></canvas>
    </div>
    <div class="demo-stats">
      <div class="stat-item"><label>Degree</label><span id="bv-s-deg">1</span></div>
      <div class="stat-item"><label>Status</label><span id="bv-status" style="color:var(--amber)">Underfitting</span></div>
      <div class="stat-item"><label>Train Error</label><span id="bv-train-err">—</span></div>
    </div>
  </div>`;

  const canvas = document.getElementById('bv-canvas');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const pad = 50;

  function polyFit(pts, deg) {
    // Vandermonde-based least squares (simplified)
    const n = pts.length;
    const X = pts.map(p => Array.from({ length: deg + 1 }, (_, k) => Math.pow(p.x, k)));
    const y = pts.map(p => p.y);
    // Normal equation: coeffs = (XᵀX)⁻¹ Xᵀy (simplified via gradient descent)
    let coeffs = Array(deg + 1).fill(0);
    const predict = x => coeffs.reduce((s, c, k) => s + c * Math.pow(x, k), 0);
    for (let iter = 0; iter < 2000; iter++) {
      const lr = 0.001 / (deg + 1);
      const grads = coeffs.map(() => 0);
      pts.forEach((p, i) => {
        const err = predict(p.x) - p.y;
        X[i].forEach((xk, k) => { grads[k] += 2 * err * xk / n; });
      });
      coeffs = coeffs.map((c, k) => c - lr * grads[k]);
    }
    return predict;
  }

  function draw() {
    ctx.fillStyle = C.bg0;
    ctx.fillRect(0, 0, W, H);
    drawGrid(ctx, W, H, 60);

    const xMin = 0, xMax = Math.PI * 2;
    const yMin = -1.5, yMax = 1.5;
    const toC = (xi, yi) => ({
      x: pad + ((xi - xMin) / (xMax - xMin)) * (W - 2 * pad),
      y: (H - pad) - ((yi - yMin) / (yMax - yMin)) * (H - 2 * pad)
    });

    // True function
    ctx.strokeStyle = C.amber + '80';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([5, 4]);
    ctx.beginPath();
    for (let xi = xMin; xi <= xMax; xi += 0.05) {
      const { x, y } = toC(xi, trueF(xi));
      if (xi === xMin) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.stroke();
    ctx.setLineDash([]);

    ctx.fillStyle = C.amber + '80';
    ctx.font = '10px Space Grotesk';
    ctx.fillText('True function', pad + 5, pad + 16);

    // Data points
    noisyData.forEach(p => {
      const { x, y } = toC(p.x, p.y);
      ctx.fillStyle = C.frost;
      ctx.beginPath(); ctx.arc(x, y, 5, 0, Math.PI * 2); ctx.fill();
    });

    // Fitted function
    try {
      const predict = polyFit(noisyData, degree);
      const col = degree <= 2 ? C.coral : degree <= 6 ? C.teal : C.violet;
      ctx.strokeStyle = col;
      ctx.lineWidth = 2.5;
      ctx.shadowColor = col;
      ctx.shadowBlur = 6;
      ctx.beginPath();
      let first = true;
      for (let xi = xMin; xi <= xMax; xi += 0.05) {
        const yi = predict(xi);
        if (yi < yMin - 0.5 || yi > yMax + 0.5) { first = true; continue; }
        const { x, y } = toC(xi, yi);
        if (first) { ctx.moveTo(x, y); first = false; }
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
      ctx.shadowBlur = 0;

      // Train error
      const err = Math.sqrt(noisyData.reduce((s, p) => s + (predict(p.x) - p.y) ** 2, 0) / noisyData.length);
      document.getElementById('bv-train-err').textContent = err.toFixed(4);
    } catch (e) {}

    const status = degree <= 2 ? 'Underfitting' : degree <= 5 ? 'Good Fit ✓' : 'Overfitting';
    const statusColor = degree <= 2 ? C.coral : degree <= 5 ? C.teal : C.violet;
    document.getElementById('bv-status').textContent = status;
    document.getElementById('bv-status').style.color = statusColor;

    // Label
    const col = degree <= 2 ? C.coral : degree <= 5 ? C.teal : C.violet;
    ctx.fillStyle = col;
    ctx.font = 'bold 13px Space Grotesk';
    ctx.fillText(`Degree ${degree} polynomial — ${status}`, pad + 5, H - pad + 16);
  }

  document.getElementById('bv-deg').addEventListener('input', function() {
    degree = parseInt(this.value);
    document.getElementById('bv-deg-val').textContent = degree;
    document.getElementById('bv-s-deg').textContent = degree;
    draw();
  });

  draw();
}

// ═══════════════════════════════════════════════════════
// 10. HERO NEURAL NETWORK ANIMATION
// ═══════════════════════════════════════════════════════
function initHeroNetwork(canvasId) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  let t = 0;

  const layers = [3, 5, 5, 4, 2];
  const neurons = [];

  layers.forEach((n, li) => {
    const xPad = 50;
    const x = xPad + (li / (layers.length - 1)) * (W - 2 * xPad);
    for (let ni = 0; ni < n; ni++) {
      const y = H / 2 + ((ni - (n - 1) / 2)) * (H / (Math.max(...layers) + 1));
      neurons.push({ x, y, li, ni, phase: Math.random() * Math.PI * 2 });
    }
  });

  const getNeurons = li => neurons.filter(n => n.li === li);

  function draw() {
    ctx.fillStyle = '#06060F';
    ctx.fillRect(0, 0, W, H);

    // Connections
    for (let li = 0; li < layers.length - 1; li++) {
      const from = getNeurons(li);
      const to = getNeurons(li + 1);
      from.forEach(f => {
        to.forEach(t => {
          const act = 0.5 + 0.5 * Math.sin(t * 0.5 + f.phase);
          ctx.strokeStyle = `rgba(0,212,170,${act * 0.25})`;
          ctx.lineWidth = act;
          ctx.beginPath();
          ctx.moveTo(f.x, f.y);
          ctx.lineTo(t.x, t.y);
          ctx.stroke();
        });
      });
    }

    // Neurons
    neurons.forEach(n => {
      const act = 0.5 + 0.5 * Math.sin(t * 0.8 + n.phase);
      const col = n.li < 2 ? C.teal : n.li < layers.length - 1 ? C.violet : C.coral;
      ctx.fillStyle = `rgba(${col === C.teal ? '0,212,170' : col === C.violet ? '157,78,221' : '255,107,157'},${0.2 + act * 0.6})`;
      ctx.strokeStyle = col;
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.arc(n.x, n.y, 8 + act * 4, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    });

    t += 0.02;
    requestAnimationFrame(draw);
  }

  draw();
}

// ═══════════════════════════════════════════════════════
// PLACEHOLDER DEMOS (visually nice, info-rich)
// ═══════════════════════════════════════════════════════
function makePlaceholder(container, title, icon, info) {
  container.innerHTML = `
  <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:3rem;gap:1rem;min-height:300px">
    <div style="font-size:3rem">${icon}</div>
    <h3 style="color:var(--text-1);font-size:1.1rem">${title}</h3>
    <p style="color:var(--text-2);font-size:0.88rem;text-align:center;max-width:400px;line-height:1.6">${info}</p>
  </div>`;
}

function initStatisticsDemo(c) { initDistributionDemo(c); }
function initLinearAlgebraDemo(c) {
  makePlaceholder(c, 'Vector & Matrix Visualizer',
    '⊕',
    'Visualize vector addition, dot products, and matrix transformations. Drag vectors to see how operations change geometrically. Key insight: neural network weights ARE matrices!');
}
function initDerivativeDemo(c) { initGradientDescentDemo(c); }
function initMLTypesDemo(c) {
  c.innerHTML = `
  <div style="padding:1.5rem;display:grid;grid-template-columns:repeat(3,1fr);gap:1rem">
    ${[
      { type:'Supervised', icon:'👨‍🏫', ex:'Image classification\nLinear regression\nSpam detection', color: C.teal },
      { type:'Unsupervised', icon:'🔍', ex:'K-means clustering\nPCA\nAnomaly detection', color: C.violet },
      { type:'Reinforcement', icon:'🎮', ex:'Game playing AI\nRobotics\nRecommendations', color: C.coral }
    ].map(t => `
      <div style="background:var(--bg-2);border:1px solid ${t.color}30;border-radius:12px;padding:1.25rem;text-align:center">
        <div style="font-size:2.5rem;margin-bottom:0.5rem">${t.icon}</div>
        <div style="color:${t.color};font-weight:700;margin-bottom:0.75rem">${t.type}</div>
        <div style="color:var(--text-3);font-size:0.8rem;line-height:1.8;white-space:pre-line">${t.ex}</div>
      </div>
    `).join('')}
  </div>`;
}
function initLogisticDemo(c) {
  makePlaceholder(c, 'Logistic Regression Decision Boundary',
    '📐',
    'Adjust the decision threshold and see how the boundary between classes shifts. The sigmoid function maps any value to [0,1], perfect for probability output.');
}
function initDecisionTreeDemo(c) { initBiasVarianceDemo(c); }
function initROCDemo(c) {
  makePlaceholder(c, 'ROC Curve Explorer',
    '📈',
    'The ROC curve shows True Positive Rate vs False Positive Rate at every threshold. A perfect classifier hugs the top-left corner (AUC=1.0). Random guessing = diagonal line (AUC=0.5).');
}
function initCrossValDemo(c) {
  c.innerHTML = `
  <div style="padding:1.5rem">
    <p style="color:var(--text-2);margin-bottom:1rem;font-size:0.9rem">5-Fold Cross-Validation splits data into 5 equal folds. Each fold takes a turn as the test set.</p>
    <div style="display:flex;flex-direction:column;gap:0.5rem">
      ${Array.from({length:5},(_,i) =>
        `<div style="display:flex;gap:0.4rem;align-items:center">
          <span style="width:60px;font-size:0.78rem;color:var(--text-3)">Fold ${i+1}</span>
          ${Array.from({length:5},(_,j) =>
            `<div style="flex:1;height:36px;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:0.75rem;font-weight:600;
            background:${i===j?'rgba(255,107,157,0.2)':'rgba(0,212,170,0.12)'};
            border:1px solid ${i===j?'var(--coral)':'var(--teal)'}40;
            color:${i===j?'var(--coral)':'var(--teal)'}">
              ${i===j?'TEST':'Train'}
            </div>`).join('')}
        </div>`).join('')}
    </div>
    <p style="color:var(--text-3);font-size:0.8rem;margin-top:1rem">Average the 5 test scores for a reliable estimate of true model performance.</p>
  </div>`;
}
function initPerceptronDemo(c) { initNeuralNetDemo(c); }
function initCNNDemo(c) {
  makePlaceholder(c, 'CNN Architecture Visualizer',
    '🔭',
    'A convolutional layer slides a filter across the image. Each filter detects one pattern (edges, curves, etc.). Deep CNNs stack many such layers, building from simple to complex features.');
}
function initRegularizationDemo(c) { initBiasVarianceDemo(c); }
function initAttentionDemo(c) {
  const words = ['The', 'bank', 'by', 'the', 'river', 'flooded'];
  c.innerHTML = `
  <div style="padding:1.5rem">
    <p style="color:var(--text-2);margin-bottom:1rem;font-size:0.88rem">Self-Attention: each word attends to all other words. Hover to see attention weights.</p>
    <div style="display:grid;grid-template-columns:repeat(${words.length},1fr);gap:0.4rem;margin-bottom:1rem">
      ${words.map((w,i) => `
        <div style="background:var(--bg-3);border:1px solid var(--border);border-radius:8px;padding:0.5rem;text-align:center;cursor:pointer;font-size:0.85rem;font-weight:600;color:var(--violet)"
          onmouseenter="this.parentElement.querySelectorAll('.attn-bar').forEach((b,j)=>b.style.opacity=${JSON.stringify(String((1/(Math.abs(i-j)+1)).toFixed(1)))})"
          onmouseleave="this.parentElement.querySelectorAll('.attn-bar').forEach(b=>b.style.opacity='0.3')">
          ${w}
        </div>
      `).join('')}
    </div>
    <div style="display:grid;grid-template-columns:repeat(${words.length},1fr);gap:0.4rem">
      ${words.map((_,j) => `
        <div class="attn-bar" style="background:var(--violet);height:8px;border-radius:4px;opacity:0.3;transition:opacity 0.2s"></div>
      `).join('')}
    </div>
    <p style="color:var(--text-3);font-size:0.78rem;margin-top:1rem">Hover over a word to see which words it attends to most strongly.</p>
  </div>`;
}
function initLLMDemo(c) {
  const tokens = ['Machine', '▁learn', 'ing', '▁is', '▁the', '▁study', '▁of'];
  c.innerHTML = `
  <div style="padding:1.5rem;display:flex;flex-direction:column;gap:1rem">
    <p style="color:var(--text-2);font-size:0.88rem">LLMs predict the <strong style="color:var(--teal)">next token</strong> given all previous tokens. Text is split into tokens (subword pieces).</p>
    <div style="display:flex;gap:0.4rem;flex-wrap:wrap;align-items:center">
      ${tokens.map((t,i) => `<span style="background:${['var(--teal-dim)','var(--violet-dim)','var(--coral-dim)','var(--amber-dim)'][i%4]};
        border:1px solid ${['var(--teal)','var(--violet)','var(--coral)','var(--amber)'][i%4]};
        color:${['var(--teal)','var(--violet)','var(--coral)','var(--amber)'][i%4]};
        padding:0.3rem 0.6rem;border-radius:6px;font-family:monospace;font-size:0.9rem;font-weight:600">${t}</span>`).join('')}
      <span style="background:var(--lime-dim);border:2px solid var(--lime);color:var(--lime);padding:0.3rem 0.6rem;border-radius:6px;font-family:monospace;font-size:0.9rem;font-weight:700;animation:pulse 1s infinite">?</span>
    </div>
    <p style="color:var(--text-3);font-size:0.8rem">Notice: "learning" = 2 tokens (learn + ing). GPT-4 has ~100K tokens in its vocabulary. The model predicts probability distributions over all possible next tokens.</p>
  </div>`;
}
function initEmbeddingDemo(c) {
  makePlaceholder(c, 'Word Embedding Space',
    '🌐',
    'Embeddings place similar concepts close together in high-dimensional space. "King" - "Man" + "Woman" ≈ "Queen". We project 300D+ vectors down to 2D for visualization.');
}
function initRLDemo(c) {
  makePlaceholder(c, 'Reinforcement Learning Agent',
    '🎮',
    'The agent observes state → takes action → receives reward → updates policy. Q-learning stores the expected future reward Q(s,a) for each state-action pair and improves with experience.');
}
function initNumPyDemo(c) {
  c.innerHTML = `
  <div style="padding:1.5rem;display:flex;flex-direction:column;gap:1rem">
    <p style="color:var(--text-2);font-size:0.88rem">NumPy arrays vs Python lists — speed comparison:</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem">
      <div style="background:var(--coral-dim);border:1px solid var(--coral);border-radius:10px;padding:1rem">
        <div style="color:var(--coral);font-weight:700;margin-bottom:0.5rem">🐢 Python List</div>
        <code style="font-size:0.8rem;color:var(--text-2)">for x in lst: x**2<br/><br/>10M items: ~1200ms</code>
      </div>
      <div style="background:var(--teal-dim);border:1px solid var(--teal);border-radius:10px;padding:1rem">
        <div style="color:var(--teal);font-weight:700;margin-bottom:0.5rem">⚡ NumPy Array</div>
        <code style="font-size:0.8rem;color:var(--text-2)">arr ** 2<br/><br/>10M items: ~12ms</code>
      </div>
    </div>
    <p style="color:var(--text-3);font-size:0.8rem">NumPy operates on contiguous C arrays. Broadcasting avoids explicit loops. 100x speedup is typical — crucial for ML where we process millions of numbers.</p>
  </div>`;
}
function initPandasDemo(c) {
  c.innerHTML = `
  <div style="padding:1.5rem">
    <p style="color:var(--text-2);font-size:0.88rem;margin-bottom:1rem">A Pandas DataFrame — like a smart Excel spreadsheet:</p>
    <div style="overflow-x:auto">
      <table style="width:100%;border-collapse:collapse;font-size:0.82rem;font-family:monospace">
        <thead>
          <tr style="background:var(--bg-3)">
            <th style="padding:0.5rem 0.75rem;color:var(--violet);border:1px solid var(--border)">age</th>
            <th style="padding:0.5rem 0.75rem;color:var(--violet);border:1px solid var(--border)">salary</th>
            <th style="padding:0.5rem 0.75rem;color:var(--violet);border:1px solid var(--border)">dept</th>
            <th style="padding:0.5rem 0.75rem;color:var(--violet);border:1px solid var(--border)">senior</th>
          </tr>
        </thead>
        <tbody>
          ${[[25,50000,'Eng',false],[30,75000,'Sales',true],[35,95000,'Eng',true],[28,60000,'HR',false]].map(r =>
            `<tr style="border:1px solid var(--border-2)">
              ${r.map((v,i) => `<td style="padding:0.4rem 0.75rem;color:${i===3?(v?'var(--teal)':'var(--coral)'):'var(--text-2)'};border:1px solid var(--border-2)">${v.toString()}</td>`).join('')}
            </tr>`).join('')}
        </tbody>
      </table>
    </div>
    <p style="color:var(--text-3);font-size:0.78rem;margin-top:0.75rem">df.describe() · df.groupby() · df.merge() — Pandas has ~200 methods for data manipulation.</p>
  </div>`;
}
function initChartDemo(c) { initDistributionDemo(c); }
function initPipelineDemo(c) {
  const steps = [
    { name: 'Raw Data', icon: '📊', color: C.text3 },
    { name: 'Imputer', icon: '🔧', color: C.amber },
    { name: 'Scaler', icon: '⚖️', color: C.teal },
    { name: 'Model', icon: '🧠', color: C.violet },
    { name: 'Predictions', icon: '✓', color: C.coral }
  ];
  c.innerHTML = `
  <div style="padding:2rem;display:flex;align-items:center;gap:0.5rem;flex-wrap:wrap;justify-content:center">
    ${steps.map((s,i) => `
      <div style="display:flex;flex-direction:column;align-items:center;gap:0.4rem">
        <div style="width:80px;height:80px;border:2px solid ${s.color};border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:${s.color}15">
          <div style="font-size:1.8rem">${s.icon}</div>
          <div style="font-size:0.7rem;color:${s.color};font-weight:600">${s.name}</div>
        </div>
      </div>
      ${i < steps.length-1 ? `<span style="color:var(--text-3);font-size:1.5rem">→</span>` : ''}
    `).join('')}
  </div>
  <p style="color:var(--text-3);font-size:0.8rem;text-align:center;padding-bottom:1rem">Pipeline prevents data leakage — preprocessing is only fit on training data, then applied to test data.</p>`;
}
function initDeploymentDemo(c) {
  makePlaceholder(c, 'ML Model as REST API',
    '🚀',
    'After training, serialize with joblib.dump(). Serve predictions via Flask/FastAPI. Package with Docker. Deploy to cloud (Render, AWS, GCP). Monitor for drift — production is where it counts!');
}
