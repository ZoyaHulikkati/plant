/**
 * app.js
 * -------
 * Frontend JavaScript for the Plant Disease Detection application.
 *
 * Responsibilities:
 *   - Dark / Light mode toggle with localStorage persistence
 *   - Tab navigation (Upload ↔ Dashboard)
 *   - Drag-and-drop file upload with validation
 *   - Image preview on file select
 *   - Fetch POST /predict and render results
 *   - Fetch GET /dashboard/stats and render Chart.js charts
 *   - Toast notifications
 *   - Animated confidence progress bar
 */

'use strict';

/* ═══════════════════════════════════════════════════════════════════════════════
   1. THEME (Dark / Light Mode)
═══════════════════════════════════════════════════════════════════════════════ */

const THEME_KEY = 'plant-app-theme';

function getStoredTheme() {
  return localStorage.getItem(THEME_KEY) || 'light';
}

function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  const btn = document.getElementById('themeToggle');
  if (btn) {
    btn.textContent = theme === 'dark' ? '☀️' : '🌙';
    btn.title = theme === 'dark' ? 'Switch to Light Mode' : 'Switch to Dark Mode';
  }
}

function toggleTheme() {
  const current = document.documentElement.getAttribute('data-theme') || 'light';
  const next = current === 'dark' ? 'light' : 'dark';
  localStorage.setItem(THEME_KEY, next);
  applyTheme(next);
  updateChartTheme(); // re-draw charts with new theme colours
}

/* ═══════════════════════════════════════════════════════════════════════════════
   2. TAB NAVIGATION
═══════════════════════════════════════════════════════════════════════════════ */

function switchTab(tabName) {
  // Update tab buttons
  document.querySelectorAll('.nav-tab').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.tab === tabName);
  });

  // Show/hide sections
  document.getElementById('uploadSection').classList.toggle('hidden',    tabName !== 'upload');
  document.getElementById('dashboardSection').classList.toggle('hidden', tabName !== 'dashboard');
  document.getElementById('dashboardSection').classList.toggle('visible', tabName === 'dashboard');

  if (tabName === 'dashboard') {
    loadDashboard();
  }
}

/* ═══════════════════════════════════════════════════════════════════════════════
   3. DRAG-AND-DROP & FILE SELECTION
═══════════════════════════════════════════════════════════════════════════════ */

let selectedFile = null;

function initDropZone() {
  const dropZone  = document.getElementById('dropZone');
  const fileInput = document.getElementById('fileInput');

  // Click on drop zone → open file picker
  dropZone.addEventListener('click', () => fileInput.click());

  // File input change
  fileInput.addEventListener('change', (e) => {
    if (e.target.files && e.target.files[0]) {
      handleFileSelect(e.target.files[0]);
    }
  });

  // Drag events
  dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
  });

  dropZone.addEventListener('dragleave', (e) => {
    if (!dropZone.contains(e.relatedTarget)) {
      dropZone.classList.remove('drag-over');
    }
  });

  dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    const file = e.dataTransfer.files[0];
    if (file) handleFileSelect(file);
  });
}

function handleFileSelect(file) {
  // Validate type
  const allowed = ['image/jpeg', 'image/jpg', 'image/png'];
  if (!allowed.includes(file.type)) {
    showToast('❌ Only JPG, JPEG, and PNG images are supported.', 'error');
    return;
  }

  // Validate size (10 MB)
  if (file.size > 10 * 1024 * 1024) {
    showToast('❌ File is too large. Maximum size is 10 MB.', 'error');
    return;
  }

  selectedFile = file;
  showPreview(file);
  hideResult();   // Clear previous result
}

function showPreview(file) {
  const reader = new FileReader();
  reader.onload = (e) => {
    // Show preview card
    const previewCard = document.getElementById('previewCard');
    const previewImg  = document.getElementById('previewImg');
    const previewName = document.getElementById('previewName');
    const previewSize = document.getElementById('previewSize');
    const previewType = document.getElementById('previewType');

    previewImg.src = e.target.result;
    previewName.textContent = file.name;
    previewSize.textContent = formatFileSize(file.size);
    previewType.textContent = file.type.split('/')[1].toUpperCase();

    previewCard.classList.add('visible');

    // Enable analyze button
    document.getElementById('analyzeBtn').disabled = false;
  };
  reader.readAsDataURL(file);
}

