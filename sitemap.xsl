<?xml version="1.0" encoding="UTF-8"?>
<!-- Renders sitemap.xml as a DP.SYS directory listing when opened in a browser.
     Search engines ignore this file; they read the raw XML. -->
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:sm="http://www.sitemaps.org/schemas/sitemap/0.9"
  exclude-result-prefixes="sm">
<xsl:output method="html" encoding="UTF-8" indent="no" doctype-system="about:legacy-compat"/>

<xsl:variable name="base" select="'https://vdpenaranda.github.io'"/>

<!-- Friendly names for known pages; anything else falls back to its path. -->
<xsl:template name="label">
  <xsl:param name="path"/>
  <xsl:choose>
    <xsl:when test="$path = '/'">Home · resume</xsl:when>
    <xsl:when test="$path = '/privacy.html'">Privacy notice</xsl:when>
    <xsl:when test="$path = '/imo/'">IMO · In my opinion</xsl:when>
    <xsl:when test="$path = '/imo/sara-duterte-verdict/'">IMO-001 · Fourteen of fourteen</xsl:when>
    <xsl:when test="$path = '/imo/desert-chant/'">IMO-002 · The voice that endures</xsl:when>
    <xsl:otherwise><xsl:value-of select="$path"/></xsl:otherwise>
  </xsl:choose>
</xsl:template>

