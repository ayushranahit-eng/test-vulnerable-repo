from __future__ import annotations

from pathlib import Path

from flask import Response, send_from_directory

from backend.api.main import app


BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"
PUBLIC_DIR = FRONTEND_DIR / "public"


@app.route("/")
def index() -> Response:
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Acme Portal Demo</title>
  <style>
    :root {
      color-scheme: light;
      --bg: #f4f6f8;
      --panel: #ffffff;
      --border: #d9e0e7;
      --text: #15202b;
      --muted: #617384;
      --accent: #0f172a;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Inter, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
    }
    .shell {
      max-width: 1080px;
      margin: 0 auto;
      padding: 32px 20px 40px;
    }
    .hero,
    .panel {
      background: var(--panel);
      border: 1px solid var(--border);
    }
    .hero {
      padding: 28px;
      margin-bottom: 20px;
    }
    .eyebrow {
      margin: 0 0 8px;
      color: var(--muted);
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      font-weight: 700;
    }
    h1, h2 { margin: 0; }
    .lead {
      margin: 10px 0 0;
      color: var(--muted);
      line-height: 1.6;
      max-width: 760px;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 20px;
    }
    .panel { padding: 20px; }
    .panel p, .panel li { color: var(--muted); line-height: 1.6; }
    ul { margin: 12px 0 0; padding-left: 18px; }
    .cta-row {
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
      margin-top: 18px;
    }
    a.button {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border: 1px solid var(--border);
      text-decoration: none;
      color: var(--text);
      padding: 11px 16px;
      font-weight: 600;
      background: #fff;
    }
    a.button.primary {
      background: var(--accent);
      border-color: var(--accent);
      color: #fff;
    }
    code {
      background: #f8fafc;
      border: 1px solid var(--border);
      padding: 2px 6px;
      font-size: 12px;
    }
  </style>
</head>
<body>
  <main class="shell">
    <section class="hero">
      <p class="eyebrow">Runnable vulnerable demo</p>
      <h1>Acme Portal Sample App</h1>
      <p class="lead">
        This intentionally vulnerable project is used to test source-code scanning and report generation.
        It exposes API routes, risky configs, weak auth patterns, and insecure static fixtures on purpose.
      </p>
      <div class="cta-row">
        <a class="button primary" href="/health">Open health check</a>
        <a class="button" href="/frontend/public/config.js">View frontend config</a>
      </div>
    </section>
    <section class="grid">
      <article class="panel">
        <h2>Frontend Demo</h2>
        <p>
          The sample repo includes a small frontend under <code>frontend/</code>. This page is a lightweight
          runtime shell so the repository can deploy on Railway and still look like a real app.
        </p>
      </article>
      <article class="panel">
        <h2>API Surface</h2>
        <ul>
          <li><code>/api/login</code> demo auth route</li>
          <li><code>/api/users</code> intentionally unsafe query route</li>
          <li><code>/api/run</code> intentionally unsafe command route</li>
          <li><code>/api/upload</code> intentionally unsafe upload route</li>
        </ul>
      </article>
      <article class="panel">
        <h2>Important Note</h2>
        <p>
          This app is for scanner testing only. It is not safe for production use and intentionally contains
          insecure code paths and sensitive-looking fixtures for audit demonstrations.
        </p>
      </article>
    </section>
  </main>
</body>
</html>
"""
    return Response(html, mimetype="text/html")


@app.route("/frontend/public/<path:filename>")
def frontend_public(filename: str):
    return send_from_directory(PUBLIC_DIR, filename)


@app.route("/health")
def health():
    return {"status": "ok", "app": "test-vulnerable-repo"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
