/* ═══════════════════════════════════════════════════════════
   DataEDU — Main JavaScript
   Progress tracking, navigation, utilities
═══════════════════════════════════════════════════════════ */

const CURRICULUM_IDS = [
  'math-stats', 'ml-fundamentals', 'model-evaluation',
  'neural-networks', 'deep-learning-ai', 'python-ml-tools'
];

const LESSON_MAP = {
  'math-stats': ['probability', 'distributions', 'descriptive-stats', 'linear-algebra', 'calculus'],
  'ml-fundamentals': ['intro-ml', 'linear-regression', 'logistic-regression', 'decision-trees', 'kmeans'],
  'model-evaluation': ['train-test-split', 'confusion-matrix', 'cross-validation', 'roc-auc', 'bias-variance'],
  'neural-networks': ['perceptron', 'activation-functions', 'neural-net-arch', 'backpropagation', 'cnn-intro'],
  'deep-learning-ai': ['regularization', 'transformers', 'llm-basics', 'embeddings', 'rl-intro'],
  'python-ml-tools': ['numpy', 'pandas', 'matplotlib', 'sklearn-pipeline', 'model-deployment']
};

/* ── Progress Utilities ─────────────────────────────── */
function getTotalLessons() {
  return Object.values(LESSON_MAP).reduce((sum, arr) => sum + arr.length, 0);
}

function getCompletedLessons() {
  let count = 0;
  CURRICULUM_IDS.forEach(catId => {
    (LESSON_MAP[catId] || []).forEach(lessonId => {
      if (localStorage.getItem(`lesson-done-${catId}/${lessonId}`)) count++;
    });
  });
  return count;
}

function getCategoryProgress(catId) {
  const lessons = LESSON_MAP[catId] || [];
  let done = 0;
  lessons.forEach(lid => {
    if (localStorage.getItem(`lesson-done-${catId}/${lid}`)) done++;
  });
  return { done, total: lessons.length, pct: lessons.length ? Math.round((done / lessons.length) * 100) : 0 };
}

function updateNavProgress() {
  const total = getTotalLessons();
  const done = getCompletedLessons();
  const pct = total ? Math.round((done / total) * 100) : 0;

  const fill = document.getElementById('nav-progress-fill');
  const pctEl = document.getElementById('nav-progress-pct');
  if (fill) fill.style.width = pct + '%';
  if (pctEl) pctEl.textContent = pct + '%';
}

function updateHomeProgressCards() {
  CURRICULUM_IDS.forEach(catId => {
    const { pct } = getCategoryProgress(catId);
    const fill = document.getElementById(`bar-${catId}`);
    const pctEl = document.getElementById(`pct-${catId}`);
    if (fill) {
      setTimeout(() => { fill.style.width = pct + '%'; }, 200);
    }
    if (pctEl) pctEl.textContent = pct + '%';
  });
}

/* ── Smooth Scroll for Hero CTA ─────────────────────── */
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const target = document.querySelector(a.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });
}

/* ── Navbar scroll effect ────────────────────────────── */
function initNavbarScroll() {
  const nav = document.querySelector('.navbar');
  if (!nav) return;
  window.addEventListener('scroll', () => {
    if (window.scrollY > 20) {
      nav.style.background = 'rgba(6, 6, 15, 0.92)';
    } else {
      nav.style.background = 'rgba(6, 6, 15, 0.75)';
    }
  }, { passive: true });
}

/* ── Animate elements on scroll ─────────────────────── */
function initScrollAnimations() {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1 });

  document.querySelectorAll('.subject-card, .feature-card, .lesson-card').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
    observer.observe(el);
  });
}

/* ── Keyboard shortcuts ──────────────────────────────── */
function initKeyboardShortcuts() {
  document.addEventListener('keydown', e => {
    // Alt+H = Home
    if (e.altKey && e.key === 'h') { window.location.href = '/'; }
  });
}

/* ── Initialize ──────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  updateNavProgress();
  updateHomeProgressCards();
  initSmoothScroll();
  initNavbarScroll();
  initScrollAnimations();
  initKeyboardShortcuts();
});