function formatFileSize(bytes) {
  if (bytes < 1024) return bytes + ' B';
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
  return (bytes / (1024 * 1024)).toFixed(2) + ' MB';
}

/* ═══════════════════════════════════════════════════════════════════════════════
   4. PREDICTION — POST /predict
═══════════════════════════════════════════════════════════════════════════════ */

async function analyzeImage() {
  if (!selectedFile) {
    showToast('⚠️ Please select an image first.', 'error');
    return;
  }

  showLoading(true);

  try {
    const formData = new FormData();
    formData.append('file', selectedFile);

    const response = await fetch('/predict', {
      method: 'POST',
      body: formData,
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Prediction failed. Please try again.');
    }

    showLoading(false);
    renderResult(data);
    showToast('✅ Analysis complete!', 'success');

  } catch (err) {
    showLoading(false);
    showToast(`❌ ${err.message}`, 'error');
    console.error('Prediction error:', err);
  }
}

/* ═══════════════════════════════════════════════════════════════════════════════
   5. RENDER RESULT CARD
═══════════════════════════════════════════════════════════════════════════════ */

function renderResult(data) {
  const section = document.getElementById('resultSection');

  const isHealthy = data.is_healthy;
  const statusClass = isHealthy ? 'healthy' : 'diseased';
  const statusLabel = isHealthy ? '✅ Healthy Plant' : '⚠️ Disease Detected';
  const icon = isHealthy ? '🌿' : '🔬';

  // Severity color class
  const sevMap = {
    'None': 'sev-none',
    'Low': 'sev-low',
    'Medium': 'sev-medium',
    'High': 'sev-high',
  };
  const sevClass = sevMap[data.severity] || 'sev-medium';

  // Build remedies HTML
  const remediesHtml = (data.remedies || []).map(r => `
    <li class="remedy-item">
      <span class="remedy-dot"></span>
      <span>${r}</span>
    </li>
  `).join('');

  // Build top-3 HTML
  const top3Html = (data.top3 || []).map((item, i) => `
    <li class="top3-item">
      <span class="top3-rank">${i + 1}</span>
      <span class="top3-name">
        ${escHtml(item.display)}
        <div class="top3-plant">${escHtml(item.plant || '')}</div>
      </span>
      <span class="top3-conf">${item.confidence}%</span>
    </li>
  `).join('');

  section.innerHTML = `
    <div class="result-card" id="resultCard">
      <div class="result-header">
        <div class="result-icon-wrap ${statusClass}">${icon}</div>
        <div class="result-title-group">
          <span class="result-status-badge ${statusClass}">
            ${statusLabel}
          </span>
          <div class="result-disease-name">${escHtml(data.display_name)}</div>
          <div class="result-plant-name">
            🌱 ${escHtml(data.plant_name)}
            &nbsp;·&nbsp;
            <span class="severity-badge ${sevClass}">
              ${data.severity} Severity
            </span>
          </div>
        </div>
      </div>

      <!-- Confidence Bar -->
      <div class="confidence-section">
        <div class="confidence-header">
          <span class="confidence-label">🎯 Model Confidence</span>
          <span class="confidence-value" id="confValue">0%</span>
        </div>
        <div class="confidence-bar-bg">
          <div class="confidence-bar-fill" id="confBar" style="width:0%"></div>
        </div>
      </div>

      <!-- Description + Remedies -->
      <div class="result-body">
        <div class="info-block">
          <div class="info-block-title">📋 Description</div>
          <p>${escHtml(data.description)}</p>
        </div>
        <div class="info-block">
          <div class="info-block-title">💊 Recommended Remedies</div>
          <ul class="remedies-list">${remediesHtml}</ul>
        </div>
      </div>

      <!-- Top-3 -->
      <div class="top3-section">
        <div class="top3-title">📊 Top Predictions</div>
        <ul class="top3-list">${top3Html}</ul>
      </div>
    </div>
  `;

  section.classList.add('visible');

  // Animate confidence bar after render
  requestAnimationFrame(() => {
    setTimeout(() => {
      const conf = parseFloat(data.confidence) || 0;
      document.getElementById('confBar').style.width = conf + '%';
      animateNumber('confValue', 0, conf, 1200, '%');
    }, 100);
  });

  // Scroll into view smoothly
  section.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function hideResult() {
  const section = document.getElementById('resultSection');
  section.classList.remove('visible');
  section.innerHTML = '';
}

/* ═══════════════════════════════════════════════════════════════════════════════
   6. DASHBOARD — GET /dashboard/stats
═══════════════════════════════════════════════════════════════════════════════ */

// Chart.js instances (kept for theme updates)
let barChart   = null;
let doughChart = null;

async function loadDashboard() {
  try {
    const res  = await fetch('/dashboard/stats');
    const data = await res.json();
    renderDashboard(data);
  } catch (e) {
    console.error('Dashboard load error:', e);
    showToast('❌ Failed to load dashboard.', 'error');
  }
}

function renderDashboard(data) {
  // ── Stats Cards ──────────────────────────────────────────────────────────────
  setEl('statTotal',    data.total_predictions ?? 0);
  setEl('statHealthy',  data.healthy_count      ?? 0);
  setEl('statDiseased', data.diseased_count     ?? 0);
  const accuracy = data.total_predictions > 0
    ? ((data.healthy_count / data.total_predictions) * 100).toFixed(1)
    : '—';
  setEl('statHealthRate', accuracy === '—' ? '—' : accuracy + '%');

  // ── Disease Frequency Bar Chart ──────────────────────────────────────────────
  const freqData    = data.disease_frequency   || [];
  const plantData   = data.plant_distribution  || [];

  renderBarChart(freqData);
  renderDoughnutChart(plantData);
  renderRecentTable(data.recent || []);
}

function getChartColors() {
  const dark = document.documentElement.getAttribute('data-theme') === 'dark';
  return {
    text:   dark ? '#94a3b8' : '#64748b',
    grid:   dark ? 'rgba(255,255,255,0.06)' : 'rgba(0,0,0,0.06)',
    bg:     dark ? '#111827' : '#ffffff',
    accent: ['#4ade80','#22c55e','#16a34a','#0ea5e9','#6366f1','#f59e0b','#ef4444','#8b5cf6','#06b6d4','#84cc16'],
  };
}

function renderBarChart(freqData) {
  const ctx = document.getElementById('barChart');
  if (!ctx) return;

  const c = getChartColors();
  const labels = freqData.map(d => d.disease);
  const counts = freqData.map(d => d.count);

  if (barChart) barChart.destroy();

  barChart = new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label: 'Detections',
        data: counts,
        backgroundColor: labels.map((_, i) => c.accent[i % c.accent.length] + 'cc'),
        borderColor:     labels.map((_, i) => c.accent[i % c.accent.length]),
        borderWidth: 1.5,
        borderRadius: 6,
        borderSkipped: false,
      }],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: ctx => ` ${ctx.parsed.y} detection${ctx.parsed.y !== 1 ? 's' : ''}`,
          },
        },
      },
      scales: {
        x: {
          ticks: { color: c.text, font: { size: 10 }, maxRotation: 40 },
          grid:  { color: c.grid },
        },
        y: {
          beginAtZero: true,
          ticks: { color: c.text, stepSize: 1 },
          grid:  { color: c.grid },
        },
      },
    },
  });
}