<xsl:template match="/">
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="robots" content="noindex"/>
<title>Sitemap · Dave Peñaranda</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 fill=%27%233a4a78%27/%3E%3Ctext x=%2716%27 y=%2722%27 font-family=%27monospace%27 font-size=%2714%27 font-weight=%27700%27 fill=%27white%27 text-anchor=%27middle%27%3EDP%3C/text%3E%3C/svg%3E"/>
<link rel="stylesheet" href="/assets/fonts.css"/>
<script>(function(){var t=null;try{t=localStorage.getItem("dp-theme")}catch(e){}if(!t&amp;&amp;matchMedia("(prefers-color-scheme: dark)").matches)t="night";if(t)document.documentElement.setAttribute("data-theme",t)})()</script>
<style>
:root,[data-theme='paper']{--surface:#f4f1e8;--surface-raised:#fbfaf6;--ink:#17171c;--ink-muted:#5b5850;--line:#17171c;--line-soft:#c9c3b4;--titlebar:#3a4a78;--on-titlebar:#fff;--accent:#3a4a78;--select:#c97f62;--on-select:#17171c;--key:#ffff55;--on-key:#17171c;--focus:#3a4a78;--aura-1:#bcc6ea;--aura-2:#c9dccf;--aura-3:#eedcab;--dot:#17171c26;--shadow-window:6px 6px 0 0 #17171c,0 32px 64px -24px rgba(23,23,28,.28);--grain-blend:multiply;--grain-filter:none;--grain-opacity:.09}
[data-theme='night']{--surface:#101014;--surface-raised:#18181e;--ink:#ebe8de;--ink-muted:#9d9a90;--line:#ebe8de;--line-soft:#3a3a44;--titlebar:#46568a;--on-titlebar:#fff;--accent:#a9b4dc;--select:#d98f72;--on-select:#101014;--key:#ffff55;--on-key:#101014;--focus:#ffff55;--aura-1:#1b2452;--aura-2:#11383a;--aura-3:#3a2f17;--dot:#ebe8de1f;--shadow-window:6px 6px 0 0 #000,0 32px 64px -24px rgba(0,0,0,.6);--grain-blend:screen;--grain-filter:invert(1);--grain-opacity:.063}
:root{--font-mono:"IBM Plex Mono",ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace;--font-sans:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;--font-dot:"Doto",ui-monospace,monospace}
*{box-sizing:border-box}
html{color-scheme:light}
[data-theme='night']{color-scheme:dark}
html{min-height:100%;background:radial-gradient(circle,var(--dot) 1px,transparent 1.5px) 0 0/24px 24px,radial-gradient(55% 60% at 12% 8%,var(--aura-1),transparent 70%),radial-gradient(45% 55% at 88% 22%,var(--aura-3),transparent 72%),radial-gradient(60% 55% at 62% 100%,var(--aura-2),transparent 70%),var(--surface)}
body{margin:0;color:var(--ink);font-family:var(--font-sans);font-size:16px;line-height:26px;-webkit-font-smoothing:antialiased}
body::after{content:"";position:fixed;inset:0;pointer-events:none;opacity:var(--grain-opacity);mix-blend-mode:var(--grain-blend);filter:var(--grain-filter);
  background-image:url("data:image/svg+xml;utf8,&lt;svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'&gt;&lt;filter id='n'&gt;&lt;feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/&gt;&lt;feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.4 0'/&gt;&lt;/filter&gt;&lt;rect width='100%' height='100%' filter='url(%23n)'/&gt;&lt;/svg&gt;")}
a{color:var(--accent);text-underline-offset:3px}
:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.wrap{max-width:880px;margin:0 auto;padding:64px 24px}
.prompt{font-family:var(--font-mono);font-size:14px;color:var(--ink-muted);margin:0 0 16px}
.prompt b{color:var(--ink);font-weight:500}
.cursor{display:inline-block;width:.6em;height:1.1em;vertical-align:-.2em;background:var(--ink);animation:blink 1.06s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){.cursor{animation:none}}
h1{font-family:var(--font-dot);font-weight:800;font-size:56px;line-height:60px;letter-spacing:.02em;margin:0 0 8px}
.lead{font-size:17px;line-height:28px;color:var(--ink-muted);max-width:60ch;margin:0 0 40px}
.window{background:var(--surface-raised);border:2px solid var(--line);box-shadow:var(--shadow-window)}
.bar{display:flex;align-items:center;gap:8px;background:var(--titlebar);color:var(--on-titlebar);padding:0 8px;height:28px;font-family:var(--font-mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.bar .box{width:12px;height:12px;border:2px solid var(--on-titlebar)}
.bar .grow{flex:1}
.body{padding:24px;overflow-x:auto}
table{width:100%;border-collapse:collapse;font-family:var(--font-mono);font-size:14px;line-height:20px}
th{text-align:left;font-weight:500;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-muted);padding:0 16px 8px 0;border-bottom:1px solid var(--line);white-space:nowrap}
td{padding:10px 16px 10px 0;border-bottom:1px solid var(--line-soft);vertical-align:top}
td.n{color:var(--ink-muted);width:3ch}
td.d{white-space:nowrap;color:var(--ink-muted)}
td a{color:var(--ink);text-decoration:none;display:block}
td a small{display:block;color:var(--ink-muted);font-size:12px;word-break:break-all}
tr:hover td,tr:focus-within td{background:var(--select);color:var(--on-select)}
tr:hover td a small,tr:focus-within td a small,tr:hover td.n,tr:hover td.d{color:var(--on-select)}
tr:hover td:first-child,tr:focus-within td:first-child{padding-left:8px}
.keys{display:flex;flex-wrap:wrap;gap:16px;align-items:center;font-family:var(--font-mono);font-size:13px;line-height:20px;padding:8px 16px;border-top:1px solid var(--line);background:var(--surface-raised)}
kbd{font-family:var(--font-mono);font-size:12px;line-height:16px;font-weight:600;background:var(--key);color:var(--on-key);padding:1px 6px;border-radius:2px}
.keys a{color:var(--ink)}
.note{font-family:var(--font-mono);font-size:12px;color:var(--ink-muted);margin:24px 0 0}
@media (max-width:600px){h1{font-size:40px;line-height:44px}.wrap{padding:40px 16px}.body{padding:16px}th.d,td.d{display:none}}
</style>
</head>
<body>
<div class="wrap">
  <p class="prompt">C:\DP.SYS&gt; <b>dir sitemap.xml</b> <span class="cursor" aria-hidden="true"></span></p>
  <h1>Sitemap</h1>
  <p class="lead">Every public page on this site, with the date it last changed. Search engines read the raw XML; this view is for people.</p>
  <div class="window">
    <div class="bar"><span class="box" aria-hidden="true"></span><span class="grow">SITEMAP.XML</span><span><xsl:value-of select="count(sm:urlset/sm:url)"/> pages</span></div>
    <div class="body">
      <table>
        <thead><tr><th>#</th><th>Page</th><th class="d">Last changed</th></tr></thead>
        <tbody>
          <xsl:for-each select="sm:urlset/sm:url">
            <xsl:variable name="loc" select="normalize-space(sm:loc)"/>
            <xsl:variable name="path">
              <xsl:choose>
                <xsl:when test="starts-with($loc, $base)"><xsl:value-of select="substring-after($loc, $base)"/></xsl:when>
                <xsl:otherwise><xsl:value-of select="$loc"/></xsl:otherwise>
              </xsl:choose>
            </xsl:variable>
            <tr>
              <td class="n"><xsl:value-of select="format-number(position(), '00')"/></td>
              <td><a href="{$loc}"><xsl:call-template name="label"><xsl:with-param name="path" select="$path"/></xsl:call-template><small><xsl:value-of select="$path"/></small></a></td>
              <td class="d"><xsl:value-of select="normalize-space(sm:lastmod)"/></td>
            </tr>
          </xsl:for-each>
        </tbody>
      </table>
    </div>
    <div class="keys"><span><kbd>T</kbd> theme</span><span><kbd>H</kbd>&#160;<a href="/">home</a></span><span><a href="/sitemap.xml" download="sitemap.xml">raw xml</a></span></div>
  </div>
  <p class="note">DP.SYS · vdpenaranda.github.io</p>
</div>
<script>document.addEventListener("keydown",function(e){if(e.metaKey||e.ctrlKey||e.altKey||/input|textarea/i.test(e.target.tagName))return;var k=e.key.toLowerCase();if(k==="t"){var r=document.documentElement,n=r.getAttribute("data-theme")==="night"||(!r.getAttribute("data-theme")&amp;&amp;matchMedia("(prefers-color-scheme: dark)").matches)?"paper":"night";r.setAttribute("data-theme",n);try{localStorage.setItem("dp-theme",n)}catch(_){}}else if(k==="h"){location.href="/"}});</script>
</body>
</html>
</xsl:template>
</xsl:stylesheet>
