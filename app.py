import os
from flask import Flask, redirect, render_template_string

app = Flask(__name__)

HTML = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>DeepGuard — AI Video Reporting Tool</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #050810;
      --surface: #0d1525;
      --surface2: #111c30;
      --border: rgba(99,179,237,0.15);
      --accent: #3b82f6;
      --accent2: #06b6d4;
      --danger: #ef4444;
      --success: #22c55e;
      --warn: #f59e0b;
      --text: #e2eaf8;
      --muted: rgba(226,234,248,0.55);
      --glow: 0 0 40px rgba(59,130,246,0.18);
    }

    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'Syne', sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      overflow-x: hidden;
    }

    /* Animated grid background */
    body::before {
      content: '';
      position: fixed;
      inset: 0;
      background-image:
        linear-gradient(rgba(59,130,246,0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(59,130,246,0.04) 1px, transparent 1px);
      background-size: 48px 48px;
      pointer-events: none;
      z-index: 0;
    }

    /* Radial glow orbs */
    body::after {
      content: '';
      position: fixed;
      top: -200px; left: -200px;
      width: 600px; height: 600px;
      background: radial-gradient(circle, rgba(59,130,246,0.12) 0%, transparent 70%);
      pointer-events: none;
      z-index: 0;
      animation: orb 12s ease-in-out infinite alternate;
    }

    @keyframes orb {
      from { transform: translate(0, 0); }
      to { transform: translate(200px, 150px); }
    }

    .page-wrapper {
      position: relative;
      z-index: 1;
      max-width: 860px;
      margin: 0 auto;
      padding: 40px 20px 60px;
    }

    /* ── HEADER ── */
    .header {
      text-align: center;
      margin-bottom: 40px;
      animation: fadeDown 0.6s ease both;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(59,130,246,0.12);
      border: 1px solid rgba(59,130,246,0.3);
      border-radius: 999px;
      padding: 6px 16px;
      font-size: 0.78rem;
      font-family: 'Space Mono', monospace;
      letter-spacing: 0.08em;
      color: var(--accent2);
      margin-bottom: 18px;
      text-transform: uppercase;
    }
    .badge::before {
      content: '';
      width: 7px; height: 7px;
      background: var(--accent2);
      border-radius: 50%;
      box-shadow: 0 0 8px var(--accent2);
      animation: pulse 2s infinite;
    }
    @keyframes pulse {
      0%,100% { opacity: 1; }
      50% { opacity: 0.3; }
    }

    h1 {
      font-size: clamp(2rem, 5vw, 3rem);
      font-weight: 800;
      letter-spacing: -0.03em;
      line-height: 1.1;
      background: linear-gradient(135deg, #e2eaf8 0%, #93c5fd 50%, #67e8f9 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      margin-bottom: 12px;
    }

    .subtitle {
      color: var(--muted);
      font-size: 1rem;
      max-width: 500px;
      margin: 0 auto;
      line-height: 1.6;
    }

    /* ── EMERGENCY BANNER ── */
    .emergency-banner {
      background: linear-gradient(135deg, rgba(239,68,68,0.15), rgba(239,68,68,0.06));
      border: 1px solid rgba(239,68,68,0.4);
      border-radius: 16px;
      padding: 18px 22px;
      margin-bottom: 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
      animation: fadeUp 0.6s 0.1s ease both;
    }

    .emergency-left {
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .emergency-icon {
      font-size: 1.8rem;
      animation: shake 2.5s ease infinite;
    }
    @keyframes shake {
      0%,90%,100% { transform: rotate(0); }
      92% { transform: rotate(-8deg); }
      96% { transform: rotate(8deg); }
    }

    .emergency-text strong {
      display: block;
      font-size: 1.05rem;
      font-weight: 700;
      color: #fca5a5;
      margin-bottom: 2px;
    }

    .emergency-text span {
      font-size: 0.85rem;
      color: var(--muted);
    }

    .call-btn {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--danger);
      color: white;
      border-radius: 12px;
      padding: 12px 22px;
      font-weight: 700;
      font-size: 1rem;
      text-decoration: none;
      transition: transform 0.15s, box-shadow 0.15s;
      box-shadow: 0 4px 20px rgba(239,68,68,0.35);
      white-space: nowrap;
    }
    .call-btn:hover { transform: translateY(-2px); box-shadow: 0 8px 28px rgba(239,68,68,0.5); }
    .call-btn:active { transform: scale(0.97); }

    /* ── CARDS ── */
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: 26px;
      margin-bottom: 22px;
      box-shadow: var(--glow);
      animation: fadeUp 0.6s ease both;
    }
    .card:nth-child(2) { animation-delay: 0.15s; }
    .card:nth-child(3) { animation-delay: 0.25s; }
    .card:nth-child(4) { animation-delay: 0.35s; }

    @keyframes fadeDown {
      from { opacity: 0; transform: translateY(-20px); }
      to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeUp {
      from { opacity: 0; transform: translateY(20px); }
      to   { opacity: 1; transform: translateY(0); }
    }

    .card-title {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 1.1rem;
      font-weight: 700;
      margin-bottom: 18px;
      color: var(--text);
    }
    .card-title .icon {
      width: 36px; height: 36px;
      background: rgba(59,130,246,0.12);
      border: 1px solid rgba(59,130,246,0.25);
      border-radius: 10px;
      display: grid;
      place-items: center;
      font-size: 1rem;
      flex-shrink: 0;
    }

    /* ── STEPS ── */
    .steps { display: grid; gap: 12px; }
    .step {
      display: flex;
      gap: 14px;
      align-items: flex-start;
      background: var(--surface2);
      border: 1px solid rgba(255,255,255,0.06);
      border-radius: 12px;
      padding: 14px 16px;
      transition: border-color 0.2s, transform 0.2s;
    }
    .step:hover { border-color: rgba(59,130,246,0.3); transform: translateX(4px); }
    .step-num {
      width: 26px; height: 26px;
      background: rgba(59,130,246,0.18);
      border: 1px solid rgba(59,130,246,0.35);
      border-radius: 8px;
      display: grid;
      place-items: center;
      font-family: 'Space Mono', monospace;
      font-size: 0.8rem;
      font-weight: 700;
      color: var(--accent2);
      flex-shrink: 0;
      margin-top: 1px;
    }
    .step-body strong { display: block; font-size: 0.95rem; margin-bottom: 3px; }
    .step-body p { font-size: 0.85rem; color: var(--muted); line-height: 1.5; }

    /* ── PLATFORM BUTTONS ── */
    .platform-row {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      margin-top: 16px;
    }
    .platform-btn {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
      border-radius: 10px;
      font-size: 0.88rem;
      font-weight: 600;
      text-decoration: none;
      background: var(--surface2);
      border: 1px solid rgba(255,255,255,0.10);
      color: var(--text);
      transition: all 0.2s;
    }
    .platform-btn:hover {
      background: rgba(59,130,246,0.12);
      border-color: rgba(59,130,246,0.35);
      transform: translateY(-2px);
    }

    /* ── SUSPICION METER ── */
    .meter-label {
      font-size: 0.9rem;
      color: var(--muted);
      margin-bottom: 12px;
      line-height: 1.5;
    }

    .slider-wrapper { position: relative; margin-bottom: 8px; }
    input[type="range"] {
      -webkit-appearance: none;
      appearance: none;
      width: 100%;
      height: 8px;
      border-radius: 999px;
      outline: none;
      cursor: pointer;
      background: linear-gradient(to right, var(--success) 0%, var(--warn) 50%, var(--danger) 100%);
    }
    input[type="range"]::-webkit-slider-thumb {
      -webkit-appearance: none;
      width: 22px; height: 22px;
      border-radius: 50%;
      background: white;
      box-shadow: 0 2px 12px rgba(0,0,0,0.4), 0 0 0 3px rgba(59,130,246,0.4);
      cursor: pointer;
      transition: box-shadow 0.2s;
    }
    input[type="range"]:hover::-webkit-slider-thumb {
      box-shadow: 0 2px 12px rgba(0,0,0,0.4), 0 0 0 5px rgba(59,130,246,0.5);
    }

    .slider-labels {
      display: flex;
      justify-content: space-between;
      font-size: 0.78rem;
      color: var(--muted);
      font-family: 'Space Mono', monospace;
      margin-bottom: 16px;
    }

    /* Score pill */
    .score-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 18px;
      border-radius: 999px;
      font-weight: 700;
      font-size: 0.9rem;
      font-family: 'Space Mono', monospace;
      transition: background 0.4s, border-color 0.4s, color 0.4s;
      margin-bottom: 16px;
    }
    .score-pill.low    { background: rgba(34,197,94,0.15);  border: 1px solid rgba(34,197,94,0.4);  color: #86efac; }
    .score-pill.medium { background: rgba(245,158,11,0.15); border: 1px solid rgba(245,158,11,0.4); color: #fcd34d; }
    .score-pill.high   { background: rgba(239,68,68,0.15);  border: 1px solid rgba(239,68,68,0.4);  color: #fca5a5; }

    /* Checklist */
    .checklist { display: grid; gap: 10px; margin-bottom: 18px; }
    .check-item {
      display: flex;
      align-items: center;
      gap: 12px;
      background: var(--surface2);
      border: 1px solid rgba(255,255,255,0.06);
      border-radius: 10px;
      padding: 12px 14px;
      cursor: pointer;
      transition: all 0.2s;
      user-select: none;
    }
    .check-item:hover { border-color: rgba(59,130,246,0.25); }
    .check-item.checked {
      background: rgba(59,130,246,0.08);
      border-color: rgba(59,130,246,0.35);
    }

    .check-box {
      width: 20px; height: 20px;
      border-radius: 6px;
      border: 2px solid rgba(255,255,255,0.2);
      display: grid;
      place-items: center;
      flex-shrink: 0;
      transition: all 0.2s;
      font-size: 0.75rem;
    }
    .check-item.checked .check-box {
      background: var(--accent);
      border-color: var(--accent);
    }

    .check-text { font-size: 0.9rem; line-height: 1.45; }

    /* Advice box */
    .advice-box {
      border-radius: 12px;
      padding: 14px 16px;
      font-size: 0.9rem;
      line-height: 1.55;
      transition: all 0.4s;
      margin-bottom: 18px;
    }
    .advice-box.low    { background: rgba(34,197,94,0.1);  border: 1px solid rgba(34,197,94,0.25);  color: #bbf7d0; }
    .advice-box.medium { background: rgba(245,158,11,0.1); border: 1px solid rgba(245,158,11,0.25); color: #fde68a; }
    .advice-box.high   { background: rgba(239,68,68,0.1);  border: 1px solid rgba(239,68,68,0.25);  color: #fecaca; }

    /* ── CTA BUTTONS ── */
    .cta-row {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }
    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 13px 22px;
      border-radius: 12px;
      font-weight: 700;
      font-size: 0.95rem;
      text-decoration: none;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      color: white;
      box-shadow: 0 4px 20px rgba(59,130,246,0.3);
      transition: all 0.2s;
    }
    .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 8px 30px rgba(59,130,246,0.45); }

    .btn-ghost {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 13px 22px;
      border-radius: 12px;
      font-weight: 600;
      font-size: 0.95rem;
      text-decoration: none;
      background: transparent;
      border: 1px solid rgba(255,255,255,0.15);
      color: var(--text);
      transition: all 0.2s;
    }
    .btn-ghost:hover { background: rgba(255,255,255,0.06); border-color: rgba(255,255,255,0.25); }

    /* ── FOOTER ── */
    .footer {
      text-align: center;
      margin-top: 32px;
      font-size: 0.82rem;
      color: var(--muted);
      line-height: 1.7;
      font-family: 'Space Mono', monospace;
    }
    .footer a { color: var(--accent2); text-decoration: none; }
    .footer a:hover { text-decoration: underline; }

    /* Mobile */
    @media (max-width: 560px) {
      .emergency-banner { flex-direction: column; }
      .call-btn { width: 100%; justify-content: center; }
      .cta-row { flex-direction: column; }
      .btn-primary, .btn-ghost { justify-content: center; }
    }
  </style>
</head>
<body>

<div class="page-wrapper">

  <!-- Header -->
  <div class="header">
    <div class="badge">AI Safety Tool · India</div>
    <h1>DeepGuard</h1>
    <p class="subtitle">Helping you identify, verify, and report suspicious AI-generated videos — calmly and safely.</p>
  </div>

  <!-- Emergency Banner -->
  <div class="emergency-banner">
    <div class="emergency-left">
      <div class="emergency-icon">🚨</div>
      <div class="emergency-text">
        <strong>Lost money to fraud? Call 1930 immediately.</strong>
        <span>National Cybercrime Helpline — available 24 × 7</span>
      </div>
    </div>
    <a class="call-btn" href="tel:1930">📞 Call 1930</a>
  </div>

  <!-- Steps Card -->
  <div class="card">
    <div class="card-title">
      <div class="icon">🛡️</div>
      What to do when you see suspicious content
    </div>
    <div class="steps">
      <div class="step">
        <div class="step-num">01</div>
        <div class="step-body">
          <strong>Don't share or forward it</strong>
          <p>Spreading deepfakes — even to expose them — can cause real harm. Stop the chain.</p>
        </div>
      </div>
      <div class="step">
        <div class="step-num">02</div>
        <div class="step-body">
          <strong>Save evidence safely</strong>
          <p>Screenshot or screen-record the URL, account name, and timestamp before reporting.</p>
        </div>
      </div>
      <div class="step">
        <div class="step-num">03</div>
        <div class="step-body">
          <strong>Report on the platform</strong>
          <p>Use the in-app Report button for fastest action. Links below for quick access.</p>
        </div>
      </div>
      <div class="step">
        <div class="step-num">04</div>
        <div class="step-body">
          <strong>Talk to someone you trust</strong>
          <p>Don't face it alone. Inform parents, elders, or a trusted friend before escalating.</p>
        </div>
      </div>
      <div class="step">
        <div class="step-num">05</div>
        <div class="step-body">
          <strong>File an official report if needed</strong>
          <p>Use the Government Cybercrime Portal for serious cases, especially financial fraud.</p>
        </div>
      </div>
    </div>

    <div class="platform-row">
      <a class="platform-btn" href="https://support.google.com/youtube/answer/2802027" target="_blank" rel="noopener">
        ▶ Report on YouTube
      </a>
      <a class="platform-btn" href="https://help.instagram.com/192435014247952" target="_blank" rel="noopener">
        📸 Report on Instagram
      </a>
      <a class="platform-btn" href="https://www.facebook.com/help/181495968648557" target="_blank" rel="noopener">
        👥 Report on Facebook
      </a>
    </div>
  </div>

  <!-- Suspicion Meter Card -->
  <div class="card">
    <div class="card-title">
      <div class="icon">🔍</div>
      Suspicion Score Meter
    </div>
    <p class="meter-label">
      This is <strong>not</strong> an AI detector — it helps you recognise warning signs and decide your next step. Check any signs you've noticed, or drag the slider manually.
    </p>

    <!-- Slider -->
    <div class="slider-wrapper">
      <input id="score" type="range" min="0" max="100" value="20" oninput="updateScore(this.value)">
    </div>
    <div class="slider-labels">
      <span>Low Risk</span>
      <span>Medium Risk</span>
      <span>High Risk</span>
    </div>

    <!-- Score pill -->
    <div class="score-pill low" id="scorePill">● LOW SUSPICION — Score: 20</div>

    <!-- Checklist -->
    <div class="checklist">
      <div class="check-item" onclick="toggleCheck(this)">
        <div class="check-box">✓</div>
        <div class="check-text">Face looks unnatural — lips don't sync with audio</div>
      </div>
      <div class="check-item" onclick="toggleCheck(this)">
        <div class="check-box">✓</div>
        <div class="check-text">Voice sounds robotic or has sudden accent/tone changes</div>
      </div>
      <div class="check-item" onclick="toggleCheck(this)">
        <div class="check-box">✓</div>
        <div class="check-text">Lighting or shadows look odd; blur flickers around the face</div>
      </div>
      <div class="check-item" onclick="toggleCheck(this)">
        <div class="check-box">✓</div>
        <div class="check-text">Content creates urgency — asks for money, OTP, or personal info</div>
      </div>
      <div class="check-item" onclick="toggleCheck(this)">
        <div class="check-box">✓</div>
        <div class="check-text">Shared from an unknown account with no history or followers</div>
      </div>
    </div>

    <!-- Advice -->
    <div class="advice-box low" id="adviceBox">
      💡 <strong>Advice:</strong> Looks okay for now. Always verify before sharing — even safe-looking content can be misleading.
    </div>

    <!-- CTA -->
    <div class="cta-row">
      <a class="btn-primary" href="/report">🏛 Report on Govt Portal</a>
      <a class="btn-ghost" href="https://cybercrime.gov.in/" target="_blank" rel="noopener">↗ Open Cybercrime Portal</a>
    </div>
  </div>

  <!-- Footer -->
  <div class="footer">
    <p>This tool does not collect or store any personal data.</p>
    <p>Official help: <a href="https://cybercrime.gov.in/" target="_blank">cybercrime.gov.in</a> · Helpline: <a href="tel:1930">1930</a></p>
    <p style="margin-top:8px; opacity:0.6;">Built to protect · Powered by awareness</p>
  </div>

</div>

<script>
  function updateScore(val) {
    const v = parseInt(val, 10);
    const pill = document.getElementById('scorePill');
    const box  = document.getElementById('adviceBox');

    pill.textContent = '';

    if (v < 35) {
      pill.className = 'score-pill low';
      pill.textContent = `● LOW SUSPICION — Score: ${v}`;
      box.className = 'advice-box low';
      box.innerHTML = `💡 <strong>Advice:</strong> Looks okay for now. Always verify before sharing — even safe-looking content can be misleading.`;
    } else if (v < 70) {
      pill.className = 'score-pill medium';
      pill.textContent = `⚠ MEDIUM SUSPICION — Score: ${v}`;
      box.className = 'advice-box medium';
      box.innerHTML = `⚠️ <strong>Advice:</strong> Pause before sharing. Cross-check the source. Report on the platform if unsure.`;
    } else {
      pill.className = 'score-pill high';
      pill.textContent = `🔴 HIGH SUSPICION — Score: ${v}`;
      box.className = 'advice-box high';
      box.innerHTML = `🚨 <strong>Advice:</strong> Do not share this. Save evidence, talk to a trusted adult, and report using official channels. If money is involved, call <strong>1930</strong> immediately.`;
    }
  }

  function toggleCheck(el) {
    el.classList.toggle('checked');
    recalc();
  }

  function recalc() {
    const items = document.querySelectorAll('.check-item.checked');
    let score = 15 + (items.length * 17);
    if (score > 100) score = 100;
    document.getElementById('score').value = score;
    updateScore(score);
  }

  updateScore(document.getElementById('score').value);
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/report")
def report():
    return redirect("https://cybercrime.gov.in/Webform/Accept.aspx")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