function renderDoughnutChart(plantData) {
  const ctx = document.getElementById('doughnutChart');
  if (!ctx) return;

  const c = getChartColors();
  const labels = plantData.map(d => d.plant_name || 'Unknown');
  const counts = plantData.map(d => d.count);

  if (doughChart) doughChart.destroy();

  if (counts.length === 0) {
    // Nothing to show
    doughChart = null;
    return;
  }

  doughChart = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels,
      datasets: [{
        data: counts,
        backgroundColor: c.accent.map(a => a + 'cc'),
        borderColor:     c.bg,
        borderWidth: 3,
        hoverOffset: 8,
      }],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '62%',
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            color: c.text,
            font: { size: 11 },
            padding: 12,
            usePointStyle: true,
            pointStyleWidth: 10,
          },
        },
      },
    },
  });
}

function renderRecentTable(recent) {
  const tbody = document.getElementById('recentTableBody');
  if (!tbody) return;

  if (recent.length === 0) {
    tbody.innerHTML = `
      <tr>
        <td colspan="5" style="text-align:center; padding:2rem; color:var(--text-muted);">
          No predictions yet. Upload an image to get started!
        </td>
      </tr>`;
    return;
  }

  tbody.innerHTML = recent.map(row => {
    const isHealthy = row.is_healthy === 1 || row.is_healthy === true;
    const sevMap = { None:'sev-none', Low:'sev-low', Medium:'sev-medium', High:'sev-high' };
    const sevClass = sevMap[row.severity] || '';
    const date = new Date(row.timestamp).toLocaleString();
    return `
      <tr>
        <td><span class="health-dot ${isHealthy ? 'healthy' : 'diseased'}"></span></td>
        <td>${escHtml(row.plant_name || '—')}</td>
        <td>${escHtml(row.display_name)}</td>
        <td><span class="severity-badge ${sevClass}" style="font-size:0.75rem">${row.severity}</span></td>
        <td><strong style="color:var(--accent-1)">${row.confidence}%</strong></td>
        <td style="font-size:0.78rem; color:var(--text-muted)">${date}</td>
      </tr>`;
  }).join('');
}

