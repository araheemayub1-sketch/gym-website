<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>NeonForge Gym | Transform Your Body. Elevate Your Life.</title>

  <!-- SEO -->
  <meta name="description" content="NeonForge Gym in Lahore. Premium training, modern equipment, personal coaching, and results-focused programs. Join now or start a free trial." />
  <meta name="keywords" content="gym lahore, personal training, crossfit, weight training, cardio, diet plans, fitness transformation" />
  <meta name="theme-color" content="#070A0F" />

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;600;700;800&display=swap" rel="stylesheet">

  <!-- GSAP -->
  <script defer src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>

  <!-- Three.js -->
  <script defer src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>

  <style>
    :root{
      --bg: #070A0F;
      --bg2: #0B1020;
      --card: rgba(255,255,255,.06);
      --card2: rgba(255,255,255,.10);
      --stroke: rgba(255,255,255,.14);
      --text: rgba(255,255,255,.90);
      --muted: rgba(255,255,255,.66);

      --neonA: #00E5FF;  /* electric cyan */
      --neonB: #3DFF86;  /* electric green */
      --danger: #FF3D6E;

      --shadow: 0 20px 60px rgba(0,0,0,.55);
      --radius: 18px;

      --max: 1160px;
    }

    /* Light mode */
    [data-theme="light"]{
      --bg: #F7FAFF;
      --bg2: #EEF4FF;
      --card: rgba(10,20,40,.06);
      --card2: rgba(10,20,40,.10);
      --stroke: rgba(10,20,40,.16);
      --text: rgba(10,20,40,.92);
      --muted: rgba(10,20,40,.62);
      --shadow: 0 18px 50px rgba(10,20,40,.16);
    }

    *{ box-sizing: border-box; }
    html, body { height: 100%; }
    body{
      margin: 0;
      font-family: Manrope, system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif;
      background:
        radial-gradient(1200px 700px at 70% 10%, rgba(0,229,255,.20), transparent 60%),
        radial-gradient(1000px 600px at 20% 20%, rgba(61,255,134,.14), transparent 60%),
        linear-gradient(180deg, var(--bg), var(--bg2));
      color: var(--text);
      overflow-x: hidden;
    }

    a{ color: inherit; text-decoration: none; }
    img{ max-width: 100%; display: block; }
    button, input, select, textarea{
      font: inherit;
      color: inherit;
    }

    .container{
      width: min(var(--max), calc(100% - 40px));
      margin: 0 auto;
    }

    /* Top nav */
    .nav{
      position: sticky;
      top: 0;
      z-index: 50;
      backdrop-filter: blur(14px);
      background: linear-gradient(180deg, rgba(0,0,0,.35), rgba(0,0,0,.08));
      border-bottom: 1px solid rgba(255,255,255,.10);
    }
    [data-theme="light"] .nav{
      background: linear-gradient(180deg, rgba(255,255,255,.70), rgba(255,255,255,.45));
      border-bottom: 1px solid rgba(10,20,40,.12);
    }

    .nav-inner{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 14px 0;
    }

    .brand{
      display: flex;
      align-items: center;
      gap: 12px;
      font-weight: 800;
      letter-spacing: .5px;
    }
    .logo{
      width: 38px;
      height: 38px;
      border-radius: 12px;
      background:
        radial-gradient(circle at 30% 30%, rgba(0,229,255,.9), transparent 55%),
        radial-gradient(circle at 70% 70%, rgba(61,255,134,.9), transparent 55%),
        rgba(255,255,255,.08);
      border: 1px solid rgba(255,255,255,.18);
      box-shadow: 0 10px 30px rgba(0,229,255,.12);
    }

    .menu{
      display: flex;
      align-items: center;
      gap: 18px;
    }
    .menu a{
      color: var(--muted);
      font-weight: 700;
      font-size: 14px;
      transition: transform .2s ease, color .2s ease;
    }
    .menu a:hover{
      color: var(--text);
      transform: translateY(-1px);
    }

    .nav-actions{
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .btn{
      border: 1px solid rgba(255,255,255,.16);
      background: rgba(255,255,255,.08);
      padding: 10px 14px;
      border-radius: 14px;
      cursor: pointer;
      font-weight: 800;
      font-size: 14px;
      transition: transform .2s ease, background .2s ease, border-color .2s ease;
      backdrop-filter: blur(10px);
    }
    [data-theme="light"] .btn{
      border: 1px solid rgba(10,20,40,.14);
      background: rgba(255,255,255,.72);
    }

    .btn:hover{ transform: translateY(-1px); }
    .btn-primary{
      border: 1px solid rgba(0,229,255,.35);
      background: linear-gradient(135deg, rgba(0,229,255,.22), rgba(61,255,134,.14));
      box-shadow: 0 14px 40px rgba(0,229,255,.10);
    }
    .btn-neon{
      border: 1px solid rgba(61,255,134,.35);
      background: linear-gradient(135deg, rgba(61,255,134,.20), rgba(0,229,255,.12));
    }

    .hamburger{
      display: none;
      padding: 10px 12px;
    }

    /* Mobile menu */
    .mobile-menu{
      display: none;
      border-top: 1px solid rgba(255,255,255,.10);
      padding: 12px 0 18px;
    }
    .mobile-menu a{
      display: block;
      padding: 10px 0;
      color: var(--muted);
      font-weight: 800;
    }

    /* Hero */
    .hero{
      position: relative;
      padding: 56px 0 24px;
    }
    .hero-grid{
      display: grid;
      grid-template-columns: 1.15fr .85fr;
      gap: 26px;
      align-items: center;
    }
    .kicker{
      display: inline-flex;
      gap: 10px;
      align-items: center;
      padding: 8px 12px;
      border-radius: 999px;
      background: rgba(255,255,255,.06);
      border: 1px solid rgba(255,255,255,.14);
      color: var(--muted);
      font-weight: 800;
      font-size: 13px;
    }
    .dot{
      width: 10px;
      height: 10px;
      border-radius: 999px;
      background: radial-gradient(circle, var(--neonA), var(--neonB));
      box-shadow: 0 0 20px rgba(0,229,255,.35);
    }
    h1{
      margin: 14px 0 10px;
      font-size: clamp(36px, 4vw, 56px);
      line-height: 1.02;
      letter-spacing: -0.02em;
    }
    .grad{
      background: linear-gradient(90deg, var(--neonA), var(--neonB));
      -webkit-background-clip: text;
      background-clip: text;
      color: transparent;
    }
    .lead{
      color: var(--muted);
      font-size: 16px;
      line-height: 1.7;
      margin: 0 0 16px;
      max-width: 56ch;
    }
    .hero-actions{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      margin-top: 18px;
    }

    .hero-card{
      border-radius: var(--radius);
      border: 1px solid rgba(255,255,255,.14);
      background: linear-gradient(180deg, rgba(255,255,255,.08), rgba(255,255,255,.05));
      box-shadow: var(--shadow);
      overflow: hidden;
      position: relative;
      min-height: 420px;
    }
    [data-theme="light"] .hero-card{
      border: 1px solid rgba(10,20,40,.14);
      background: linear-gradient(180deg, rgba(255,255,255,.80), rgba(255,255,255,.55));
    }

    .hero-canvas{
      width: 100%;
      height: 100%;
      display: block;
    }

    .hero-badges{
      position: absolute;
      left: 14px;
      bottom: 14px;
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      padding-right: 14px;
    }
    .badge{
      background: rgba(0,0,0,.35);
      border: