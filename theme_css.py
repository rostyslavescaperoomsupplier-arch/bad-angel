# -*- coding: utf-8 -*-
"""Arkusz stylow strony (redesign 2026-12-05, motyw "Noir Atelier").

Kierunek: ciemny, redakcyjny salon premium. Cieplna czern zamiast
neutralnej, kosc sloniowa na tekst, zloto na CTA i akcenty, wino jako
jedyne pasmo koloru (opinie). Naglowki: Playfair Display, druga czesc
kursywa w zlocie. Tekst: Manrope. Oba kroje maja cyrylice i latin-ext.

Klasy sa te same, ktorych uzywaja szablony i app.js w build.py —
zmieniajac nazwe klasy, popraw tez szablon.
"""

CSS = r"""
:root{
  --bg:#0c0a09;--bg-2:#12100e;--surface:#191513;--surface-2:#221c19;--surface-3:#2b2420;
  --line:rgba(241,232,220,.09);--line-2:rgba(241,232,220,.16);
  --text:#f1e8dc;--text-2:#bcae9e;--text-3:#9a8c7f;
  --gold:#c9a46a;--gold-2:#dcbb84;--gold-ink:#1a130c;
  --wine:#4b1724;--wine-2:#6a2134;
  --serif:'Playfair Display',Georgia,'Times New Roman',serif;
  --sans:'Manrope',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;
  --r-sm:10px;--r:16px;--r-lg:24px;
  --ease:cubic-bezier(.2,.7,.2,1);
  /* zgodnosc ze starymi nazwami uzywanymi w inline-stylach szablonow */
  --night:var(--bg);--night-2:var(--bg-2);--velvet:var(--surface);--velvet-2:var(--surface-2);
  --white:var(--text);--grey:var(--text-2);--champagne:var(--gold);
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:var(--sans);font-size:16px;line-height:1.6;color:var(--text);background:var(--bg);
  -webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%}
::selection{background:var(--gold);color:var(--gold-ink)}
em,.em{font-style:italic;color:var(--gold)}
.wrap{max-width:1240px;margin:0 auto;padding:0 28px}
section.block{padding:120px 0}
.stars{color:var(--gold);letter-spacing:2px}

/* ---------- TYPO ---------- */
.eyebrow{display:inline-flex;align-items:center;gap:12px;font-size:12px;font-weight:600;letter-spacing:.24em;
  text-transform:uppercase;color:var(--gold);margin-bottom:22px}
.eyebrow::before{content:"";width:26px;height:1px;background:currentColor;opacity:.7}
h1,h2,h3,h4{font-family:var(--serif);font-weight:400;letter-spacing:-.01em;line-height:1.08}
.display{font-size:clamp(42px,5.2vw,78px);line-height:1.02;letter-spacing:-.02em}
.h2{font-size:clamp(36px,4.6vw,62px);line-height:1.04;letter-spacing:-.015em}
.h2 em{display:block}
.display em{display:block}

/* ---------- BUTTONS ---------- */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:15px 30px;border-radius:999px;
  font-family:var(--sans);font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;cursor:pointer;
  border:1px solid transparent;transition:background .25s,color .25s,border-color .25s,transform .25s var(--ease);
  white-space:nowrap}
.btn:active{transform:translateY(1px)}
.btn.solid{background:var(--gold);color:var(--gold-ink)}
.btn.solid:hover{background:var(--gold-2)}
.btn.ghost{background:transparent;color:var(--text);border-color:var(--line-2)}
.btn.ghost:hover{border-color:var(--text);background:rgba(241,232,220,.04)}
.btn.sm{padding:10px 20px;font-size:12px}
.btns{display:flex;gap:14px;flex-wrap:wrap;justify-content:center}
.arrow-link{display:inline-flex;align-items:center;gap:10px;color:var(--gold);font-size:13px;font-weight:600;
  letter-spacing:.06em;text-transform:uppercase}
.arrow-link::after{content:"\2192";transition:transform .25s var(--ease)}
.arrow-link:hover::after{transform:translateX(4px)}

/* ---------- HEADER ---------- */
header{position:fixed;top:0;left:0;right:0;z-index:100;display:flex;align-items:center;justify-content:space-between;
  gap:20px;padding:20px 32px;color:var(--text);transition:background .35s,padding .35s,border-color .35s;
  border-bottom:1px solid transparent}
header.solid{background:rgba(12,10,9,.86);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  padding:14px 32px;border-bottom-color:var(--line)}
header .brand{display:flex;align-items:center}
header .brand img{height:42px;width:auto;filter:brightness(1.35) contrast(1.1);transition:height .35s}
header.solid .brand img{height:36px}
header nav{display:flex;gap:30px}
header nav a{font-size:13.5px;font-weight:500;color:var(--text-2);transition:color .2s}
header nav a:hover{color:var(--text)}
.nav-cta{display:flex;gap:16px;align-items:center}
.s-open{background:none;border:0;color:var(--text-2);cursor:pointer;padding:6px;display:flex;transition:color .2s}
.s-open:hover{color:var(--text)}
.lang-switch{display:flex;align-items:center;gap:2px}
.lang-switch a{font-size:12px;font-weight:600;letter-spacing:.1em;padding:6px 7px;color:var(--text-3);transition:color .2s}
.lang-switch a:hover{color:var(--text)}
.lang-switch a.active{color:var(--gold)}
.burger{display:none;flex-direction:column;gap:5px;cursor:pointer;background:none;border:0;padding:6px}
.burger span{width:22px;height:1.5px;background:var(--text);display:block}
.drawer{position:fixed;inset:0;z-index:200;background:var(--bg);display:flex;flex-direction:column;
  padding:90px 28px 40px;transform:translateX(100%);transition:transform .45s var(--ease);overflow-y:auto}
.drawer.open{transform:none}
body:has(.drawer.open){overflow:hidden}
.drawer>a{font-family:var(--serif);font-size:28px;padding:14px 0;border-bottom:1px solid var(--line)}
.drawer>a[data-search-open],.drawer>a[target]{font-family:var(--sans);font-size:15px;font-weight:600;color:var(--gold);
  letter-spacing:.04em}
.drawer .close{position:absolute;top:22px;right:26px;font-size:34px;line-height:1;cursor:pointer;background:none;
  border:0;color:var(--text)}
.drawer .lang-switch{margin-top:28px;gap:8px}
.drawer .lang-switch a{font-size:14px;padding:9px 14px;border:1px solid var(--line-2);border-radius:999px}
.drawer .lang-switch a.active{background:var(--gold);color:var(--gold-ink);border-color:var(--gold)}

/* ---------- HERO (home) ---------- */
.hx{position:relative;min-height:100vh;min-height:100svh;display:flex;align-items:center;overflow:hidden;background:var(--bg)}
.hx-media{position:absolute;top:0;right:0;bottom:0;width:58%}
.hx-media img{width:100%;height:100%;object-fit:cover;object-position:60% 50%}
.hx-media::after{content:"";position:absolute;inset:0;
  background:linear-gradient(90deg,var(--bg) 0%,rgba(12,10,9,.72) 22%,rgba(12,10,9,.12) 55%,rgba(12,10,9,.25) 100%),
             linear-gradient(0deg,var(--bg) 0%,transparent 28%)}
.hx-inner{position:relative;z-index:2;width:100%;max-width:1240px;margin:0 auto;padding:120px 28px 64px}
.hx-copy{max-width:700px}
.hx .open-badge{display:flex;width:max-content;margin:0 0 26px}
.hx h1{margin-top:4px}
.hx-sub{margin-top:22px;max-width:500px;font-size:17px;line-height:1.7;color:var(--text-2)}
.hx .btns{justify-content:flex-start;margin-top:34px}
.hx-proof{display:flex;align-items:center;gap:22px;margin-top:44px;padding-top:24px;border-top:1px solid var(--line);
  max-width:560px}
.hx-proof .num{font-family:var(--serif);font-size:46px;line-height:1}
.hx-proof .lbl{font-size:13px;color:var(--text-2);line-height:1.5}
.hx-proof .lbl .stars{display:block;font-size:14px}
.hx-proof .sep{width:1px;align-self:stretch;background:var(--line)}

/* pasek kategorii pod hero */
.ticker{border-top:1px solid var(--line);border-bottom:1px solid var(--line);background:var(--bg-2);overflow:hidden;
  padding:22px 0}
.ticker-track{display:flex;width:max-content;animation:tick 44s linear infinite}
.ticker a{display:inline-flex;align-items:center;font-family:var(--serif);font-style:italic;font-size:26px;
  color:var(--text-2);white-space:nowrap;transition:color .2s}
.ticker a:hover{color:var(--gold)}
.ticker a::after{content:"";width:6px;height:6px;margin:0 34px;background:var(--gold);transform:rotate(45deg);opacity:.8}
@keyframes tick{to{transform:translateX(-50%)}}

/* ---------- SECTION HEAD ---------- */
.sh{display:grid;grid-template-columns:1.1fr .9fr;gap:40px 70px;align-items:end;margin-bottom:64px}
.sh p{color:var(--text-2);font-size:16.5px;line-height:1.75;max-width:460px}
.sh .arrow-link{margin-top:18px}
.sh.center{grid-template-columns:1fr;text-align:center;justify-items:center}
.sh.center p{margin:0 auto}
/* stary naglowek sekcji (podstrony, portfolio, kalkulator) */
.section-head{text-align:center;margin-bottom:56px}
.section-head h2{font-size:clamp(34px,4.2vw,56px)}
.section-head p{margin-top:16px;color:var(--text-2)}

/* ---------- SERVICE CARDS ---------- */
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.card{display:flex;flex-direction:column;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);
  overflow:hidden;transition:border-color .3s,transform .4s var(--ease)}
.card:hover{border-color:rgba(201,164,106,.45);transform:translateY(-4px)}
.card .thumb{position:relative;aspect-ratio:4/5;background-size:cover;background-position:center;overflow:hidden}
.card .thumb::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(25,21,19,.55),transparent 45%)}
.card .tag{position:absolute;left:14px;top:14px;z-index:1;padding:6px 12px;border-radius:999px;font-size:12px;font-weight:600;
  letter-spacing:.04em;background:rgba(12,10,9,.62);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);color:var(--text)}
.card .cap{padding:20px 20px 22px;display:flex;flex-direction:column;flex:1}
.card h3{font-size:25px;line-height:1.1}
.card .lead{margin-top:8px;font-size:14px;line-height:1.55;color:var(--text-2);flex:1}
.card .price{margin-top:16px;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--gold);
  font-weight:600;letter-spacing:.02em}
.card .go{width:34px;height:34px;border-radius:50%;border:1px solid var(--line-2);display:flex;align-items:center;
  justify-content:center;color:var(--text);transition:background .25s,border-color .25s,color .25s}
.card .go::before{content:"\2192";font-size:15px}
.card:hover .go{background:var(--gold);border-color:var(--gold);color:var(--gold-ink)}

/* ---------- SPLIT (paznokcie / rzesy) ---------- */
.split{display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:center;max-width:1240px;margin:0 auto;
  padding:80px 28px}
.split .media{aspect-ratio:1/1;border-radius:var(--r-lg);background-size:cover;background-position:center;position:relative}
.split .media::after{content:"";position:absolute;inset:18px;border:1px solid rgba(241,232,220,.22);border-radius:14px}
.split .body h2{font-size:clamp(34px,4vw,54px)}
.split .body p{margin-top:22px;color:var(--text-2);font-size:16.5px;line-height:1.8;max-width:470px}
.split .body .btns{justify-content:flex-start;margin-top:34px}
.split.rev .media{order:2}

/* ---------- BEFORE / AFTER ---------- */
.ba-pair{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}
.ba-item{margin:0}
.ba-item figcaption{margin-top:16px;font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--gold)}
.ba{position:relative;aspect-ratio:4/3;border-radius:var(--r);overflow:hidden;user-select:none;touch-action:none;cursor:ew-resize}
.ba .ba-img{position:absolute;inset:0;background-size:cover;background-position:center}
.ba .ba-after{clip-path:inset(0 0 0 50%)}
.ba .ba-line{position:absolute;top:0;bottom:0;left:50%;width:2px;background:var(--text);transform:translateX(-1px)}
.ba .ba-handle{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:46px;height:46px;border-radius:50%;
  background:var(--text);color:var(--gold-ink);display:flex;align-items:center;justify-content:center;font-size:15px;
  box-shadow:0 6px 20px rgba(0,0,0,.45)}
.ba .ba-tag{position:absolute;bottom:14px;font-size:12px;font-weight:600;letter-spacing:.16em;color:var(--text);
  background:rgba(12,10,9,.6);padding:6px 12px;border-radius:999px;backdrop-filter:blur(6px)}
.ba .ba-tag.l{left:14px}.ba .ba-tag.r{right:14px}

/* ---------- TEAM ---------- */
.team{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.member{display:flex;flex-direction:column;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);
  overflow:hidden;transition:border-color .3s,transform .4s var(--ease)}
.member:hover{border-color:rgba(201,164,106,.45);transform:translateY(-4px)}
.member .ph{position:relative;aspect-ratio:4/4.4;background-size:cover;background-position:center 20%;background-color:var(--surface-2)}
.member .ph.noph{background:radial-gradient(90% 70% at 50% 30%,var(--wine),var(--surface-2))!important}
.member .ph.noph::after{content:attr(data-i);position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
  font-family:var(--serif);font-style:italic;font-size:110px;color:var(--gold);opacity:.75}
.member .info{padding:20px 22px 22px;display:flex;flex-direction:column;flex:1}
.member h4{font-size:26px}
.member .role{margin-top:4px;font-size:13.5px;color:var(--text-2)}
.member .chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:16px}
.member .chips span{font-size:12px;padding:5px 10px;border-radius:999px;border:1px solid var(--line-2);color:var(--text-2)}
.member .more{margin-top:18px}

/* ---------- LOOKBOOK ---------- */
.look{overflow:hidden;padding:6px 0}
.look-row{display:flex;gap:14px;width:max-content;animation:tick 70s linear infinite}
.look-row+.look-row{margin-top:14px;animation-direction:reverse;animation-duration:84s}
.look:hover .look-row{animation-play-state:paused}
.look-row a{display:block;width:250px;aspect-ratio:4/5;border-radius:14px;overflow:hidden;flex:none;background:var(--surface)}
.look-row img{width:100%;height:100%;object-fit:cover;transition:transform .6s var(--ease)}
.look-row a:hover img{transform:scale(1.05)}
.look-cta{text-align:center;margin-top:48px}

/* ---------- REVIEWS ---------- */
.rev-band{background:radial-gradient(80% 120% at 0% 0%,var(--wine-2),var(--wine) 45%,#2a0d15 100%)}
.rev-wrap{display:grid;grid-template-columns:.8fr 2.2fr;gap:60px;align-items:start}
.rev-score .num{font-family:var(--serif);font-size:110px;line-height:.9}
.rev-score .stars{font-size:18px;display:block;margin-top:14px}
.rev-score p{margin-top:10px;color:rgba(241,232,220,.75);font-size:14.5px}
.rev-score .h2{font-size:clamp(30px,3.2vw,44px);margin-bottom:34px}
.reviews{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.review{background:rgba(12,10,9,.32);border:1px solid rgba(241,232,220,.1);border-radius:var(--r);padding:28px}
.review .stars{font-size:13px}
.review p{margin-top:14px;font-family:var(--serif);font-style:italic;font-size:18px;line-height:1.55;color:var(--text)}
.review .who{margin-top:18px;font-size:13px;color:rgba(241,232,220,.7)}
.review .who b{color:var(--text);font-weight:600}

/* ---------- FAQ ---------- */
.faq-split{display:grid;grid-template-columns:.9fr 1.1fr;gap:70px;align-items:start}
.faq-split .h2{position:sticky;top:120px}
.faq{max-width:820px;margin:0 auto}
.faq-item{border-bottom:1px solid var(--line)}
.faq-item:first-child{border-top:1px solid var(--line)}
.faq-q{width:100%;text-align:left;background:none;border:0;color:var(--text);font-family:var(--serif);
  font-size:clamp(19px,2vw,23px);padding:24px 48px 24px 0;cursor:pointer;position:relative;line-height:1.3}
.faq-q::after{content:"+";position:absolute;right:4px;top:50%;transform:translateY(-50%);width:30px;height:30px;
  border-radius:50%;border:1px solid var(--line-2);display:flex;align-items:center;justify-content:center;
  font-family:var(--sans);font-size:17px;color:var(--gold);transition:transform .3s,background .3s}
.faq-item.open .faq-q::after{content:"\2212";background:var(--gold);color:var(--gold-ink);border-color:var(--gold)}
.faq-a{max-height:0;overflow:hidden;transition:max-height .4s ease}
.faq-a p{color:var(--text-2);line-height:1.75;font-size:15.5px;padding:0 48px 26px 0;margin:0}

/* ---------- CONTACT ---------- */
.contact-grid{display:grid;grid-template-columns:1fr 1.1fr;gap:24px;align-items:stretch}
.contact-card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-lg);padding:40px}
.info-row{padding:20px 0;border-bottom:1px solid var(--line)}
.info-row:first-child{padding-top:0}
.info-row .k{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--text-3)}
.info-row .v{font-size:17px;margin-top:8px;line-height:1.6}
.hours{display:flex;justify-content:space-between;gap:20px;font-size:16px;margin-top:8px}
.hours b{font-weight:500;color:var(--gold)}
.contact-card .btns{justify-content:flex-start;margin-top:30px}
.map{border-radius:var(--r-lg);overflow:hidden;border:1px solid var(--line);min-height:420px;
  filter:grayscale(.85) brightness(.82) contrast(1.05)}
.map iframe{width:100%;height:100%;min-height:420px;border:0;display:block}
.share-mini{margin-top:30px;padding-top:24px;border-top:1px solid var(--line)}
.share-mini .k{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--text-3)}

/* ---------- OPEN BADGE ---------- */
.open-badge{display:inline-flex;align-items:center;gap:9px;font-size:12.5px;font-weight:500;letter-spacing:.02em;
  padding:7px 14px;border-radius:999px;border:1px solid var(--line-2);color:var(--text);background:rgba(12,10,9,.4)}
.open-badge:empty{display:none}
.open-badge::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--text-3)}
.open-badge.open::before{background:#5fcf86;box-shadow:0 0 0 3px rgba(95,207,134,.2)}
.open-badge.closed::before{background:#e0706e}

/* ---------- CTA BAND ---------- */
.cta-band{position:relative;overflow:hidden;text-align:center;padding:140px 28px;background:var(--bg-2);
  border-top:1px solid var(--line)}
.cta-band::before{content:"";position:absolute;inset:0;background:radial-gradient(50% 70% at 50% 100%,rgba(201,164,106,.16),transparent 70%)}
.cta-band>*{position:relative}
.cta-band p{max-width:520px;margin:24px auto 0;color:var(--text-2);font-size:16.5px}
.cta-band .btns{margin-top:40px}

/* ---------- SHARE ---------- */
.share-row{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.share-row a,.share-row button{display:inline-flex;align-items:center;padding:9px 16px;border-radius:999px;
  border:1px solid var(--line-2);background:transparent;color:var(--text);font-size:13px;font-weight:500;cursor:pointer;
  font-family:var(--sans);transition:background .2s,color .2s,border-color .2s}
.share-row a:hover,.share-row button:hover{background:var(--text);color:var(--bg);border-color:var(--text)}

/* ---------- FOOTER ---------- */
footer{background:var(--bg);border-top:1px solid var(--line);padding:80px 0 34px}
.f-grid{display:grid;grid-template-columns:1.5fr 1fr 1fr 1.2fr;gap:40px}
footer .brand img{height:56px;width:auto;filter:brightness(1.35) contrast(1.1)}
footer .tag{margin-top:16px;color:var(--text-2);font-size:14.5px;line-height:1.7;max-width:320px}
footer h5{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--text-3);margin-bottom:18px}
footer .col a,footer .col span{display:block;font-size:14.5px;color:var(--text-2);padding:4px 0;transition:color .2s}
footer .col a:hover{color:var(--gold)}
footer .soc{display:flex;gap:10px;margin-top:22px}
footer .soc a{font-size:13px;padding:8px 14px;border:1px solid var(--line-2);border-radius:999px;color:var(--text-2)}
footer .soc a:hover{color:var(--text);border-color:var(--text)}
footer .bottom{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-top:60px;padding-top:26px;
  border-top:1px solid var(--line);font-size:12.5px;color:var(--text-3)}

/* ---------- SUBPAGE HERO ---------- */
.subhero{position:relative;min-height:72vh;display:flex;align-items:flex-end;overflow:hidden}
.subhero .bg{position:absolute;inset:0;z-index:0;background-size:cover;background-position:center 62%}
.subhero .scrim{position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(12,10,9,.55) 0%,rgba(12,10,9,.25) 35%,rgba(12,10,9,.92) 88%,var(--bg) 100%),
  linear-gradient(90deg,rgba(12,10,9,.6),transparent 60%)}
.subhero .inner{position:relative;z-index:2;max-width:1240px;margin:0 auto;width:100%;padding:0 28px 70px}
.subhero h1{font-size:clamp(42px,6.4vw,88px);line-height:1.02;max-width:900px}
.subhero .lead{margin-top:18px;font-family:var(--serif);font-style:italic;font-size:clamp(19px,2vw,24px);color:var(--gold)}
.crumbs{position:absolute;top:100px;left:0;right:0;z-index:3;max-width:1240px;margin:0 auto;padding:0 28px;
  font-size:12.5px;letter-spacing:.04em;color:var(--text-2)}
.crumbs a:hover{color:var(--gold)}
main>.crumbs{position:relative;top:auto;padding-top:110px}

/* ---------- PRICE LIST ---------- */
.intro-band{padding:70px 28px 30px;text-align:center}
.intro-band p{max-width:760px;margin:0 auto;font-size:19px;line-height:1.75;color:var(--text-2)}
.pricelist{max-width:960px;margin:30px auto 0;padding:10px 28px 110px}
.price-item{display:grid;grid-template-columns:1fr auto auto;gap:24px;align-items:center;padding:24px 28px;
  background:var(--surface);border:1px solid var(--line);border-radius:var(--r-sm);margin-bottom:10px;
  transition:border-color .25s}
.price-item:hover{border-color:rgba(201,164,106,.4)}
.price-item .txt{min-width:0}
.price-item h3{font-size:21px;line-height:1.25}
.price-item .desc{color:var(--text-2);font-size:14px;margin-top:6px;line-height:1.55}
.price-item .dur{display:inline-block;margin-top:10px;font-size:12px;font-weight:600;letter-spacing:.06em;
  color:var(--text-3);text-transform:none}
.price-item .dur::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;border:1px solid currentColor;
  margin-right:8px;vertical-align:1px}
.price-item .amt{font-family:var(--serif);font-size:24px;color:var(--gold);white-space:nowrap}
.price-item .book .btn{background:transparent;color:var(--gold);border-color:transparent;padding:10px 4px 10px 14px}
.price-item .book .btn::after{content:"\2192";margin-left:2px}
.price-item .book .btn:hover{color:var(--gold-2);background:transparent}
.pricelist .btns{margin-top:44px}

/* ---------- SEO PROSE / RELATED ---------- */
.svc-seo{background:var(--bg-2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.prose{max-width:780px;margin:0 auto}
.prose p{color:var(--text-2);line-height:1.85;font-size:16.5px;margin:0 0 20px}
.prose p:last-child{margin-bottom:0}
.prose h2,.prose h3{color:var(--text);margin:36px 0 14px}
.rel-block{background:var(--bg);padding-bottom:90px}
.rel-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;max-width:1240px;margin:0 auto;padding:0 28px}
.rel-card{display:block;padding:26px 26px 28px;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);
  transition:border-color .3s,transform .4s var(--ease)}
.rel-card:hover{border-color:rgba(201,164,106,.45);transform:translateY(-3px)}
.rel-n{display:block;font-family:var(--serif);font-size:22px;color:var(--text);margin-bottom:8px}
.rel-d{display:block;font-size:14px;color:var(--text-2);line-height:1.6}

/* ---------- GALLERY ---------- */
.gallery{padding:0 28px 30px;max-width:1300px;margin:0 auto}
.gallery .cols{column-count:4;column-gap:14px}
.gallery img{width:100%;height:auto;margin:0 0 14px;border-radius:12px;display:block;break-inside:avoid;cursor:zoom-in;
  transition:opacity .3s,transform .4s var(--ease)}
.gallery img:hover{opacity:.88}
.gallery img.hide{display:none}

/* ---------- MASTER PAGE ---------- */
.master{display:grid;grid-template-columns:1fr 1.05fr;gap:80px;max-width:1240px;margin:0 auto;padding:40px 28px 110px;
  align-items:start}
.master .portrait{position:sticky;top:110px;aspect-ratio:4/5;border-radius:var(--r-lg);background-size:cover;
  background-position:center 20%;background-color:var(--surface-2)}
.master .portrait.noph{background:radial-gradient(90% 70% at 50% 30%,var(--wine),var(--surface-2))!important}
.master .portrait.noph::after{content:attr(data-i);position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
  font-family:var(--serif);font-style:italic;font-size:180px;color:var(--gold);opacity:.75}
.master .role{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--gold)}
.master h1{font-size:clamp(52px,6.4vw,92px);margin:14px 0 30px}
.master .bio p{color:var(--text-2);line-height:1.85;font-size:16.5px;margin-bottom:18px}
.master .serves{margin-top:34px}
.master .serves .k{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--text-3);margin-bottom:14px}
.master .btns{justify-content:flex-start}
.chip{display:inline-block;border:1px solid var(--line-2);border-radius:999px;padding:9px 18px;font-size:13.5px;
  margin:0 8px 8px 0;transition:all .25s}
.chip:hover{background:var(--gold);color:var(--gold-ink);border-color:var(--gold)}

/* ---------- PORTFOLIO FILTER ---------- */
.filters{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:0 auto 34px;max-width:960px;padding:0 20px}
.filters button{appearance:none;background:transparent;border:1px solid var(--line-2);border-radius:999px;color:var(--text-2);
  font-family:var(--sans);font-size:13px;font-weight:500;padding:9px 18px;cursor:pointer;transition:all .2s}
.filters button:hover{color:var(--text);border-color:var(--text)}
.filters button.active{background:var(--gold);color:var(--gold-ink);border-color:var(--gold)}

/* ---------- KALKULATOR ---------- */
#kalk{padding:140px 28px 180px;background:var(--bg);min-height:100vh}
.calc{max-width:900px;margin:44px auto 0}
.calc-cat{margin-bottom:12px;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:var(--surface)}
.calc-cat>summary{list-style:none;cursor:pointer;padding:22px 26px;font-family:var(--serif);font-size:24px;
  display:flex;justify-content:space-between;align-items:center}
.calc-cat>summary::-webkit-details-marker{display:none}
.calc-cat>summary::after{content:"+";color:var(--gold);font-size:22px;font-family:var(--sans)}
.calc-cat[open]>summary::after{content:"\2212"}
.calc-row{display:flex;align-items:center;gap:15px;padding:15px 26px;border-top:1px solid var(--line);cursor:pointer}
.calc-row:hover{background:var(--surface-2)}
.calc-row input{width:18px;height:18px;accent-color:var(--gold);cursor:pointer;flex:none}
.calc-row .cn{flex:1;font-size:15px}
.calc-row .cp{font-family:var(--serif);font-size:19px;white-space:nowrap;color:var(--gold)}
.calc-note{max-width:900px;margin:22px auto 0;color:var(--text-3);font-size:13px;text-align:center;line-height:1.6}
.calc-bar{position:fixed;left:0;right:0;bottom:0;z-index:95;background:rgba(12,10,9,.95);backdrop-filter:blur(12px);
  border-top:1px solid var(--line);padding:15px 28px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.calc-bar .sum{font-family:var(--serif);font-size:28px;line-height:1.1;color:var(--gold)}
.calc-bar .sum small{display:block;font-family:var(--sans);font-size:12px;color:var(--text-3);letter-spacing:.16em;text-transform:uppercase}
.calc-bar .cta{display:flex;gap:12px;align-items:center;flex:none}
.calc-bar .clear{background:none;border:0;color:var(--text-2);cursor:pointer;font-size:13px;font-family:var(--sans);
  text-decoration:underline;text-underline-offset:3px}
.calc-bar ~ .mcta{display:none!important}

/* ---------- LIGHTBOX ---------- */
.lb{position:fixed;inset:0;z-index:300;background:rgba(8,6,5,.95);display:none;align-items:center;justify-content:center}
.lb.open{display:flex}
.lb img{max-width:92vw;max-height:86vh;border-radius:12px}
.lb button{position:absolute;background:none;border:0;color:var(--text);cursor:pointer;line-height:1}
.lb .lb-close{top:18px;right:24px;font-size:38px}
.lb .lb-nav{top:50%;transform:translateY(-50%);font-size:48px;padding:12px 20px;opacity:.7}
.lb .lb-nav:hover{opacity:1}
.lb .lb-prev{left:6px}.lb .lb-next{right:6px}

/* ---------- SEARCH ---------- */
.s-box{position:fixed;inset:0;z-index:300;display:none;background:rgba(8,6,5,.82);backdrop-filter:blur(8px);padding:12vh 20px 20px}
.s-box.on{display:block}
body.search-open{overflow:hidden}
.s-panel{max-width:660px;margin:0 auto;background:var(--surface);border:1px solid var(--line-2);border-radius:var(--r);
  overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.s-head{display:flex;align-items:center;gap:12px;padding:18px 20px;border-bottom:1px solid var(--line);color:var(--text-2)}
.s-head input{flex:1;background:none;border:0;outline:none;color:var(--text);font-family:var(--sans);font-size:17px;min-width:0}
.s-head input::placeholder{color:var(--text-3)}
.s-head input::-webkit-search-cancel-button{display:none}
.s-close{background:none;border:0;color:var(--text-2);font-size:26px;line-height:1;cursor:pointer}
.s-close:hover{color:var(--text)}
.s-out{max-height:52vh;overflow-y:auto}
.s-row{display:grid;grid-template-columns:1fr auto auto;gap:6px 16px;align-items:baseline;padding:14px 20px;
  border-bottom:1px solid var(--line);transition:background .2s}
.s-row:hover{background:var(--surface-2)}
.s-name{grid-column:1;grid-row:1;color:var(--text);font-size:15px}
.s-cat{grid-column:1;grid-row:2;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--text-3)}
.s-dur{grid-column:2;grid-row:1;font-size:12px;color:var(--text-3);white-space:nowrap}
.s-price{grid-column:3;grid-row:1;color:var(--gold);font-size:14px;white-space:nowrap}
.s-none,.s-hint{padding:16px 20px;color:var(--text-3);font-size:12.5px;line-height:1.5}
.s-hint{border-top:1px solid var(--line)}
.s-box.has-results .s-hint{display:none}

/* ---------- TO TOP + MOBILE CTA ---------- */
.to-top{position:fixed;right:22px;bottom:22px;z-index:90;width:46px;height:46px;border-radius:50%;
  background:var(--surface-2);border:1px solid var(--line-2);color:var(--text);cursor:pointer;display:flex;
  align-items:center;justify-content:center;font-size:18px;opacity:0;pointer-events:none;transition:opacity .3s}
.to-top.show{opacity:1;pointer-events:auto}
.to-top:hover{background:var(--surface-3)}
.mcta{position:fixed;left:0;right:0;bottom:0;z-index:95;display:none;padding:12px 14px calc(12px + env(safe-area-inset-bottom));
  background:rgba(12,10,9,.94);backdrop-filter:blur(12px);border-top:1px solid var(--line);
  transform:translateY(110%);transition:transform .32s var(--ease)}
.mcta .btn{display:flex;width:100%}
body.past-hero .mcta{transform:none}

/* ---------- GIFT (zachowane na przyszlosc) ---------- */
.gift-wrap{max-width:1040px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;border:1px solid var(--line);
  border-radius:var(--r-lg);overflow:hidden}
.gift-body{padding:56px;background:var(--surface)}
.gift-art{background:url('/assets/emblem.png') center/56% no-repeat,radial-gradient(120% 120% at 30% 20%,var(--wine),var(--bg));min-height:240px}

/* ---------- REVEAL ---------- */
.reveal{transition:opacity .8s var(--ease),transform .8s var(--ease)}
.js .reveal{opacity:0;transform:translateY(24px)}
.js .reveal.in{opacity:1;transform:none}

/* ---------- FOCUS ---------- */
:focus-visible{outline:2px solid var(--gold);outline-offset:3px;border-radius:4px}

/* ---------- RESPONSIVE ---------- */
@media(max-width:1100px){
  .grid{grid-template-columns:repeat(2,1fr)}
  header nav{gap:20px}
  .rev-wrap{grid-template-columns:1fr;gap:40px}
  .f-grid{grid-template-columns:1fr 1fr}
}
@media(max-width:980px){
  header nav{display:none}
  header .nav-cta .btn{display:none}
  .burger{display:flex}
  header .lang-switch{display:none}
  .drawer .lang-switch{display:flex}
  section.block{padding:90px 0}
  .sh{grid-template-columns:1fr;gap:20px;margin-bottom:44px}
  .hx{align-items:flex-end}
  .hx-media{width:100%;height:68%;bottom:auto}
  .hx-media::after{inset:-2px 0;background:linear-gradient(0deg,var(--bg) 6%,rgba(12,10,9,.55) 45%,rgba(12,10,9,.2) 100%)}
  .hx-inner{padding:52vh 22px 60px}
  .split{grid-template-columns:1fr;gap:40px;padding:80px 22px}
  .split.rev .media{order:0}
  .split .media{aspect-ratio:4/3.4}
  .team{grid-template-columns:repeat(2,1fr);gap:14px}
  .faq-split{grid-template-columns:1fr;gap:34px}
  .faq-split .h2{position:static}
  .contact-grid{grid-template-columns:1fr}
  .master{grid-template-columns:1fr;gap:40px;padding-top:20px}
  .master .portrait{position:relative;top:0;max-width:520px}
  .ba-pair{grid-template-columns:1fr}
  .reviews{grid-template-columns:1fr}
  .rel-grid{grid-template-columns:1fr}
  .gallery .cols{column-count:3}
}
@media(max-width:760px){
  .mcta{display:block}
  /* na telefonie strzalka "do gory" zaslaniala karty; dolny pasek CTA wystarczy */
  .to-top{display:none}
  body{padding-bottom:76px}
  body:has(.calc-bar){padding-bottom:0}
}
@media(max-width:600px){
  .wrap{padding:0 18px}
  header{padding:16px 18px}
  header.solid{padding:12px 18px}
  header .brand img,header.solid .brand img{height:32px}
  .hx-inner{padding:48vh 18px 50px}
  .hx-sub{font-size:16px}
  .hx .btns .btn{flex:1 1 100%}
  .hx-proof{gap:16px}
  .hx-proof .num{font-size:38px}
  .ticker a{font-size:21px}
  .ticker a::after{margin:0 22px}
  .grid{grid-template-columns:repeat(2,1fr);gap:10px}
  .card .cap{padding:14px 14px 16px}
  .card h3{font-size:19px}
  .card .lead{display:none}
  .card .price{margin-top:10px;font-size:12px}
  .card .go{width:28px;height:28px}
  .card .tag{left:10px;top:10px;font-size:11px;padding:5px 9px}
  .team{grid-template-columns:1fr 1fr;gap:10px}
  .member .info{padding:14px 14px 16px}
  .member h4{font-size:20px}
  .member .role{font-size:12.5px}
  .member .chips{display:none}
  .team .member:last-child:nth-child(odd){grid-column:1 / -1}
  .team .member:last-child:nth-child(odd) .ph{aspect-ratio:16/9}
  .look-row a{width:170px}
  .rev-score .num{font-size:84px}
  .review{padding:22px}
  .review p{font-size:16.5px}
  .contact-card{padding:26px}
  .map,.map iframe{min-height:300px}
  .f-grid{grid-template-columns:1fr 1fr;gap:34px 20px}
  .f-grid>div:first-child,.f-grid>.col:last-child{grid-column:1 / -1}
  footer{padding:60px 0 28px}
  footer .bottom{margin-top:40px;flex-direction:column;gap:6px}
  .price-item{grid-template-columns:1fr auto;padding:18px 18px;gap:10px 16px}
  .price-item .book{grid-column:1 / -1}
  .price-item .book .btn{width:100%}
  .price-item .amt{font-size:21px}
  .gallery{padding:0 14px 20px}
  .gallery .cols{column-count:2;column-gap:10px}
  .gallery img{margin-bottom:10px}
  .lb .lb-nav{font-size:34px;padding:8px 12px}
  .calc-bar{flex-wrap:wrap;justify-content:center;text-align:center;gap:10px}
  .calc-bar .sum{width:100%}
  .gift-wrap{grid-template-columns:1fr}
  .cta-band{padding:100px 20px}
  .s-box{padding:8vh 12px 12px}
}

/* ---------- iPhone (critique 2026-12-05) ---------- */
@media(max-width:600px){
  /* cel dotyku >= 44px */
  .s-open,.burger{min-width:44px;min-height:44px;align-items:center;justify-content:center}
  .drawer .close{width:44px;height:44px;top:16px;right:14px}
  .share-row a,.share-row button,.chip,.filters button,footer .soc a{min-height:44px;display:inline-flex;align-items:center}
  .calc-bar .clear{min-height:44px;padding:0 8px}
  /* cennik: nazwa+cena w jednym wierszu, "Rezerwuj" pod cena, bez pelnej szerokosci */
  .price-item{grid-template-columns:1fr auto;gap:4px 14px;padding:16px 16px 12px}
  .price-item .amt{grid-column:2;grid-row:1;align-self:start;font-size:20px}
  .price-item .book{grid-column:2;grid-row:2;justify-self:end;align-self:end}
  .price-item .book .btn{width:auto;min-height:40px;padding:8px 0 8px 10px}
  .price-item .txt{grid-column:1;grid-row:1 / span 2}
  .price-item h3{font-size:19px}
  /* dlugi akapit wyrownany do lewej czyta sie latwiej */
  .intro-band{padding:44px 18px 10px;text-align:left}
  .intro-band p{font-size:17px}
  /* opinie: karuzela zamiast 6 kart w pionie */
  .reviews{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:0 -18px;padding:0 18px 8px;
    scrollbar-width:none}
  .reviews::-webkit-scrollbar{display:none}
  .review{flex:0 0 84%;scroll-snap-align:center}
  .split .media{aspect-ratio:4/3}
  .split{padding:56px 18px}
  .sh{margin-bottom:34px}
  section.block{padding:76px 0}
  .hx-media img{object-position:65% 40%}
}
@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  .js .reveal{opacity:1;transform:none;transition:none}
  .ticker-track,.look-row{animation:none}
  .mcta{transition:none}
}
"""