function updateChartTheme() {
  if (barChart || doughChart) {
    loadDashboard();  // Reload with new colours
  }
}

/* ═══════════════════════════════════════════════════════════════════════════════
   7. LOADING OVERLAY
═══════════════════════════════════════════════════════════════════════════════ */

function showLoading(visible) {
  const overlay = document.getElementById('loadingOverlay');
  overlay.classList.toggle('visible', visible);
  document.getElementById('analyzeBtn').disabled = visible;
}

/* ═══════════════════════════════════════════════════════════════════════════════
   8. TOAST NOTIFICATIONS
═══════════════════════════════════════════════════════════════════════════════ */

function showToast(message, type = 'success') {
  const container = document.getElementById('toastContainer');
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.textContent = message;
  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(40px)';
    toast.style.transition = '0.3s ease';
    setTimeout(() => toast.remove(), 320);
  }, 3500);
}

/* ═══════════════════════════════════════════════════════════════════════════════
   9. HELPERS
═══════════════════════════════════════════════════════════════════════════════ */

function escHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function setEl(id, value) {
  const el = document.getElementById(id);
  if (el) el.textContent = value;
}

/**
 * Animate a number counter from `from` to `to` over `duration` ms.
 * @param {string}  elId     - Element ID
 * @param {number}  from     - Start value
 * @param {number}  to       - End value
 * @param {number}  duration - Animation duration in ms
 * @param {string}  suffix   - Suffix appended to number (e.g. '%')
 */
function animateNumber(elId, from, to, duration, suffix = '') {
  const el = document.getElementById(elId);
  if (!el) return;
  const start   = performance.now();
  const range   = to - from;

  function step(now) {
    const elapsed = now - start;
    const progress = Math.min(elapsed / duration, 1);
    // Ease-out cubic
    const eased = 1 - Math.pow(1 - progress, 3);
    el.textContent = (from + range * eased).toFixed(1) + suffix;
    if (progress < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

/* ═══════════════════════════════════════════════════════════════════════════════
   10. INIT
═══════════════════════════════════════════════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', () => {
  // Apply stored theme
  applyTheme(getStoredTheme());

  // Theme toggle button
  document.getElementById('themeToggle')
    .addEventListener('click', toggleTheme);

  // Tab navigation
  document.querySelectorAll('.nav-tab').forEach(btn => {
    btn.addEventListener('click', () => switchTab(btn.dataset.tab));
  });

  // Drop zone init
  initDropZone();

  // Upload browse button
  document.getElementById('browseBtn')
    .addEventListener('click', () => document.getElementById('fileInput').click());

  // Analyze button
  document.getElementById('analyzeBtn')
    .addEventListener('click', analyzeImage);

  // Clear / reset
  document.getElementById('clearBtn')?.addEventListener('click', () => {
    selectedFile = null;
    document.getElementById('previewCard').classList.remove('visible');
    document.getElementById('fileInput').value = '';
    document.getElementById('analyzeBtn').disabled = true;
    hideResult();
  });

  // Show upload tab by default
  switchTab('upload');

  // Check API health on load (silent)
  fetch('/health')
    .then(r => r.json())
    .then(d => console.log('[API Health]', d.message))
    .catch(e => console.warn('[API Health] Server not responding:', e));
});
