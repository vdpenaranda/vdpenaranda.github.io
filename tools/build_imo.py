#!/usr/bin/env python3
"""Builds imo/index.html, imo/sara-duterte-verdict/index.html, imo/desert-chant/index.html and imo/frieren-episode-one/index.html for vdpenaranda.github.io."""
import html, json, os, sys
# Repo root: first argument, or the folder above tools/ by default.
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

P = {  # projection code -> label, css var, default vote
    'lc': ('Likely convict', 'var(--v-lc)'),
    'nc': ('Lean convict', 'var(--v-nc)'),
    'sw': ('Swing', 'var(--v-sw)'),
    'na': ('Lean acquit', 'var(--v-na)'),
    'la': ('Likely acquit', 'var(--v-la)'),
}

# (id, name, bloc, alignment, factors, projection, vote in my call, rationale)
S = [
 ('hontiveros','Risa Hontiveros','maj','Majority · Akbayan opposition · term-limited 2028',
  'Long-time Duterte critic; pushed for the trial from the start.','lc','c','Ideology and record point the same way.'),
 ('pangilinan','Kiko Pangilinan','maj','Majority · Liberal · elected 2025',
  'Opposition base; voted to lower the threshold.','lc','c','Votes with his base.'),
 ('aquino','Bam Aquino','maj','Majority · KANP/Liberal · elected 2025',
  'Same base as Pangilinan.','lc','c','Votes with his base.'),
 ('lacson','Panfilo Lacson','maj','Majority leadership · Alyansa 2025',
  'Helped build the current majority; anti-corruption brand.','lc','c','A SALN case fits his record.'),
 ('sotto','Tito Sotto','maj','Senate President pro tempore · Alyansa 2025',
  'Was ousted as Senate President in May 2026 with minority-aligned votes.','lc','c','Leadership role plus a grudge.'),
 ('rtulfo','Raffy Tulfo','maj','Majority · independent · up for reelection 2028',
  'Rated the senator most likely to convict in the Pahayag survey.','lc','c','Populist anti-corruption brand matches national opinion.'),
 ('etulfo','Erwin Tulfo','maj','Majority · Alyansa 2025',
  'Filed the appeal that cut the threshold to 14; publicly rejected online claims of a ₱3B payoff to senator-judges.','lc','c','Led the threshold fight, so acquitting would make little sense.'),
 ('gatchalian','Sherwin Gatchalian','maj','Senate President · 2022 UniTeam-backed · term-limited',
  'Said in June that 16 votes were needed; reported undecided; votes last as Senate President.','nc','c','Defecting would undercut his own leadership.'),
 ('ejercito','JV Ejercito','maj','Majority · ran outside UniTeam in 2022 · up for reelection 2028',
  'Good-governance brand; up for reelection in 2028. Pahayag: 38% expect convict, 29% acquit.','nc','c','Brand pulls toward convict; reelection math is real.'),
 ('villanueva','Joel Villanueva','maj','Majority · independent, re-elected 2022 · term-limited',
  'Strong church-group base; rarely signals.','nc','c','Stays with the bloc unless his base pushes back.'),
 ('lapid','Lito Lapid','maj','Majority · Alyansa 2025',
  'Rarely speaks on the case; usually votes with whoever holds power.','nc','c','Likely follows leadership, but hard to read.'),
 ('zubiri','Migz Zubiri','maj','Majority leader · 2022 UniTeam-backed · Bukidnon · term-limited',
  'Rappler flags him as a swing: stay with the bloc or placate Mindanao.','sw','c','A real toss-up. I give the bloc the edge.'),
 ('mvillar','Mark Villar','maj','Majority, newest member · Nacionalista · up for reelection 2028',
  "Was Rodrigo Duterte's public works secretary; voted to lower the threshold; sister Camille sits in the minority.",'sw','a','Family ties outweigh one procedural vote, in my read.'),
 ('escudero','Chiz Escudero','maj','Presiding Officer · 2022 UniTeam guest · up for reelection 2028',
  'Ruled 16 votes; cast the only dissent when it became 14; still says 16 are needed. Voters split on how he will vote.','na','a','Most likely majority defector, on procedural grounds.'),
 ('go','Bong Go','min','Minority · DuterTen 2025 · PDP',
  "Rodrigo Duterte's closest aide; petitioned the Supreme Court against the 14-vote rule.",'la','a','Near-certain acquittal.'),
 ('padilla','Robin Padilla','min','Minority · PDP · up for reelection 2028',
  'Fellow petitioner; Mindanao base; 68% of Pahayag respondents expect him to acquit.','la','a','Near-certain acquittal.'),
 ('imarcos','Imee Marcos','min','Deputy minority leader · left Alyansa, Duterte-endorsed 2025',
  'Calls the case a plot to keep Duterte out of 2028; boycotted the threshold vote. The subject of the trojan-horse question in §04.','na','a','Still an acquittal in my read, but no longer a lock. See §04.'),
 ('acayetano','Alan Peter Cayetano','min','Minority leader · up for reelection 2028',
  'Ousted as Senate President in June; 62% of Pahayag respondents expect him to acquit.','la','a','Leads the acquittal bloc.'),
 ('pcayetano','Pia Cayetano','min','Minority · Alyansa 2025, now in the minority',
  "Moves with her brother; contested Escudero's election as presiding officer.",'la','a','Votes with her brother.'),
 ('cvillar','Camille Villar','min','Minority · Alyansa 2025, also endorsed by Duterte',
  'Argued the threshold should count all 24 senators, then sat out the vote; her brother Mark crossed to the majority.','na','a','Softest minority vote, but no sign she will convict.'),
]
# Roll call: alphabetical by surname; Gatchalian, as Senate President, votes last.
ORDER = ['aquino','acayetano','pcayetano','ejercito','escudero','go','hontiveros','lacson','lapid','imarcos','padilla','pangilinan',
         'sotto','etulfo','rtulfo','villanueva','cvillar','mvillar','zubiri','gatchalian']

e = html.escape

SECS = [('case','The case','CASE.TXT'),('threshold','The threshold','THRESHOLD.TXT'),('politics','The politics','POLITICS.TXT'),
        ('imee','The Imee question','TROJAN.LOG'),('simulator','Vote simulator','VOTE-SIM.EXE'),('senators','Senator by senator','SENATORS.DIR'),('verdict','My call','VERDICT.TXT'),('why','Why it matters','WHY.TXT'),('ps','Postscript','POSTSCRIPT.TXT'),('after','What it asks of us','AFTER.TXT')]
def sec(i, title_html):
    sid, short, fname = SECS[i-1]
    n = f'{i:02d}'
    return (f'<div class="imo-sec" id="{sid}">'
            f'<span class="dp-micro dp-folio dp-deco" aria-hidden="true">IMO-001 — {n}/{len(SECS):02d} — {fname}</span>'
            f'<h2 class="imo-h2"><span>{n}</span>{title_html}</h2></div>')
def corners():
    return ''
    return ('<span class="dp-cross dp-deco" style="left:-14px;top:-14px" aria-hidden="true"></span><span class="dp-cross dp-deco" style="right:-14px;top:-14px" aria-hidden="true"></span>'
            '<span class="dp-cross dp-deco" style="left:-14px;bottom:-14px" aria-hidden="true"></span><span class="dp-cross dp-deco" style="right:-14px;bottom:-14px" aria-hidden="true"></span>')

def chip(code):
    lab, var = P[code]
    h = ' class="h"' if code in ('nc', 'na') else ''
    return f'<span class="imo-chip"><i{h} style="--c:{var}"></i>{lab}</span>'

FAV = ("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 fill=%27%2317171c%27/%3E"
       "%3Ctext x=%2716%27 y=%2721%27 font-family=%27monospace%27 font-size=%2711%27 font-weight=%27700%27 fill=%27%23ffff55%27 text-anchor=%27middle%27%3EIMO%3C/text%3E%3C/svg%3E")

def head(title, desc, canon, og_type='website', extra=''):
    return f'''<!doctype html>
<html lang="en" data-theme="paper"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{e(title)}"><meta property="og:type" content="{og_type}"><meta property="og:url" content="{canon}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="https://vdpenaranda.github.io/assets/img/og-card.jpg"><meta name="twitter:card" content="summary_large_image">
{extra}<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#f4f1e8">
<link rel="icon" href="{FAV}">
<link rel="stylesheet" href="/assets/fonts.css">
<link rel="stylesheet" href="/assets/consent.css">
<link rel="stylesheet" href="/imo/imo.css">
<script>/* Analytics setup, same IDs as the main site. Consent Mode v2: everything starts denied until the visitor accepts (assets/consent.js). */
window.DP_ANALYTICS={{endpoint:'',ga4:'G-4C30247HSD',gtm:'GTM-52V7RNS5'}};
(()=>{{const c=window.DP_ANALYTICS,id=/^(G|GTM)-[A-Z0-9]+$/;window.dataLayer=window.dataLayer||[];
window.gtag=window.gtag||function(){{dataLayer.push(arguments)}};let ok=false;try{{ok=localStorage.getItem('dp-consent')==='granted'}}catch(e){{}}
gtag('consent','default',{{analytics_storage:ok?'granted':'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500}});
gtag('set','ads_data_redaction',true);
const add=src=>{{const s=document.createElement('script');s.async=true;s.src=src;document.head.appendChild(s)}};
if(id.test(c.gtm)){{dataLayer.push({{'gtm.start':Date.now(),event:'gtm.js'}});add('https://www.googletagmanager.com/gtm.js?id='+c.gtm)}}
if(id.test(c.ga4)){{gtag('js',new Date());gtag('config',c.ga4);add('https://www.googletagmanager.com/gtag/js?id='+c.ga4)}}}})();</script>
<script>(()=>{{let t=null;try{{t=localStorage.getItem("dp-theme")}}catch(e){{}};if(!t&&matchMedia("(prefers-color-scheme: dark)").matches)t="night";if(t)document.documentElement.dataset.theme=t}})()</script>
</head>'''

def menu(current):
    idx = ' aria-current="page"' if current == 'index' else ''
    return f'''<nav class="dp-menu dp-menu--float dp-menu--site" aria-label="IMO">
  <a class="dp-menu__brand" href="/imo/">DP.SYS/<b>IMO</b></a>
  <a class="dp-menu__item" href="/imo/"{idx}>All entries</a>
  <a class="dp-menu__item" href="/">← Back to DP.SYS</a>
  <span class="dp-menu__spacer"></span>
  <button type="button" class="imo-btnlink dp-mono" data-theme-toggle aria-label="Switch light or dark theme (T)">[T] Theme</button>
  <span class="dp-menu__status"><span class="dp-dot" style="background:var(--key);box-shadow:0 0 0 1px var(--line)"></span><span class="dp-menu__meter" data-meter>IMO · 000%</span></span>
  <span class="dp-menu__progress" aria-hidden="true" style="background:var(--key)"></span>
</nav>'''

def foot(code):
    return f'''<footer class="dp-footer">
  <span class="dp-micro">© 2026 Dave Peñaranda · DP.SYS / IMO</span>
  <span class="dp-micro">Opinions are mine. They are not advice and not my employer's.</span>
  <span class="dp-micro dp-footer__legal"><a href="/">Home</a> · <a href="/privacy.html">Privacy</a> · <button type="button" class="dp-linkbtn" data-consent-open>Cookie settings</button></span>
  <span class="dp-footer__code" aria-hidden="true"><span class="dp-barcode"></span><span class="dp-micro">{code} · EOF</span></span>
</footer>'''

COMMON_JS = r'''<script>
(()=>{const root=document.documentElement;
function flip(){const n=root.dataset.theme==="night"?"paper":"night";root.dataset.theme=n;try{localStorage.setItem("dp-theme",n)}catch(_){}}
document.querySelectorAll('[data-theme-toggle]').forEach(b=>b.addEventListener('click',flip));
document.addEventListener("keydown",e=>{if(e.metaKey||e.ctrlKey||e.altKey||/INPUT|TEXTAREA|SELECT|BUTTON/.test(e.target.tagName))return;if(e.key==="t"||e.key==="T")flip()});
const menu=document.querySelector('.dp-menu--site'),meter=document.querySelector('[data-meter]');
function upd(){const h=document.documentElement.scrollHeight-innerHeight,p=h>0?Math.min(1,Math.max(0,scrollY/h)):0;menu.style.setProperty('--scroll',p);if(meter)meter.textContent='IMO · '+String(Math.round(p*100)).padStart(3,'0')+'%'}
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd();})();
</script>
<script src="/assets/consent.js" defer></script>
<script src="/assets/cursor.js" defer></script>'''

# ─────────────────────────── ENTRY ───────────────────────────
rows = []
for bloc, label in (('maj', 'Majority bloc · 14 · needs all 14 to convict'), ('min', 'Minority bloc · 6 · one short of the 7 to acquit')):
    rows.append(f'<tr class="imo-group"><td colspan="4">{label}</td></tr>')
    for sid, name, b, al, fac, p, v, why in S:
        if b != bloc: continue
        rows.append(f'<tr id="s-{sid}"><td>{e(name)}</td><td>{e(al)}</td><td>{e(fac)}</td><td>{chip(p)}<br><span class="dp-muted" style="font-size:13px">{e(why)}</span></td></tr>')
TABLE = '\n'.join(rows)

SIM_DATA = json.dumps([{'id': s[0], 'n': s[1], 'b': s[2], 'al': s[3], 'f': s[4], 'p': s[5], 'v': s[6], 'w': s[7]} for s in S], ensure_ascii=False)
PLAB = json.dumps({k: v[0] for k, v in P.items()})

SOURCES = [
 ('Daily Guardian – Senate votes 15-4-1 to convict', 'https://www.dailyguardian.com.ph/blog/senate-votes-15-4-1-to-convict-vice-president-sara-duterte'),
 ('3News – Senate convicts Vice-President, removing her from office', 'https://3news.com/news/world/sara-duterte-convicted-senate-impeachment'),
 ('Philstar – Convicted, removed from office in historic vote', 'https://www.philstar.com/headlines/2026/12/17/2577479/sara-duterte-convicted-removed-office-historic-impeachment-vote'),
 ('Manila Times – Sara Duterte convicted (Dec 17)', 'https://www.manilatimes.net/2026/12/17/news/sara-duterte-convicted/2493290'),
 ('Manila Times – Escudero: guilty verdict means removal and disqualification', 'https://www.manilatimes.net/2026/12/17/news/escudero-guilty-verdict-means-removal-disqualification-from-public-office-for-duterte-14-votes-needed-for-conviction/2493228'),
 ('Rappler – How senator-judges voted', 'https://www.rappler.com/philippines/how-senator-judges-voted-sara-duterte-impeachment-trial/'),
 ('GMA – Senate reaches 14 votes to convict', 'https://www.gmanetwork.com/news/topstories/nation/1012946/senate-reaches-14-votes-to-convict-sara-duterte/story/'),
 ('Manila Bulletin – How vice presidential succession works', 'https://mb.com.ph/2026/12/10/how-does-vice-presidential-succession-work-in-the-philippines'),
 ('Tribune – Marcos seen picking new VP from House', 'https://tribune.net.ph/2026/12/09/marcos-seen-picking-new-vp-from-house'),
 ("SCMP – Marcos eyes 'pro-Philippines' successor", 'https://www.scmp.com/week-asia/politics/article/3377251/marcos-eyes-pro-philippines-successor-ahead-sara-dutertes-impeachment-ruling'),
 ('Rappler – Escudero votes to convict, cites SALN discrepancies', 'https://www.rappler.com/philippines/chiz-escudero-votes-convict-sara-duterte-saln-discrepancies/'),
 ('PNA – Pia Cayetano votes guilty despite objections to process', 'https://www.pna.gov.ph/article/pia-cayetano-votes-guilty-despite-objections-to-impeachment-process'),
 ('Tribune – Cayetano siblings split on the verdict', 'https://tribune.net.ph/2026/12/17/cayetanos-split-on-sara-impeach-vote'),
 ('Rappler – Emotional Zubiri casts crucial 14th vote', 'https://www.rappler.com/philippines/emotional-migz-zubiri-vote-convict-sara-duterte-impeachment-trial/'),
 ('Inquirer – Live updates, Dec 16', 'https://inquirer.net/499009/live-updates-sara-duterte-impeachment-trial-dec-16-2026'),
 ('Manila Times – Senate sets final week of trial', 'https://www.manilatimes.net/2026/12/12/news/senate-impeachment-court-sets-final-week-of-vp-duterte-trial/2488844'),
 ('Inquirer – Court amends threshold ruling', 'https://newsinfo.inquirer.net/2310048/senate-impeachment-court-reduces-conviction-threshold'),
 ('Rappler – Senate court lowers conviction threshold', 'https://www.rappler.com/philippines/senate-court-lowers-conviction-voting-threshold-duterte-impeachment-trial/'),
 ('GMA – Minority boycotts threshold vote', 'https://www.gmanetwork.com/news/topstories/nation/1003403/minority-senators-boycott-voting-for-vp-sara-s-conviction-threshold/story/'),
 ('Philstar – SC junks petitions on vote numbers', 'https://www.philstar.com/headlines/2026/12/10/2575815/sc-junks-petitions-vs-vp-impeach-vote-numbers'),
 ('Tribune – SC upholds Senate authority', 'https://tribune.net.ph/2026/12/11/sc-upholds-senate-authority-to-determine-votes-needed-to-convict-sara'),
 ('Gulf News – SC rejects challenges to vote rule', 'https://gulfnews.com/world/asia/philippines/philippine-supreme-court-rejects-challenges-to-sara-duterte-impeachment-vote-rule-1.500694311'),
 ('BusinessWorld – Motion to restore 16-vote threshold', 'http://bworldonline.com/the-nation/2026/12/15/801402/duterte-senators-ask-sc-to-restore-16-vote-impeachment-threshold/'),
 ("Philstar – Legarda won't appear at verdict", 'https://philstar.com/headlines/2026/12/16/2577227/legarda-wont-appear-sara-duterte-impeachment-verdict-spox'),
 ('Rappler – What if Bato, Loren show up?', 'https://www.rappler.com/philippines/dela-rosa-legarda-show-up-sara-duterte-impeachment-vote/'),
 ('Philstar – Verdict-day scenarios', 'https://www.philstar.com/headlines/2026/12/12/2576141/what-are-possible-scenarios-vp-sara-dutertes-impeachment-verdict-day'),
 ('Manila Times – Duterte refutes ₱817.87M', 'https://www.manilatimes.net/2026/12/04/news/%20/sara-duterte-faces-impeachment-court-to-refute-p81787m-unexplained-wealth-allegations/2483525'),
 ('VERA Files – Week 17: defense fails to counter ₱817M findings', 'https://verafiles.org/articles/week-17-sara-duterte-impeachment-trial-defense-fails-to-counter-p817-m-wealth-findings'),
 ('Rappler – Luistro\'s "ampaw" closing', 'https://rappler.com/philippines/luistro-compares-sara-duterte-ampaw-closing-arguments-impeachment-trial'),
 ('The Chronicle – Expert witness and aides worked for free', 'https://thechronicle.com.ph/expert-witness-aides-worked-for-free-on-vp-sara-wealth-probe/'),
 ('PNA – Prosecution challenges VP denial', 'https://www.pna.gov.ph/article/prosecution-challenges-vp-denial-of-p817-m-accounts'),
 ('Asia Daily – Revised SALN still short of bank balances', 'https://asiadaily.org/news/22361/'),
 ('GMA – VP confirms two US dollar accounts', 'https://www.gmanetwork.com/news/topstories/nation/1011667/vp-sara-duterte-confirms-two-us-dollar-bank-accounts/story/'),
 ('Manila Bulletin – Dollar accounts, wedding gifts, savings', 'https://mb.com.ph/2026/12/04/vp-sara-allows-disclosure-of-2-dollar-accounts-reveals-wedding-gifts-personal-savings'),
 ('Inquirer – Dollar accounts admitted after waiver', 'https://newsinfo.inquirer.net/2358628/vp-sara-dollar-accounts-admitted-as-impeach-case-evidence-after-waiver'),
 ('GMA – Court allows prosecution to drop 3 articles', 'https://www.gmanetwork.com/news/topstories/nation/1005756/senate-court-allows-prosecution-to-drop-3-impeachment-articles-vs-sara-duterte/story/'),
 ('Context.ph – Prosecutors withdraw 3 of 4 articles', 'https://context.ph/2026/10/13/prosecutors-withdraw-3-of-4-articles-in-vp-duterte-impeachment/'),
 ('Rappler – 14-person majority: who could flip?', 'https://www.rappler.com/newsbreak/inside-track/list-potential-swing-voters-senate-majority-sara-duterte-impeachment-trial/'),
 ("Manila Bulletin – The Senate's uncertain calculus", 'https://mb.com.ph/2026/12/13/inside-the-senates-uncertain-calculus-on-vp-saras-impeachment-trial-verdict'),
 ('Philstar – Verdict may turn on the last senators\' votes', 'https://www.philstar.com/headlines/2026/12/15/2576985/sara-duterte-verdict-may-turn-last-senators-vote-says-corona-trial-prosecutor'),
 ('Rappler – Impeachment court vote: what to expect', 'https://www.rappler.com/philippines/things-to-know-impeachment-court-vote-sara-duterte-trial/'),
 ('Manila Bulletin – Cayetano on the minority bloc', 'https://mb.com.ph/2026/10/08/alan-cayetano-senate-minority-blocs-duty-as-fiscalizers-oppositionist-remain-unchanged'),
 ('Khaleej Times – Senate leadership explainer', 'https://www.khaleejtimes.com/world/asia/explainer-philippine-senate-coup-new-majority-lame-duck-president-flood-control-scandal'),
 ('Manila Times – Reelection senators seen favoring acquittal', 'https://www.manilatimes.net/2026/12/15/news/national/reelection-senators-seen-favoring-vps-acquittal/2489808'),
 ('Manila Times – Filipinos split on expected verdict (Pahayag)', 'https://www.manilatimes.net/2026/12/14/news/filipinos-split-on-expected-verdict-in-vp-sara-impeachment-trial-survey/2489322'),
 ('DZRH – Tangere: 44% favor conviction', 'https://www.dzrh.com.ph/post/44percent-of-filipinos-favor-conviction-of-vp-sara-duterte-in-impeachment-trial-tangere-survey'),
 ('Manila Times – RPMD: nearly two-thirds favor conviction', 'https://www.manilatimes.net/2026/12/13/news/nearly-two-thirds-of-filipinos-favor-vp-sara-conviction-survey/2489094'),
 ('Manila Times – OCTA: support for conviction rises', 'https://www.manilatimes.net/2026/12/14/news/support-for-vp-saras-conviction-rises-to-44-survey/2489602'),
 ('Philstar – Separate vote on perpetual disqualification', 'https://www.philstar.com/headlines/2026/12/14/2576791/senate-court-may-vote-separately-saras-perpetual-disqualification-says-chiz'),
 ('Rappler – Names floated for VP if convicted', 'https://www.rappler.com/philippines/names-floated-vice-president-if-sara-duterte-convicted/'),
 ("Politiko – 'Sorry, you are a Marcos': Sara's swipe in front of Imee", 'https://politiko.com.ph/sorry-you-are-a-marcos-sara-takes-swipe-at-bongbongs-hold-on-power-in-front-of-imee/'),
 ('Tribune – Claire Castro calls out Imee for defending Sara', 'https://tribune.net.ph/2026/08/25/claire-calls-out-imee-for-defending-sara'),
 ("Inquirer – Palace: Imee's remarks meant to save VP Sara from trial", 'https://newsinfo.inquirer.net/2256063/imees-remark-vs-marcos-amdin-meant-to-save-vp-sara-from-trial-palace'),
 ("Inquirer – Palace rejects Imee's bribery claim", 'https://newsinfo.inquirer.net/2226196/palace-rejects-imees-claim-of-pressure-bribery-to-impeach-vp-sara-duterte'),
 ('Inquirer – Week 12 highlights (minority boycott of threshold vote)', 'https://newsinfo.inquirer.net/2312504/icymi-sara-duterte-impeachment-trial-week-12-highlights'),
 ("r/WhatIfPinas (Reddit) – What if Imee Marcos is actually a trojan horse? (user post, unverified)", 'https://www.reddit.com/r/WhatIfPinas/comments/1yl7bma/what_if_imee_marcos_is_actually_a_trojan_horse/'),
 ("The Freeman (Philstar) – Senator Imee's conspiracy theories (2025 column)", 'https://www.philstar.com/the-freeman/opinion/2025/09/12/2472282/senator-imees-conspiracy-theories'),
 ('Senate – Imee Marcos speech on voting to archive (2025)', 'http://web.senate.gov.ph/press_release/2025/0806_marcosi1.asp'),
 ('GMA – Erwin Tulfo, Cayetano trade barbs over "bribe" claims', 'https://www.gmanetwork.com/news/topstories/nation/1012233/nagmamarites-erwin-tulfo-alan-cayetano-trade-barbs-over-2027-budget-sara-duterte-trial-bribes/story/'),
 ('SunStar – Impeachment court dismisses ₱3B bribe-offer claims', 'https://www.sunstar.com.ph/manila/senate-impeachment-court-dismisses-claims-of-p3-b-bribe-offer-to-senator-judges'),
 ('GMA – Toby Tiangco: I received ₱5M after voting to impeach', 'https://www.gmanetwork.com/news/topstories/nation/1012758/toby-tiangco-i-received-p5-m-to-impeach-vp-sara/story/'),
 ('Inquirer – Palace: Marcos had no role in alleged ₱5M payout', 'https://newsinfo.inquirer.net/2358622/marcos-had-no-role-in-alleged-p5-m-impeach-sara-duterte-payout-palace'),
 ('Philippine Chronicle – Imee Marcos alleges incentives for pro-impeachment vote', 'https://philippinechronicle.com/imee-marcos-alleges-incentives-for-pro-impeachment-vote-vs-sara-duterte/'),
 ('GMA – Senators deny alleged ₱3B offer to influence vote', 'https://www.gmanetwork.com/news/topstories/nation/1012092/senators-deny-alleged-p3-b-offer-to-influence-vote-in-sara-duterte-trial/story/'),
 ('DZRH – Tulfo denies ₱3B payoff claim', 'https://www.dzrh.com.ph/post/tulfo-denies-peso3-billion-payoff-claim-involving-senator-judges-in-sara-duterte-trial'),
 ('Manila Bulletin – Tulfo, Cayetano trade barbs over alleged payoffs', 'https://mb.com.ph/2026/12/10/tulfo-cayetano-trade-barbs-over-budget-criticism-alleged-impeachment-payoffs'),
 ("SunStar Cebu – VP's claim the 2027 budget may 'reward' conviction votes", 'https://www.sunstar.com.ph/cebu/tell-it-to-sunstar-vps-claim-2027-budget-may-reward-conviction-votes-unfair'),
 ('Tribune – Tiangco admits receiving ₱5M after impeach count', 'https://tribune.net.ph/2026/12/15/tiangco-admits-receiving-p5m-after-impeach-count'),
 ('Philstar – Lawmakers deny perks for House vote', 'https://www.philstar.com/headlines/2026/05/10/2526863/lawmakers-deny-perks-house-vote-vs-vp-sara/amp/'),
 ('Inquirer – Gatchalian (June): 16 votes still needed to convict', 'https://newsinfo.inquirer.net/2244038/gatchalian-16-votes-still-needed-to-convict-sara-duterte'),
 ('GMA – Escudero respects SC decision, maintains 16 votes needed', 'https://www.gmanetwork.com/news/topstories/nation/1012370/escudero-respects-sc-decision-maintains-16-votes-needed-to-convict-sara-duterte/story/'),
 ('Philstar – What to watch: alphabetical roll call, Gatchalian last', 'https://www.philstar.com/headlines/2026/12/15/2576970/sara-dutertes-impeachment-trial-heads-toward-verdict-heres-what-watch'),
 ('Rappler – Timeline of the 2026 Senate leadership fight', 'https://www.rappler.com/philippines/senate-coups-gunshots-standoff-2026-mess/'),
 ('Manila Times – OCTA: online comments favor conviction (incl. October survey)', 'https://www.manilatimes.net/2026/12/14/news/national/online-comments-on-vp-sara-impeachment-trial-favor-conviction-octa/2489065'),
 ('Bilyonaryo – NBI vows to arrest dela Rosa, Legarda if they attend', 'https://bnc.bilyonaryo.com/nbi-vows-to-arrest-dela-rosa-legarda-if-they-attend-vp-sara-impeachment-vote/news/'),
 ("ABS-CBN – Ejercito not part of UniTeam (2022)", 'https://abs-cbn.com/news/03/18/22/jv-laments-not-being-part-of-uniteam-but-ok-with-campaigning-independently'),
 ("ABS-CBN – Sara Duterte endorsed Imee, Camille Villar (2025)", 'https://abs-cbn.com/news/nation/2025/4/21/sara-duterte-endorsed-imee-camille-villar-due-to-common-vision-for-prosperous-united-ph-0823'),
 ('Tribune – Imee says impeachment is part of a plot to extend Marcos rule', 'https://tribune.net.ph/2026/05/21/imee-bares-plot-to-extend-bbm-rule'),
 ('Philstar – Imee officially bolts Alyansa (2025)', 'https://www.philstar.com/headlines/2025/03/27/2431405/imee-officially-bolts-alyansa'),
 ("ABS-CBN – Sara Duterte endorses Imee Marcos' reelection (2025)", 'https://abs-cbn.com/news/nation/2025/4/14/sara-duterte-endorses-imee-marcos-senate-reelection-bid-1804'),
 ('Wikipedia – Alyansa para sa Bagong Pilipinas (2025 slate)', 'https://en.wikipedia.org/wiki/Alyansa_para_sa_Bagong_Pilipinas'),
 ('BusinessWorld – Marcoleta arrested over plunder charge', 'https://bworldonline.com/the-nation/2026/07/06/761288/duterte-ally-arrested-over-plunder-charge-ahead-of-impeachment-trial/'),
 ('GMA – Impeachment trial explainer and timeline', 'https://www.gmanetwork.com/news/topstories/specialreports/993688/sara-duterte-impeachment-trial-latest-news-timeline-what-you-need-to-know/story/'),
 ('Tribune – Mark Villar breaks with minority on threshold', 'https://tribune.net.ph/2026/09/23/mark-villar-breaks-with-minority-on-sara-conviction-threshold-imee-cites-pressure'),
 ('Rappler – A Villar split: Mark breaks ranks with Camille', 'https://www.rappler.com/newsbreak/inside-track/villar-split-why-mark-breaking-ranks-camille/'),
 ("Philstar – Chiz voted trial presider amid Cayetanos' objections", 'https://www.philstar.com/headlines/2026/07/06/2540251/escudero-voted-back-vp-trial-presider-amid-cayetanos-objections'),
]
SRC = '\n'.join(f'<li id="src-{i}"><a href="{u}" rel="noopener">{e(t)}</a></li>' for i, (t, u) in enumerate(SOURCES, 1))
def c(*needles):
    nums = []
    for nd in needles:
        hits = [i for i, (t, u) in enumerate(SOURCES, 1) if nd.lower() in t.lower()]
        assert len(hits) == 1, (nd, hits)
        nums.append(hits[0])
    nums = sorted(set(nums))
    return '<sup class="imo-cite">[' + ', '.join(f'<a href="#src-{n}" title="{e(SOURCES[n-1][0])}">{n}</a>' for n in nums) + ']</sup>'
SCITE = {
 'hontiveros':['14-person majority'], 'pangilinan':['14-person majority','lowers conviction threshold'], 'aquino':['14-person majority'],
 'lacson':['14-person majority','Senate leadership explainer'], 'sotto':['Senate leadership explainer'], 'rtulfo':['split on expected verdict'],
 'etulfo':['amends threshold ruling','Senators deny alleged','Tulfo denies'], 'gatchalian':['uncertain calculus','Gatchalian (June)','Gatchalian last'],
 'ejercito':['split on expected verdict','Reelection senators','not part of UniTeam'], 'villanueva':['14-person majority'], 'lapid':['14-person majority'],
 'zubiri':['14-person majority'], 'mvillar':['A Villar split','Mark Villar breaks'], 'escudero':['amends threshold ruling','maintains 16 votes','split on expected verdict'],
 'go':['SC junks petitions','Motion to restore'], 'padilla':['Motion to restore','split on expected verdict'],
 'imarcos':['plot to extend Marcos rule','Imee officially bolts','endorses Imee',"meant to save VP Sara",'Minority boycotts'],
 'acayetano':['Senate leadership explainer','split on expected verdict'], 'pcayetano':["Cayetanos' objections",'Minority boycotts'], 'cvillar':['A Villar split','Mark Villar breaks','endorsed Imee, Camille'],
}
rows = []
for bloc, label in (('maj', 'Majority bloc · 14 · needs all 14 to convict'), ('min', 'Minority bloc · 6 · one short of the 7 to acquit')):
    rows.append(f'<tr class="imo-group"><td colspan="4">{label}</td></tr>')
    for sid, name, b, al, fac, p, v, why in S:
        if b != bloc: continue
        rows.append(f'<tr id="s-{sid}"><td>{e(name)}</td><td>{e(al)}</td><td>{e(fac)}{c(*SCITE[sid])}</td><td>{chip(p)}<br><span class="dp-muted" style="font-size:13px">{e(why)}</span></td></tr>')
TABLE = '\n'.join(rows)

# Actual votes, Dec 17 (15-4-1).
ACTUAL = {sid: 'c' for sid in ORDER}
ACTUAL.update({'go': 'a', 'padilla': 'a', 'imarcos': 'a', 'cvillar': 'a', 'acayetano': 'x'})
VLAB = {'c': 'Guilty', 'a': 'Not guilty', 'x': 'Mistrial · abstain'}
SN = {sid: (name, v) for sid, name, b, al, fac, p, v, why in S}
def vcard(i, sid):
    name, mine = SN[sid]; act = ACTUAL[sid]
    short = name.replace('Panfilo', 'Ping').replace('Juan Miguel', 'Migz')
    hit = (mine == act)
    return (f'<li class="imo-vote imo-vote--{act}" data-v="{act}" data-n="{e(short)}"><span class="imo-vote__n dp-mono">{i:02d}</span>'
            f'<b class="imo-vote__name">{e(short)}</b><span class="imo-vote__v">{VLAB[act]}</span>'
            f'<span class="imo-vote__mine dp-mono" title="My projection">my call {"✓" if hit else "✗"}</span></li>')
VOTEGRID = '\n'.join(vcard(i, sid) for i, sid in enumerate(ORDER, 1))
VBAR = ''.join(f'<i class="{c}"></i>' for c in ['c'] * 15 + ['x'] + ['a'] * 4) + '<span class="imo-tick" style="left:calc(70% - 1px)"><span>← 14 to convict</span></span><span class="imo-tick imo-tick--r" style="left:calc(65% + 1px)"><span>7 to acquit →</span></span>'
MISSES = sum(1 for sid in ORDER if SN[sid][1] != ACTUAL[sid])

SLUG = '/imo/sara-duterte-verdict/'
CANON = 'https://vdpenaranda.github.io' + SLUG
TITLE = 'Fourteen of fourteen: my read on the Sara Duterte verdict · IMO · Dave Peñaranda'
DESC = 'The evidence favors the prosecution. The arithmetic favors the Vice President. My senator-by-senator read before the December 17, 2026 Senate vote, with an interactive vote simulator.'
LD = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": "Fourteen of fourteen: my read on the Sara Duterte verdict",
                 "datePublished": "2026-12-16", "dateModified": "2026-12-17", "author": {"@type": "Person", "name": "Dave Peñaranda", "url": "https://vdpenaranda.github.io/"},
                 "mainEntityOfPage": CANON, "isPartOf": {"@type": "Blog", "name": "IMO", "url": "https://vdpenaranda.github.io/imo/"}}, ensure_ascii=False)

entry = head(TITLE, DESC, CANON, 'article', f'<meta property="article:published_time" content="2026-12-16"><script type="application/ld+json">{LD}</script>\n') + f'''<body class="imo">
<a class="dp-btn" href="#main" style="position:absolute;left:-9999px" onfocus="this.style.left='16px';this.style.top='80px';this.style.zIndex=100" onblur="this.style.left='-9999px'">Skip to article</a>
<main id="page" class="dp-canvas dp-canvas--page"><div class="dp-page-dots" aria-hidden="true"></div>
<div class="dp-canvas" style="padding:0">
{menu('entry')}
</div>
<div class="imo-wrap" id="main">

<header class="imo-head">
  {corners()}
  <div class="imo-kicker"><span class="imo-stamp">in my opinion</span><span class="dp-micro dp-slash">Philippine politics</span><span class="dp-micro dp-slash">Entry 001</span><span class="imo-kicker__meta dp-deco" aria-hidden="true"><span class="dp-micro">ED. 16·XII·2026 / PRE-VERDICT</span><span class="dp-micro">14.6° N · 121.0° E</span><span class="dp-reg"></span></span></div>
  <h1 class="imo-title">Fourteen of fourteen: my read on the Sara Duterte verdict</h1>
  <p class="imo-dek">The evidence favors the prosecution. The arithmetic favors the Vice President. Here is my senator-by-senator read before the Senate votes on December 17.</p>
  <div class="imo-byline dp-micro"><span>By Dave Peñaranda</span><span>Written Dec 16, 2026, the day before the vote</span><span>~16 min read</span><span>Metro Manila · UTC+8</span><span class="dp-barcode" aria-hidden="true" style="margin-left:auto"></span></div>
</header>

<section class="imo-block imo-fig" aria-label="Bottom line">
  {corners()}
  <div class="dp-window">
    <div class="dp-window__bar"><span class="dp-window__title">BOTTOM-LINE.TXT</span><span class="dp-window__meta">4 FIGURES</span></div>
    <div class="dp-window__body" style="padding:0">
      <div class="imo-stats" style="border:0">
        <div class="imo-stat"><span class="dp-micro"><span class="dp-index">a</span> Votes needed to convict</span><span class="dp-numeral">14</span><p>Two-thirds of the 20 senators able to vote, rounded up.</p></div>
        <div class="imo-stat"><span class="dp-micro"><span class="dp-index">b</span> Majority bloc size</span><span class="dp-numeral">14</span><p>Conviction needs every one of them. Zero room for a defection.</p></div>
        <div class="imo-stat"><span class="dp-micro"><span class="dp-index">c</span> My projected tally</span><span class="dp-numeral">12–8</span><p>Guilty–not guilty. Two short of conviction.</p></div>
        <div class="imo-stat"><span class="dp-micro"><span class="dp-index">d</span> My odds of acquittal</span><span class="dp-numeral">~60%</span><p>Range 60–65%. A judgment call, not a prediction model output.</p></div>
      </div>
    </div>
  </div>
</section>

<nav class="imo-index" aria-label="On this page"><span class="dp-micro imo-index__h">INDEX</span><ol>
  <li><a href="#case">The case</a></li><li><a href="#threshold">Threshold</a></li><li><a href="#politics">Politics</a></li><li><a href="#imee">The Imee question</a></li>
  <li><a href="#simulator">Simulator</a></li><li><a href="#senators">Senators</a></li><li><a href="#verdict">My call</a></li><li><a href="#why">Why it matters</a></li><li><a href="#ps">Postscript</a></li><li><a href="#after">What it asks of us</a></li></ol><a class="dp-micro imo-index__src" href="#sources">Sources →</a></nav>

<article class="imo-prose">
<p class="imo-note"><b class="dp-mono" style="font-weight:600">Update, Dec 17.</b> The Senate convicted her, 15–4 with one abstention. My call below was wrong; <a href="#ps">the postscript</a> says where.{c("15-4-1")}</p>
<p class="imo-note"><b class="dp-mono" style="font-weight:600">Read this first.</b> No senator-judge has said how they will vote. Every projection below is my own reading of public records, statements and politics. I wrote this on December 16, 2026, before the verdict. If you are reading after December 17, the result is already known, and this page stays as written so you can see how my reasoning held up.</p>

<p>For most of this trial I assumed the question was whether the prosecution could prove its case. I no longer think that is the question. The evidence on the one remaining charge is strong. The defense never gave a full accounting of the money. And yet I think Vice President Sara Duterte is more likely than not to be acquitted, because <strong>conviction needs a 14–0 sweep of a 14-member majority</strong>. One defection is enough to save her.{c("amends threshold ruling","lowers conviction threshold")}</p>

{sec(1,'The case and the evidence')}
<p>The House filed four articles. On October 13, 2026, the prosecution withdrew three of them (confidential funds, bribery, and grave threats against the President, the First Lady and former Speaker Romualdez), and the court allowed it. What is left is <b>Article II</b>: culpable violation of the Constitution and betrayal of public trust, for amassing at least ₱817 million in unexplained wealth through undeclared assets and business interests she did not divest.{c("drop 3 articles","Prosecutors withdraw","Week 17")}</p>
<p>Dropping three articles was an all-or-nothing bet. It made the case cleaner and faster. It also gave the defense a talking point: if those charges were solid, why drop them?</p>

<h3 class="imo-h3">The prosecution's case</h3>
<ul>
<li><b>The forensic report.</b> Forensic accountant Alexander Cabrera put unexplained wealth at <b>₱817.87 million</b>, covering 2022–2025 records of Duterte and her husband, Manases Carpio. Counting other questioned assets, VERA Files reports it could pass <b>₱1.5 billion</b>. Cabrera and five assistants worked unpaid and he held his ground under cross-examination.{c("Week 17","refutes ₱817.87M","worked for free")}</li>
<li><b>The SALN gap.</b> Even her revised Statements of Assets, Liabilities and Net Worth don't match her bank balances.{c("Revised SALN")}</li>
<li><b>The burden.</b> Lead prosecutor Gerville Luistro argued she produced no documents for accounts in her or Carpio's name, and in closing called the defense <i>ampaw</i>: "hard on the outside, hollow on the inside."{c("ampaw","Prosecution challenges")}</li>
</ul>
<h3 class="imo-h3">The defense's case</h3>
<ul>
<li><b>Her testimony (Dec 4).</b> She said the estimate mixed her salary with her husband's private income and rested on wrong assumptions about accounts, property, firearms and business interests.{c("refutes ₱817.87M")}</li>
<li><b>The method.</b> Covered and suspicious transaction reports from the Anti-Money Laundering Council don't prove wrongdoing on their own. But the defense attacked the report without disputing the documents it was built on.{c("Week 17")}</li>
<li><b>The dollar accounts.</b> She disclosed two PSBank dollar accounts totaling about <b>US$14,600</b> (about $8,082 personal, about $6,542 joint, which she says are wedding gifts), and on <b>December 14</b> waived confidentiality over all her foreign-currency deposits. The court admitted the records.{c("confirms two US dollar","Dollar accounts, wedding","admitted after waiver")}</li>
</ul>

<figure class="imo-fig" id="fig-scale">
  {corners()}
  <div class="dp-window">
    <div class="dp-window__bar"><span class="dp-window__title">FIG. 1 · SCALE.DAT</span><span class="dp-window__meta">FIG 1/6</span></div>
    <div class="dp-window__body">
      <p class="dp-micro" style="margin:0 0 16px">What each side put on the table, in pesos, drawn to the same linear scale</p>
      <div class="imo-bars" role="img" aria-label="Bar chart. Prosecution upper estimate over 1.5 billion pesos; prosecution base figure 817.87 million pesos; disclosed dollar accounts about 0.85 million pesos, roughly one-thousandth of the base figure.">
        <div class="imo-bar" data-tip="<b>Over ₱1.5B</b>Cabrera's figure if other questioned assets and transactions are counted (VERA Files). An outer estimate, so it is hatched."><div class="imo-bar__lab"><b>Prosecution, wider estimate</b><small>incl. other questioned assets</small></div><div class="imo-bar__track"><span class="imo-bar__fill imo-bar__fill--est" style="width:100%"></span></div><span class="imo-bar__val">&gt; ₱1,500M</span></div>
        <div class="imo-bar" data-tip="<b>₱817.87M</b>Cabrera's base finding of unexplained wealth, 2022–2025. The figure in Article II."><div class="imo-bar__lab"><b>Prosecution, Article II</b><small>Cabrera forensic report</small></div><div class="imo-bar__track"><span class="imo-bar__fill" style="width:54.5%"></span></div><span class="imo-bar__val">₱817.87M</span></div>
        <div class="imo-bar" data-tip="<b>≈ ₱0.85M</b>US$14,624 in two PSBank accounts, converted at about ₱58 to the dollar (approximate). Disclosed under her Dec 14 waiver."><div class="imo-bar__lab"><b>Defense, dollar accounts</b><small>disclosed under Dec 14 waiver</small></div><div class="imo-bar__track"><span class="imo-bar__fill" style="width:.06%"></span><span class="imo-bar__zoom">← that sliver is it</span></div><span class="imo-bar__val">≈ ₱0.85M</span></div>
      </div>
    </div>
  </div>
  <figcaption class="imo-cap"><p>The dollar-account figure is US$14,624 converted at roughly ₱58/US$, so treat it as approximate. Hover or tap a bar for detail.</p><span class="dp-micro">Sources: VERA Files, Manila Times, GMA, Manila Bulletin{c("Week 17","refutes ₱817.87M","confirms two US dollar","Dollar accounts, wedding")}</span></figcaption>
</figure>

<p>That chart is the whole evidentiary problem for the defense in one picture. The waiver was good optics: small amounts, voluntarily disclosed. It does not touch the peso figures that make up the charge. <strong>On the evidence alone, I'd score this for the prosecution.</strong> But an impeachment is a political judgment wearing a judge's robe, and the evidence is not what decides it.</p>

{sec(2,'The threshold, and the four empty chairs')}
<ol class="imo-tl" style="margin-bottom:24px">
  <li><time>Jul 6</time><span>Presiding Officer Escudero rules conviction needs <b>16</b> votes: two-thirds of all 24 senators.{c("amends threshold ruling")}</span></li>
  <li><time>Sep 23</time><span>The court votes <b>13–1</b> to grant Sen. Erwin Tulfo's appeal: count only senators "legally and factually capable" of voting. Six minority senators boycott; Mark Villar breaks ranks to vote yes; Escudero is the lone dissent.{c("amends threshold ruling","lowers conviction threshold","Minority boycotts","Mark Villar breaks")}</span></li>
  <li><time>Dec 9</time><span>The Supreme Court, <b>9–5</b>, dismisses the challenges by Duterte, Padilla and Go: computing the threshold is the Senate's call. It does not rule the formula correct on the merits.{c("SC junks","SC upholds","SC rejects")}</span></li>
  <li><time>Dec 15</time><span>Duterte, Padilla and Go ask the Court to reconsider, restore 16 and issue a restraining order. Pending.{c("Motion to restore")}</span></li>
  <li aria-current="true"><time>Dec 17</time><span>The vote, 1 p.m.{c("Live updates","final week")}</span></li>
</ol>

<figure class="imo-fig" id="fig-threshold">
  {corners()}
  <div class="dp-window">
    <div class="dp-window__bar"><span class="dp-window__title">FIG. 2 · THRESHOLD.EXE</span><span class="dp-window__meta">FIG 2/6</span></div>
    <div class="dp-window__body">
      <div class="imo-calc">
        <div>
          <p class="dp-micro" style="margin:0 0 8px">Who is in the room on Dec 17? Flip a switch to bring a senator back.</p>
          <label class="imo-switch"><input type="checkbox" data-absent="bato"><b>Ronald "Bato" dela Rosa</b><small>In hiding since May under an ICC warrant; NBI would arrest him at the Senate.</small></label>
          <label class="imo-switch"><input type="checkbox" data-absent="legarda"><b>Loren Legarda</b><small>On medical leave abroad since August and facing a plunder arrest warrant; spokesperson says she won't attend.</small></label>
          <label class="imo-switch"><input type="checkbox" data-absent="jinggoy"><b>Jinggoy Estrada</b><small>Detained on plunder charges.</small></label>
          <label class="imo-switch"><input type="checkbox" data-absent="marcoleta"><b>Rodante Marcoleta</b><small>Detained on plunder charges.</small></label>
          <label class="imo-switch" style="border-bottom:0"><input type="checkbox" data-full><b>Use the old rule (all 24)</b><small>Escudero's July ruling, which the Supreme Court petitioners want back.</small></label>
        </div>
        <div class="imo-calc__out" aria-live="polite">
          <p class="imo-eq" data-eq>⅔ × <b>20</b> capable = 13.33 → round up</p>
          <div class="imo-big">
            <div><span class="dp-micro">To convict</span><span class="dp-numeral" data-need>14</span></div>
            <div><span class="dp-micro">To acquit</span><span class="dp-numeral" data-acq>7</span></div>
          </div>
          <div class="imo-seats" data-seats aria-hidden="true"></div>
          <ul class="imo-legend"><li><span class="imo-sw" style="background:var(--key)"></span>Votes needed to convict</li><li><span class="imo-sw" style="background:var(--ink)"></span>Other seats counted</li><li><span class="imo-sw" style="background:repeating-linear-gradient(45deg,var(--line-soft) 0 2px,transparent 2px 5px);border-style:dashed"></span>Not counted</li></ul>
          <p class="dp-micro" style="margin:16px 0 4px">Supreme Court, Dec 9</p>
          <div class="imo-court" role="img" aria-label="Supreme Court vote: 9 to dismiss, 5 dissenting"><i class="y"></i><i class="y"></i><i class="y"></i><i class="y"></i><i class="y"></i><i class="y"></i><i class="y"></i><i class="y"></i><i class="y"></i><i style="margin-left:12px"></i><i></i><i></i><i></i><i></i><span class="dp-micro imo-court__lab">9 dismiss · 5 dissent</span></div>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="imo-cap"><p>All four absent senators are counted as Duterte-friendly, so the rule change removed four likely acquittal votes along with two votes from the bar. If any of them shows up, the court decides that day whether they can vote. An abstention counts like a not-guilty vote: conviction needs 14 votes <i>for</i> it.</p><span class="dp-micro">Sources: Inquirer, Rappler, Philstar, Tribune{c("What if Bato","Legarda won't","NBI vows","Marcoleta arrested","explainer and timeline","scenarios")}</span></figcaption>
</figure>

{sec(3,'The politics')}
<p class="imo-pull"><span class="dp-micro imo-pull__tag" aria-hidden="true">PULL-QUOTE · 01</span>The whole case comes down to whether one senator in the majority breaks away.</p>
<p><b>The blocs.</b> Fourteen of the 20 participating senators sit in Senate President Gatchalian's majority; six in Alan Peter Cayetano's minority. The majority can convict only by voting as one. The minority alone is one vote short of the seven needed to acquit.{c("14-person majority","uncertain calculus","Cayetano on the minority")}</p>
<p><b>Leadership wars.</b> Sotto led the Senate until May 11, 2026, when Cayetano replaced him. Cayetano lasted 23 days. A 12-member group elected Gatchalian on June 3; Cayetano disputed their quorum and conceded on June 17, after Joel Villanueva joined a special session. When the trial opened on July 6, the court chose Escudero, not Gatchalian, to preside, by 12–8 over the Cayetanos' objections. This majority was built partly <i>around</i> the impeachment, so a vote against conviction is also a vote against the bloc.{c("Senate leadership explainer","Timeline of the 2026 Senate","Cayetanos' objections")}</p>
<p><b>Old loyalties.</b> Several majority senators won in 2022 on the Marcos–Duterte UniTeam slate, among them Zubiri, Gatchalian and Mark Villar; Escudero ran outside it as a guest candidate Sara Duterte endorsed. When the alliance split, most went with the administration. Some kept personal ties: Mark Villar was Rodrigo Duterte's public works secretary.{c("14-person majority","A Villar split")}</p>
<p><b>The 2025 slates.</b> From the administration's Alyansa slate, Sotto, Lacson, Erwin Tulfo, Lapid, Pia Cayetano and Camille Villar won, though the last two later crossed to the Duterte-friendly minority. Go won on the DuterTen slate (dela Rosa and Marcoleta did too, and both are now absent). Imee Marcos left Alyansa and won with Duterte's endorsement. Aquino and Pangilinan won as the liberal opposition.{c("Alyansa para sa","Imee officially bolts","endorses Imee","A Villar split","Cayetanos' objections")}</p>
<p><b>Mindanao.</b> In the Pahayag survey, 55% of Mindanao respondents expect acquittal and only 16% expect conviction. For senators with Mindanao bases (Zubiri in Bukidnon, Go, Padilla), a guilty vote can read back home as Manila turning on one of its own.{c("split on expected verdict")}</p>
<p><b>2028.</b> Conviction brings perpetual disqualification and removes the opposition's strongest presidential candidate. Escudero says disqualification may get its own vote. Among senators up for reelection, voters most link Padilla and Cayetano with acquittal and Raffy Tulfo and Ejercito with conviction; Escudero splits them. Names are already being floated for Vice President if she falls, which gives some senators a personal stake.{c("perpetual disqualification","Reelection senators","Names floated")}</p>

<figure class="imo-fig" id="fig-polls">
  {corners()}
  <div class="dp-window">
    <div class="dp-window__bar"><span class="dp-window__title">FIG. 3 · POLLS.DAT</span><span class="dp-window__meta">FIG 3/6</span></div>
    <div class="dp-window__body">
      <ul class="imo-legend" style="margin-bottom:16px"><li><span class="imo-sw" style="background:var(--v-lc)"></span>Convict</li><li><span class="imo-sw" style="background:var(--v-sw)"></span>Undecided / other</li><li><span class="imo-sw" style="background:var(--v-la)"></span>Acquit</li><li><span class="imo-sw" style="background:repeating-linear-gradient(135deg,var(--v-sw) 0 3px,transparent 3px 7px)"></span>Not reported</li></ul>
      <div class="imo-bars imo-polls">
        <div class="imo-bar" data-tip="<b>RPMD Foundation · Dec 5–10</b>65.8% convict · 9.7% undecided · 24.5% acquit. Question: what should the Senate do?"><div class="imo-bar__lab"><b>RPMD</b><small>Dec 5–10 · should the Senate…</small></div><div class="imo-stack"><span class="c" style="flex:65.8">65.8</span><span class="o" style="flex:9.7"></span><span class="a" style="flex:24.5">24.5</span></div></div>
        <div class="imo-bar" data-tip="<b>Tangere · Dec 6–8 · n=1,400</b>44% convict · 29% acquit · 27% other. 61% said her answers were unclear."><div class="imo-bar__lab"><b>Tangere</b><small>Dec 6–8 · n=1,400 · favor…</small></div><div class="imo-stack"><span class="c" style="flex:44">44</span><span class="o" style="flex:27">27</span><span class="a" style="flex:29">29</span></div></div>
        <div class="imo-bar" data-tip="<b>OCTA Research · Tugon ng Masa, October 2026</b>37% convict · 31% acquit · 32% other."><div class="imo-bar__lab"><b>OCTA</b><small>October · favor…</small></div><div class="imo-stack"><span class="c" style="flex:37">37</span><span class="o" style="flex:32">32</span><span class="a" style="flex:31">31</span></div></div>
        <div class="imo-bar imo-bar--sep" data-tip="<b>Pahayag (Publicus Asia) · Dec 5–7 · n=1,549 registered voters</b>Asked what people EXPECT, not what they want: 38% expect conviction, 35% expect acquittal."><div class="imo-bar__lab"><b>Pahayag, national</b><small>Dec 5–7 · n=1,549 · expect…</small></div><div class="imo-stack"><span class="c" style="flex:38">38</span><span class="o" style="flex:27">27</span><span class="a" style="flex:35">35</span></div></div>
        <div class="imo-bar" data-tip="<b>Pahayag · Mindanao respondents</b>16% expect conviction, 55% expect acquittal."><div class="imo-bar__lab"><b>Pahayag, Mindanao</b><small>same survey · expect…</small></div><div class="imo-stack"><span class="c" style="flex:16">16</span><span class="o" style="flex:29">29</span><span class="a" style="flex:55">55</span></div></div>
      </div>
    </div>
  </div>
  <figcaption class="imo-cap"><p>Every poll leans toward conviction nationally. The bottom two rows ask a different question (what people expect, not what they want), and Mindanao flips hard the other way. Senators who need that regional vote notice.</p><span class="dp-micro">Sources: Manila Times, DZRH{c("RPMD","Tangere","OCTA: support","OCTA: online","split on expected verdict")}</span></figcaption>
</figure>

<p><b>The wildcards.</b> Money claims hang over the vote, and none has been proven against a senator. Vloggers claimed senator-judges were being paid through the 2027 national budget to convict, with ₱3 billion each the figure in the reports{c('Senators deny alleged','Tulfo denies','Tulfo, Cayetano trade barbs over alleged')}, and the Vice President herself suggested the budget could reward conviction votes{c("SunStar Cebu")}. Sen. Erwin Tulfo raised the claims on the floor to call them false, Senate President Gatchalian and other senators denied any offer, and the court said it would ignore them{c('Erwin Tulfo, Cayetano trade barbs','dismisses ₱3B','Senators deny alleged')}. On the House side, Rep. Toby Tiangco said on December 15 that he received two ₱2.5 million checks after voting to impeach; he hasn't said who sent them, and the Palace denies any role{c('Toby Tiangco: I received','Tiangco admits','Marcos had no role')}. The Supreme Court motion is still pending{c('Motion to restore')}. An absent senator could walk in{c('What if Bato')}.</p>

{sec(4,'The Imee question: trojan horse?')}
<p class="imo-note"><b class="dp-mono" style="font-weight:600">Rumor flag.</b> This section starts from a post on Philippine Reddit, not from reporting.{c("r/WhatIfPinas")} I can't verify who is saying it or how widely it's believed, and I'm not presenting it as fact. I'm including it because it points at a real gap in the math.</p>
<p>The theory goes like this: Imee Marcos's loud defense of the Vice President is cover, and when the roll is called she'll side with her family, not with the Dutertes. Call it the trojan horse theory. A 2025 opinion column in The Freeman reached for the same image. I don't buy it, but I don't dismiss it either, because <strong>hers is the one minority vote that could flip and change the outcome</strong>.{c("The Freeman")}</p>

<figure class="imo-fig" id="fig-imee">
  {corners()}
  <div class="dp-window">
    <div class="dp-window__bar"><span class="dp-window__title">FIG. 4 · TROJAN.LOG</span><span class="dp-window__meta"><span class="imo-meta-n">FIG 4/6 · </span>UNVERIFIED</span></div>
    <div class="dp-window__body">
      <div class="imo-ledger">
        <div><p class="dp-micro imo-ledger__h"><span class="dp-index">+</span> Why people suspect it</p><ul class="dp-list">
          <li><b>She's still a Marcos.</b> Whatever her feud with her brother, a Duterte presidency in 2028 isn't obviously good for her family's name or future.</li>
          <li><b>Friction on the record.</b> On day 49 of the trial, Duterte told senator-judge Imee that once a Marcos is in power, he doesn't step down. That's not how you talk to a sure vote.{c("Sorry, you are a Marcos")}</li>
          <li><b>A procedural exit.</b> Her 2025 vote to archive the case rested on obeying the Supreme Court, not on loyalty. A senator who argues from procedure can switch sides and still sound consistent.{c("speech on voting to archive")}</li>
        </ul></div>
        <div><p class="dp-micro imo-ledger__h"><span class="dp-index">−</span> Why I doubt it</p><ul class="dp-list">
          <li><b>She boycotted the threshold vote</b> on Sep 23 with the rest of the minority.{c("Minority boycotts","Week 12")}</li>
          <li><b>The Palace says she's defending Duterte.</b> Press officer Claire Castro has said Imee's attacks on the administration are meant to save the Vice President from trial.{c("Claire Castro calls out","meant to save VP Sara")}</li>
          <li><b>She accused the administration</b> in May of pressuring and paying House members to back the impeachment, naming ₱5 million in cash among the perks. The Palace denied it. On December 15, Rep. Toby Tiangco said he got ₱5 million in checks after his vote, the first account that matches her figure, though who paid is still unknown. That's an attack on her brother's camp, not cover for it.{c("rejects Imee's bribery","alleges incentives","Lawmakers deny perks","Toby Tiangco: I received","Marcos had no role")}</li>
          <li><b>It would burn her only base.</b> She won in 2025 with Duterte's endorsement after leaving Alyansa. Her break with her brother is her brand now.{c("Imee officially bolts","endorses Imee")}</li>
        </ul></div>
      </div>
      <div class="imo-what">
        <p class="dp-micro" style="margin:0 0 10px">What an Imee flip does to the count</p>
        <div class="imo-what__row"><span class="dp-mono">My call, Imee stays</span><span class="imo-what__score">12–8</span><span class="imo-verdict__call" data-k="a">Acquitted</span></div>
        <div class="imo-what__row"><span class="dp-mono">My call, Imee votes guilty</span><span class="imo-what__score">13–7</span><span class="imo-verdict__call" data-k="a">Acquitted</span></div>
        <div class="imo-what__row"><span class="dp-mono">Only Escudero breaks, Imee votes guilty</span><span class="imo-what__score">14–6</span><span class="imo-verdict__call" data-k="c">Convicted</span></div>
      </div>
    </div>
  </div>
  <figcaption class="imo-cap"><p>An Imee flip doesn't convict on its own under my baseline, because Escudero and Mark Villar still break away. But it exactly cancels one majority defection. That's the scenario where this theory decides the case. Try it in Fig. 5 with the "Trojan horse" preset.</p><span class="dp-micro">Sources: Politiko, Tribune, Inquirer, The Freeman, r/WhatIfPinas{c("Sorry, you are a Marcos","Claire Castro calls out","rejects Imee's bribery","The Freeman","r/WhatIfPinas")}</span></figcaption>
</figure>
<p><b>My adjustment.</b> I'm moving her from <i>likely acquit</i> to <i>lean acquit</i>. I still expect a not-guilty vote. But she's the only senator outside the majority whose vote I'd call less than certain, and if the majority loses exactly one member, she's the replacement that would matter.</p>
</article>

<section class="imo-block" aria-label="Vote simulator">
  {sec(5,'Run the vote yourself')}
  <figure class="imo-fig" id="fig-sim" style="margin-top:0">
  {corners()}
  <div class="dp-window">
    <div class="dp-window__bar"><span class="dp-window__title">FIG. 5 · VOTE-SIM.EXE</span><span class="dp-window__meta"><span class="imo-meta-n">FIG 5/6 · </span>20 SEATS</span></div>
    <div class="dp-window__body">
      <div class="imo-sim__tools" role="group" aria-label="Scenarios">
        <span class="dp-micro">Load</span>
        <button type="button" class="dp-btn" data-preset="mine" aria-pressed="true">My call (12–8)</button>
        <button type="button" class="dp-btn" data-preset="hold">Majority holds</button>
        <button type="button" class="dp-btn" data-preset="chiz">Only Escudero breaks</button>
        <button type="button" class="dp-btn" data-preset="three">Escudero + Villar + Zubiri</button>
        <button type="button" class="dp-btn" data-preset="trojan">Trojan horse</button>
        <span class="dp-menu__spacer" style="flex:1"></span>
        <button type="button" class="dp-btn dp-btn--primary" data-roll>▶ Play roll call</button>
      </div>
      <div class="imo-blocs">
        <div><p class="imo-bloc__h dp-micro"><span>Majority · Gatchalian</span><span data-count="maj"></span></p><div class="imo-grid" data-bloc="maj"></div></div>
        <div><p class="imo-bloc__h dp-micro"><span>Minority · Cayetano</span><span data-count="min"></span></p><div class="imo-grid" data-bloc="min" style="grid-template-columns:repeat(2,minmax(0,1fr))"></div></div>
      </div>
      <div class="imo-tally">
        <div class="imo-tally__bar" data-tally aria-hidden="true"></div>
        <div class="imo-verdict"><span class="imo-verdict__score" data-score aria-live="polite">12–8</span><span class="imo-verdict__call" data-call>Acquitted</span></div>
        <p class="imo-roll" data-rolltext>Click a senator to cycle their vote: guilty → not guilty → abstain.</p>
      </div>
      <ul class="imo-legend" style="margin-top:16px">
        <li><span class="imo-sw" style="background:var(--v-lc)"></span>Likely convict</li><li><span class="imo-sw" style="background:var(--v-nc);background-image:repeating-linear-gradient(45deg,var(--hatch) 0 1px,transparent 1px 4px)"></span>Lean convict</li><li><span class="imo-sw" style="background:var(--v-sw)"></span>Swing</li><li><span class="imo-sw" style="background:var(--v-na);background-image:repeating-linear-gradient(45deg,var(--hatch) 0 1px,transparent 1px 4px)"></span>Lean acquit</li><li><span class="imo-sw" style="background:var(--v-la)"></span>Likely acquit</li>
      </ul>
    </div>
  </div>
  <figcaption class="imo-cap"><p>The colored edge on each card is my projection; the label underneath is the vote you've set. Roll call goes alphabetically by surname, with Gatchalian voting last as Senate President{c("Gatchalian last","what to expect")}. The full reasoning for each senator is in the table below.</p><span class="dp-micro">Projections: mine</span></figcaption>
  </figure>
</section>

<article class="imo-prose">
{sec(6,'Senator by senator')}
<p>How I read each of the 20, grouped by bloc. The chip is my projection; the line under it is why.</p>
</article>
<section class="imo-block imo-fig" aria-label="Senator table" style="margin-top:0">
  {corners()}
  <div class="dp-window"><div class="dp-window__bar"><span class="dp-window__title">SENATORS.DIR</span><span class="dp-window__meta">20 FILES</span></div>
  <div class="dp-window__body imo-scroll"><table class="imo-table">
  <thead><tr><th style="width:15%">Senator</th><th style="width:25%">Alignment &amp; slates</th><th style="width:33%">Key factors</th><th>Projection</th></tr></thead>
  <tbody>
{TABLE}
  </tbody></table></div></div>
</section>

<article class="imo-prose">
{sec(7,'My call')}
<p>Adding it up: 7 likely convict, 4 lean convict, 2 swing, 3 lean acquit (now including Imee), 4 likely acquit. My single most likely outcome is <strong>12 guilty, 8 not guilty: acquitted, two votes short</strong>. I put acquittal at roughly 60–65%.</p>
<div class="imo-scen">
  <div class="dp-window dp-window--sm"><div class="dp-window__bar"><span class="dp-window__title">A · 13–7</span></div><div class="dp-window__body"><span class="imo-odds">Most likely single path</span><p>Acquittal by one defection. Escudero breaks alone, probably on procedural grounds.</p></div></div>
  <div class="dp-window dp-window--sm"><div class="dp-window__bar"><span class="dp-window__title">B · 11–9 / 12–8</span></div><div class="dp-window__body"><span class="imo-odds">Plausible</span><p>Acquittal with room to spare. Escudero plus Mark Villar and/or Zubiri.</p></div></div>
  <div class="dp-window dp-window--sm"><div class="dp-window__bar"><span class="dp-window__title">C · 14–6</span></div><div class="dp-window__body"><span class="imo-odds">~35–40%</span><p>Conviction. The whole majority holds, Escudero included. Or one defects and Imee crosses over (the trojan horse case).</p></div></div>
  <div class="dp-window dp-window--sm"><div class="dp-window__bar"><span class="dp-window__title">D · Procedural upset</span></div><div class="dp-window__body"><span class="imo-odds">Low</span><p>A Supreme Court TRO restoring 16, or dela Rosa or Legarda is allowed to vote. One returnee keeps the bar at 14 of 21 but adds a likely not-guilty vote; two make it 15 of 22. All of these favor acquittal.{c("What if Bato","SC junks","scenarios")}</p></div></div>
</div>
<p style="margin-top:24px">If she is convicted, expect a separate vote on perpetual disqualification and a Supreme Court challenge either way.{c("perpetual disqualification")}</p>

<h3 class="imo-h3">The five who decide it</h3>
<ol class="imo-swing">
<li><span><b>Chiz Escudero.</b> The only majority member who dissented on the threshold, and he still says 16 votes are needed. Watch whether he frames his vote around that dispute.{c("amends threshold ruling","last senators' votes")}</span></li>
<li><span><b>Mark Villar.</b> Duterte family ties against his vote to lower the threshold.{c("A Villar split","Mark Villar breaks")}</span></li>
<li><span><b>Migz Zubiri.</b> His Mindanao base against his majority leadership role.{c("14-person majority")}</span></li>
<li><span><b>Sherwin Gatchalian.</b> Votes last. If it's sitting at 13, his own June case for 16 makes him the one to watch.{c("uncertain calculus","Gatchalian (June)","Gatchalian last")}</span></li>
<li><span><b>JV Ejercito.</b> A good-governance brand against reelection math.{c("14-person majority","Reelection senators")}</span></li>
<li><span><b>Wildcard: Imee Marcos.</b> The only minority vote I'd call less than certain. She can't convict alone, but she can cancel one defection.</span></li>
</ol>
<p><b>What I'll be watching on the 17th.</b> The roll call is alphabetical, so Escudero votes early. If he breaks, conviction needs every other majority vote, and the real tells come late: the V-to-Z stretch (Villanueva, Mark Villar, Zubiri) and then Gatchalian, who votes last.{c("Gatchalian last","last senators' votes")}</p>

{sec(8,'Why this matters beyond the 20 votes')}
<p>Tomorrow, 20 senators decide whether the second-highest official in the land has to answer for wealth the prosecution says she can't explain: ₱817.87 million, by its forensic accountant's count.{c("refutes ₱817.87M","Week 17")} The vote will feel like it belongs to them. It doesn't. Public office is a public trust, and impeachment is the one tool the Constitution gives us to make the powerful explain themselves while they still hold office. If it only works when the numbers suit whoever controls the Senate, it isn't accountability; it's politics with a gavel. That holds whether you believe the Vice President is guilty or that she's being targeted. Either way, the verdict tells us whether our institutions can weigh evidence on its merits, or whether every question of public trust will be settled by alliances drawn up for 2028.</p>
<p>That's why talking about it matters: at the dinner table, on social media, in the comment sections we usually scroll past. Senators are politicians, and politicians count. In one December poll, 61% of respondents said the Vice President's answers were unclear.{c("Tangere")} When people can't get a clear story, a vote can turn on loyalty instead of evidence. When they read the reports, follow the money, and ask their senators how they'll vote and why, a roll call becomes something a senator has to defend later. Whatever happens on December 17, the habit of paying attention is the part we keep. Every official who comes after will be watching to see whether we did.</p>

{sec(9,'Postscript, December 17: I was wrong')}
<p>The Senate convicted Vice President Sara Duterte on the one remaining charge, unexplained wealth. The vote was <strong>15 guilty, 4 not guilty, 1 abstention</strong>, one more than the 14 needed. Senate President Gatchalian voted last and cast the fifteenth guilty vote. She was removed from office and, following the precedent of the 2012 Corona trial, permanently barred from public office.{c("15-4-1","removing her from office","Convicted, removed","guilty verdict means removal")} Early reports put the count at 14–4–1; later reports account for all 20 senators.{c("Sara Duterte convicted (Dec 17)")}</p>

<figure class="imo-fig" id="fig-votes">
  <div class="dp-window">
    <div class="dp-window__bar"><span class="dp-window__title">FIG. 6 · VERDICT.LOG</span><span class="dp-window__meta"><span class="imo-meta-n">FIG 6/6 · </span>15–4–1</span></div>
    <div class="dp-window__body">
      <p class="dp-micro" style="margin:0 0 12px">How the 20 voted, in roll-call order · 14 needed to convict</p>
      <div class="imo-sim__ctl"><button type="button" class="dp-btn dp-btn--primary" data-vroll>▶ Replay the roll call</button></div>
      <div class="imo-tally" style="margin-top:0">
        <div class="imo-tally__bar" data-vbar aria-hidden="true">{VBAR}</div>
        <div class="imo-verdict"><span class="imo-verdict__score" data-vscore aria-live="polite">15–4</span><span class="imo-verdict__call" data-vcall data-k="c">Convicted</span></div>
        <p class="imo-roll" data-vtext>15 guilty, 4 not guilty, 1 abstention. Press replay to watch it unfold, vote by vote.</p>
      </div>
      <ol class="imo-votes" data-votes>
{VOTEGRID}
      </ol>
      <p class="dp-micro imo-votes__out">Did not vote (excluded from the count): Ronald dela Rosa · Jinggoy Estrada · Loren Legarda · Rodante Marcoleta</p>
    </div>
  </div>
  <figcaption class="imo-cap"><p>Gatchalian, voting last as Senate President, cast the fifteenth guilty vote. "My call" compares each vote with my projection from §06: I missed {MISSES} of 20.</p><span class="dp-micro">Sources: Daily Guardian, 3News, GMA, Tribune, PNA, Rappler{c("15-4-1","removing her from office","Senate reaches 14 votes","Cayetano siblings","Pia Cayetano votes guilty","cites SALN discrepancies","How senator-judges voted")}</span></figcaption>
</figure>
<p>My call was 12–8 to acquit, with acquittal at roughly 60–65%. That was wrong, and here is where:</p>
<ul class="imo-list">
<li><b>Escudero voted guilty.</b> I made him the most likely majority defector because he had argued that 16 votes were needed. He voted to convict, citing the discrepancies in her asset declarations.{c("cites SALN discrepancies")}</li>
<li><b>Mark Villar voted guilty.</b> I gave him to acquittal on family ties. He stayed with the majority that had lowered the threshold.{c("How senator-judges voted")}</li>
<li><b>The minority split.</b> I treated the six as one bloc, and that was my biggest structural mistake. Pia Cayetano, the only minority member to convict, voted guilty over the gaps between her financial records and her asset declarations, while still calling the trial a "cloud of persecution." I had assumed she would vote with her brother. Alan Peter Cayetano said he could neither acquit nor convict and voted for a mistrial, which was counted as the lone abstention. The four not-guilty votes came from Bong Go, Robin Padilla, Imee Marcos and Camille Villar.{c("Pia Cayetano votes guilty","Cayetano siblings","Senate reaches 14 votes","How senator-judges voted")}</li>
<li><b>The trojan horse never showed up.</b> Imee voted to acquit, as her public record suggested. That part of my read held.{c("Senate reaches 14 votes")}</li>
</ul>
<p><b>The horse I didn't watch.</b> I wrote that "the whole case comes down to whether one senator in the majority breaks away." None did. The majority held, all fourteen, and Migz Zubiri, near the end of the alphabet, cast the fourteenth guilty vote that crossed the threshold before Gatchalian made it fifteen.{c("Emotional Zubiri")} The break came from the side I wasn't watching. There was a trojan horse in the minority after all, just not the one I had named: Pia Cayetano crossed over, and her vote turned a bare minimum into a margin.{c("Pia Cayetano votes guilty")}</p>
<p><b>Shout-outs.</b> On Reddit, Mark Villar was crowned MVP, as in "Mark Villar Pogi," as one commenter put it. He broke with his sister twice, first on the threshold and then on the verdict.{c("A Villar split","How senator-judges voted")} My MVP, the most valuable kind, is Zubiri. He told the court that many in Bukidnon and across Mindanao were counting on his vote, that loving Mindanao did not mean abandoning his duty, and that he could not accept her explanations of her wealth. He voted on the evidence, not on what would have been easier at home.{c("Emotional Zubiri")}</p>
<p>What I underweighted was the evidence. I wrote that an impeachment is "a political judgment wearing a judge's robe, and the evidence is not what decides it." On this vote, two senators I had counted on the other side, Escudero and Pia Cayetano, said the asset declarations decided theirs. I'm leaving everything above as written, so you can see exactly how I reasoned and where it broke.</p>

{sec(10,'What the verdict asks of us now')}
<p>The Senate has convicted and removed a sitting vice president. Whatever you think of the result, the institution did the thing it so often seemed unable to do: it heard the evidence, counted the votes in public, and accepted what the count said. That matters beyond this one case. Every future official with unexplained wealth now knows the process can finish. But the Senate's own record is not clean. It got here by lowering the threshold after four of its members were detained, in hiding or abroad facing an arrest warrant, and in the middle of fights over who would lead it.{c("amends threshold ruling","What if Bato","leadership fight")} If senators want this verdict to read as principle rather than numbers, they will have to apply the same standard the next time the accused is one of their allies.</p>
<p>The vice presidency is now empty, and the Constitution does not fill it automatically. President Marcos nominates a replacement from among the members of the Senate and the House, and both chambers must confirm the choice, each voting separately.{c("succession works")} Names are already circulating, among them Speaker Bojie Dy and Senate President Gatchalian. No one has been nominated yet.{c("new VP from House","Names floated for VP")} Watch this closely. A vice president chosen by a few hundred legislators rather than by a national vote needs to earn the public's trust through scrutiny, not inherit it through alliances.</p>
<p>For the administration, this is a political win, and it should be treated as a test rather than a trophy. The Palace says it wants a "pro-Filipino" successor; the public should ask what that means in concrete terms.{c("pro-Philippines")} The same questions raised during this trial also apply to those in power: the claims about payments to lawmakers and the budget insertions.{c("Toby Tiangco: I received","Senators deny alleged")} The new standard for accountability only holds if it applies to everyone, including whoever is in power.</p>
<p>For the rest of us, I understand the celebration. I'm happy too that so many of us kept our own tallies on livestreams and watched the count land where the evidence pointed. It felt like the system doing what it was built to do: protect the people it serves. But a verdict is not the end of vigilance, it's a reason to keep at it. Keep reading the records, ask your senators how they voted and why, and show up when the next case comes. Remember too that many of us, in Mindanao and elsewhere, are grieving today rather than celebrating. We are different people, and we should accept that. But we are one country, and that means the hurt of our fellow Filipinos is ours too. Mocking it is how the divide gets deeper; listening is how we close it.</p>
<p>That includes us. Challenge other people's views, and challenge your own. I got this vote wrong because I trusted the political arithmetic more than the evidence. Ask yourself whether you would accept the same process, the same threshold and the same evidence if the accused were someone you voted for. If the answer is yes, you're defending a principle. If not, you're celebrating a side. The system worked this time because enough people were watching. It will only keep working if we keep watching, ourselves included.</p>

<div class="imo-endnote"><p class="dp-micro" style="margin:0 0 8px">IMO · Disclosure</p><p style="margin:0">This is opinion and analysis, not reporting. I have no inside source and no stake in either side. Facts are drawn from the published reports below, and each one carries a numbered link to its source. The one exception is the Reddit post behind §04, which is linked but flagged as unverified; where reports conflicted, I've said so or gone with the majority of sources. Projections are judgment calls and can be wrong.</p></div>

<details class="dp-toc imo-sources" id="sources" style="margin-top:40px;scroll-margin-top:80px"><summary>Sources ({len(SOURCES)})</summary><ol>
{SRC}
</ol></details>
<p class="dp-eof" aria-hidden="true">EOF · IMO-001 · SARA-DUTERTE-VERDICT.TXT</p>
</article>
</div>
{foot('IMO-001')}
</main>
<div class="imo-tip dp-glass" role="tooltip" hidden></div>
{COMMON_JS}
<script>
/* Figure 2: threshold calculator */
(()=>{{const box=document.getElementById('fig-threshold');if(!box)return;
const abs=[...box.querySelectorAll('[data-absent]')],full=box.querySelector('[data-full]'),eq=box.querySelector('[data-eq]'),need=box.querySelector('[data-need]'),acq=box.querySelector('[data-acq]'),seats=box.querySelector('[data-seats]');
for(let i=0;i<24;i++){{const s=document.createElement('span');s.className='imo-seat';seats.appendChild(s)}}
function upd(){{const back=abs.filter(a=>a.checked).length,n=full.checked?24:20+back,raw=n*2/3,k=Math.ceil(raw-1e-9),a=n-k+1;
abs.forEach(a=>a.disabled=full.checked);
eq.innerHTML=(full.checked?'⅔ × <b>24</b> sitting senators':'⅔ × <b>'+n+'</b> capable')+' = '+(Number.isInteger(raw)?raw:raw.toFixed(2))+(Number.isInteger(raw)?'':' → round up');
need.textContent=k;acq.textContent=a;
[...seats.children].forEach((s,i)=>{{s.className='imo-seat '+(i<k?'is-need':i<n?'is-in':'is-out')}})}}
box.addEventListener('change',upd);upd();}})();

/* Figure 4: vote simulator + roll call */
(()=>{{const S={SIM_DATA},PL={PLAB},ORDER={json.dumps(ORDER)};
const fig=document.getElementById('fig-sim');if(!fig)return;
const by=Object.fromEntries(S.map(s=>[s.id,s])),state={{}},tiles={{}};
const tally=fig.querySelector('[data-tally]'),score=fig.querySelector('[data-score]'),call=fig.querySelector('[data-call]'),rt=fig.querySelector('[data-rolltext]');
const VL={{c:'guilty',a:'not guilty',x:'abstain'}},NEXT={{c:'a',a:'x',x:'c'}};
S.forEach(s=>{{const b=document.createElement('button');b.type='button';b.className='imo-tile';b.dataset.p=s.p;b.style.setProperty('--c','var(--v-'+s.p+')');
b.innerHTML='<span class="imo-tile__n"></span><span class="imo-tile__p"></span><span class="imo-tile__v"></span>';
b.querySelector('.imo-tile__n').textContent=s.n;b.querySelector('.imo-tile__p').textContent=PL[s.p];
b.dataset.tip='<b>'+s.n+'</b>'+s.al+'<br><br>'+s.f+'<br><br><i>My projection: '+PL[s.p]+'.</i> '+s.w;
b.addEventListener('click',()=>{{stop();state[s.id]=NEXT[state[s.id]];setPreset(null);render()}});
fig.querySelector('[data-bloc="'+s.b+'"]').appendChild(b);tiles[s.id]=b}});
for(let i=0;i<20;i++)tally.appendChild(document.createElement('i'));
const t1=document.createElement('span');t1.className='imo-tick';t1.style.left='calc(70% - 1px)';t1.innerHTML='<span>← 14 to convict</span>';
const t2=document.createElement('span');t2.className='imo-tick imo-tick--r';t2.style.left='calc(65% + 1px)';t2.innerHTML='<span>7 to acquit →</span>';
tally.append(t1,t2);
const PRE={{mine:()=>S.forEach(s=>state[s.id]=s.v),
 hold:()=>S.forEach(s=>state[s.id]=s.b==='maj'?'c':'a'),
 chiz:()=>S.forEach(s=>state[s.id]=s.b==='maj'&&s.id!=='escudero'?'c':'a'),
 three:()=>S.forEach(s=>state[s.id]=s.b==='maj'&&!['escudero','mvillar','zubiri'].includes(s.id)?'c':'a'),
 trojan:()=>S.forEach(s=>state[s.id]=(s.b==='maj'&&s.id!=='escudero')||s.id==='imarcos'?'c':'a')}};
const pbtn=[...fig.querySelectorAll('[data-preset]')];
function setPreset(k){{pbtn.forEach(b=>b.setAttribute('aria-pressed',b.dataset.preset===k))}}
let cast=null;
function render(){{const ids=cast?ORDER.slice(0,cast):S.map(s=>s.id);let c=0,a=0,x=0;
ids.forEach(id=>{{const v=state[id];if(v==='c')c++;else if(v==='a')a++;else x++}});
S.forEach(s=>{{const t=tiles[s.id];t.dataset.v=state[s.id];t.classList.toggle('is-pending',!!cast&&!ids.includes(s.id));
t.setAttribute('aria-label',s.n+'. Projection: '+PL[s.p]+'. Current vote: '+VL[state[s.id]]+'. Click to change.')}});
const cells=[...tally.querySelectorAll('i')];cells.forEach((el,i)=>{{el.className=i<c?'c':i>=20-a?'a':(i>=c+0&&i<c+x)?'x':''}});
score.textContent=c+'–'+a+(x?' · '+x+' abst.':'');
const done=!cast||cast>=20;let k,txt;
if(c>=14){{k='c';txt='Convicted'}}else if(a+x>=7){{k='a';txt='Acquitted'}}else{{k='n';txt=done?'No verdict':'Still open'}}
call.dataset.k=k;call.textContent=txt;
fig.querySelector('[data-count="maj"]').textContent=S.filter(s=>s.b==='maj'&&state[s.id]==='c').length+'/14 guilty';
fig.querySelector('[data-count="min"]').textContent=S.filter(s=>s.b==='min'&&state[s.id]==='c').length+'/6 guilty'}}
let timer=null;const rb=fig.querySelector('[data-roll]'),rm=matchMedia('(prefers-reduced-motion: reduce)');
function stop(){{if(timer){{clearInterval(timer);timer=null}};cast=null;rb.textContent='▶ Play roll call';Object.values(tiles).forEach(t=>t.classList.remove('is-calling'))}}
rb.addEventListener('click',()=>{{if(timer){{stop();render();return}}
cast=0;rb.textContent='■ Stop';render();
const step=()=>{{Object.values(tiles).forEach(t=>t.classList.remove('is-calling'));
if(cast>=20){{const c=S.filter(s=>state[s.id]==='c').length;rt.textContent='Roll call complete. '+(c>=14?'Conviction reached the 14-vote bar.':'Conviction fell '+(14-c)+' short of 14.');clearInterval(timer);timer=null;rb.textContent='▶ Play roll call';cast=null;render();return}}
const id=ORDER[cast],s=by[id];cast++;tiles[id].classList.add('is-calling');render();
const c=ORDER.slice(0,cast).filter(i=>state[i]==='c').length,a=cast-c;
rt.textContent=cast+'/20 · '+s.n+': '+VL[state[id]].toUpperCase()+' · running '+c+'–'+a+(c<14&&a>=7?' · acquittal locked in':'')+(c>=14?' · conviction locked in':'')}};
step();timer=setInterval(step,rm.matches?400:900)}});
pbtn.forEach(b=>b.addEventListener('click',()=>{{stop();PRE[b.dataset.preset]();setPreset(b.dataset.preset);rt.textContent='Click a senator to cycle their vote: guilty → not guilty → abstain.';render()}}));
PRE.mine();render();}})();

/* Tooltips: hover or focus anything with data-tip */
(()=>{{const tip=document.querySelector('.imo-tip');let cur=null;
function show(el,x,y){{cur=el;tip.innerHTML=el.dataset.tip;tip.hidden=false;const r=tip.getBoundingClientRect();
let L=x+14,T=y+14;if(L+r.width>innerWidth-8)L=x-r.width-14;if(T+r.height>innerHeight-8)T=y-r.height-14;tip.style.left=Math.max(8,L)+'px';tip.style.top=Math.max(8,T)+'px'}}
function hide(){{cur=null;tip.hidden=true}}
document.addEventListener('pointermove',e=>{{const el=e.target.closest('[data-tip]');if(el&&e.pointerType==='mouse')show(el,e.clientX,e.clientY);else if(cur)hide()}});
document.addEventListener('focusin',e=>{{const el=e.target.closest('[data-tip]');if(el){{const r=el.getBoundingClientRect();show(el,r.left,r.bottom)}}else hide()}});
document.addEventListener('pointerdown',e=>{{const el=e.target.closest('.imo-bar[data-tip]');if(el&&e.pointerType!=='mouse'){{show(el,e.clientX,e.clientY);setTimeout(hide,3200)}}}});
addEventListener('scroll',()=>{{if(cur&&!cur.matches(':focus'))hide()}},{{passive:true}});
document.querySelectorAll('.imo-bar[data-tip]').forEach(b=>b.tabIndex=0);}})();

/* Figure 6: replay the actual roll call */
(()=>{{const fig=document.getElementById('fig-votes');if(!fig)return;
const btn=fig.querySelector('[data-vroll]'),cells=[...fig.querySelectorAll('[data-vbar] > i')],cards=[...fig.querySelectorAll('[data-votes] > li')],
score=fig.querySelector('[data-vscore]'),call=fig.querySelector('[data-vcall]'),txt=fig.querySelector('[data-vtext]'),rm=matchMedia('(prefers-reduced-motion: reduce)');
const VL={{c:'GUILTY',a:'NOT GUILTY',x:'MISTRIAL · ABSTAIN'}};let timer=null,n=0;
function paint(k){{const done=cards.slice(0,k),c=done.filter(x=>x.dataset.v==='c').length,a=done.filter(x=>x.dataset.v==='a').length,x=k-c-a;
cells.forEach((el,i)=>{{el.className=i<c?'c':i>=20-a?'a':(i>=c&&i<c+x)?'x':''}});
cards.forEach((el,i)=>{{el.classList.toggle('is-pending',i>=k);el.classList.toggle('is-calling',i===k-1&&k<20)}});
score.textContent=c+'–'+a;if(c>=14){{call.dataset.k='c';call.textContent='Convicted'}}else{{call.dataset.k='n';call.textContent=k?'Voting…':'Roll call'}}return {{c,a,x}}}}
function stop(){{clearInterval(timer);timer=null;btn.textContent='▶ Replay the roll call'}}
btn.addEventListener('click',()=>{{if(timer){{stop();paint(20);txt.textContent='15 guilty, 4 not guilty, 1 abstention.';return}}
n=0;paint(0);btn.textContent='■ Stop';txt.textContent='The clerk calls the roll, alphabetically; the Senate President votes last.';
timer=setInterval(()=>{{n++;const el=cards[n-1],t=paint(n);
let m=String(n).padStart(2,'0')+'/20 · '+el.dataset.n+': '+VL[el.dataset.v]+' · running '+t.c+'–'+t.a+(t.x?'–'+t.x:'');
if(t.c===14&&el.dataset.v==='c')m+=' · the 14th guilty vote: conviction reached';
if(n>=20){{m='Roll call complete: 15–4–1. Convicted, one vote over the bar.';stop()}}
txt.textContent=m}},rm.matches?350:850)}});}})();

/* TOC highlight */
(()=>{{const links=[...document.querySelectorAll('.imo-index a[href^="#"]:not(.imo-index__src)')],secs=links.map(a=>document.querySelector(a.hash)),meter=document.querySelector('[data-meter]');
function upd(){{let i=-1;secs.forEach((s,j)=>{{if(s&&s.getBoundingClientRect().top<160)i=j}});links.forEach((a,j)=>a.toggleAttribute('aria-current',j===i));
const h=document.documentElement.scrollHeight-innerHeight,p=h>0?Math.min(1,Math.max(0,scrollY/h)):0;if(meter)meter.textContent='§ '+String(Math.max(0,i+1)).padStart(2,'0')+'/'+String(links.length).padStart(2,'0')+' · '+String(Math.round(p*100)).padStart(3,'0')+'%'}}
addEventListener('scroll',upd,{{passive:true}});upd()}})();
/* citations open the source list and flash the cited entry */
document.addEventListener('click',ev=>{{const a=ev.target.closest('a[href^="#src-"],a[href="#sources"]');if(!a)return;const d=document.getElementById('sources');if(d)d.open=true;const t=document.querySelector(a.getAttribute('href'));if(!t)return;ev.preventDefault();history.pushState(null,'',a.getAttribute('href'));t.scrollIntoView({{block:t.tagName==='LI'?'center':'start'}});if(t.tagName==='LI'){{t.classList.remove('imo-flash');void t.offsetWidth;t.classList.add('imo-flash')}}}});
</script>
</body></html>
'''
open(f'{ROOT}/imo/sara-duterte-verdict/index.html', 'w').write(entry)

# ─────────────────────────── IMO-002: DESERT CHANT ───────────────────────────
# Body and figure script live in tools/desert_chant/ (body.html, script.js); styles are in imo/imo.css.
DC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'desert_chant')
DC_SLUG = '/imo/desert-chant/'
DC_CANON = 'https://vdpenaranda.github.io' + DC_SLUG
DC_H = 'The voice that endures: why "Desert Chant" gives us chills'
DC_TITLE = DC_H + ' · IMO · Dave Peñaranda'
DC_DESC = "I don't understand a word of it, and it still gave me chills. A guess at the Chakobsa lyrics, a look at how the track is built, and why it hits so hard."
DC_LD = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": DC_H,
                    "datePublished": "2026-12-17", "dateModified": "2026-12-17", "author": {"@type": "Person", "name": "Dave Peñaranda", "url": "https://vdpenaranda.github.io/"},
                    "mainEntityOfPage": DC_CANON, "isPartOf": {"@type": "Blog", "name": "IMO", "url": "https://vdpenaranda.github.io/imo/"}}, ensure_ascii=False)
DC_BODY = open(os.path.join(DC_DIR, 'body.html')).read()
DC_JS = open(os.path.join(DC_DIR, 'script.js')).read()
DC_TAIL_JS = r"""/* TOC highlight */
(()=>{const links=[...document.querySelectorAll('.imo-index a[href^="#"]:not(.imo-index__src)')],secs=links.map(a=>document.querySelector(a.hash)),meter=document.querySelector('[data-meter]');
function upd(){let i=-1;secs.forEach((s,j)=>{if(s&&s.getBoundingClientRect().top<160)i=j});links.forEach((a,j)=>a.toggleAttribute('aria-current',j===i));
const h=document.documentElement.scrollHeight-innerHeight,p=h>0?Math.min(1,Math.max(0,scrollY/h)):0;if(meter)meter.textContent='§ '+String(Math.max(0,i+1)).padStart(2,'0')+'/'+String(links.length).padStart(2,'0')+' · '+String(Math.round(p*100)).padStart(3,'0')+'%'}
addEventListener('scroll',upd,{passive:true});upd()})();
/* citations open the source list and flash the cited entry */
document.addEventListener('click',ev=>{const a=ev.target.closest('a[href^="#src-"],a[href="#sources"]');if(!a)return;const d=document.getElementById('sources');if(d)d.open=true;const t=document.querySelector(a.getAttribute('href'));if(!t)return;ev.preventDefault();history.pushState(null,'',a.getAttribute('href'));t.scrollIntoView({block:t.tagName==='LI'?'center':'start'});if(t.tagName==='LI'){t.classList.remove('imo-flash');void t.offsetWidth;t.classList.add('imo-flash')}});
"""
DC_TOP = """<body class="imo">
<a class="dp-btn" href="#main" style="position:absolute;left:-9999px" onfocus="this.style.left='16px';this.style.top='80px';this.style.zIndex=100" onblur="this.style.left='-9999px'">Skip to article</a>
<main id="page" class="dp-canvas dp-canvas--page"><div class="dp-page-dots" aria-hidden="true"></div>
<div class="dp-canvas" style="padding:0">
"""
dc_entry = (head(DC_TITLE, DC_DESC, DC_CANON, 'article', f'<meta property="article:published_time" content="2026-12-17"><script type="application/ld+json">{DC_LD}</script>\n')
    + DC_TOP + menu('entry') + '\n</div>\n<div class="imo-wrap" id="main">\n\n' + DC_BODY + '</article>\n</div>\n'
    + foot('IMO-002') + '\n</main>\n' + COMMON_JS + '\n<script>\n' + DC_JS + DC_TAIL_JS + '</script>\n</body></html>\n')
os.makedirs(f'{ROOT}/imo/desert-chant', exist_ok=True)
open(f'{ROOT}/imo/desert-chant/index.html', 'w').write(dc_entry)

# ─────────────────────────── IMO-003: FRIEREN, EPISODE 1 ───────────────────────────
# Body lives in tools/frieren/body.html; the illustration's animation is inline in the SVG.
FR_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frieren')
FR_SLUG = '/imo/frieren-episode-one/'
FR_CANON = 'https://vdpenaranda.github.io' + FR_SLUG
FR_H = "Frieren's first episode isn't about the journey. It's about the time you thought you had."
FR_TITLE = "Frieren and the time you thought you had · IMO · Dave Peñaranda"
FR_DESC = "An elf cries at a funeral and doesn't know why. I did. On Frieren's first episode, and a friend I thought I'd always have time for."
FR_LD = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": FR_H,
                    "datePublished": "2026-12-20", "dateModified": "2026-12-20", "author": {"@type": "Person", "name": "Dave Peñaranda", "url": "https://vdpenaranda.github.io/"},
                    "mainEntityOfPage": FR_CANON, "isPartOf": {"@type": "Blog", "name": "IMO", "url": "https://vdpenaranda.github.io/imo/"}}, ensure_ascii=False)
FR_BODY = open(os.path.join(FR_DIR, 'body.html')).read()
fr_entry = (head(FR_TITLE, FR_DESC, FR_CANON, 'article', f'<meta property="article:published_time" content="2026-12-20"><script type="application/ld+json">{FR_LD}</script>\n')
    + DC_TOP + menu('entry') + '\n</div>\n<div class="imo-wrap" id="main">\n\n' + FR_BODY + '</article>\n</div>\n'
    + foot('IMO-003') + '\n</main>\n' + COMMON_JS + '\n<script>\n' + DC_TAIL_JS + '</script>\n</body></html>\n')
os.makedirs(f'{ROOT}/imo/frieren-episode-one', exist_ok=True)
open(f'{ROOT}/imo/frieren-episode-one/index.html', 'w').write(fr_entry)

# ─────────────────────────── INDEX ───────────────────────────
idx = head('IMO · In my opinion · Dave Peñaranda', 'IMO, short for "in my opinion": longer takes by Dave Peñaranda on politics, art, films, music and whatever else.', 'https://vdpenaranda.github.io/imo/') + f'''<body class="imo">
<main id="page" class="dp-canvas dp-canvas--page"><div class="dp-page-dots" aria-hidden="true"></div>
<div class="dp-canvas" style="padding:0">
{menu('index')}
</div>
<div class="imo-wrap">
<header class="imo-head" style="padding-top:24px">
  {corners()}
  <p class="dp-hero__prompt">C:\\DP.SYS\\IMO&gt; <b>dir /o-d</b></p>
  <h1 class="imo-title imo-title--idx">IMO<span class="imo-title__tag"><span class="imo-hl">[in my opinion]</span><span class="dp-cursor" aria-hidden="true"></span></span></h1>
  <p class="imo-dek">Longer takes on politics, art, films, music and whatever else I can't stop thinking about. Opinions are mine; sources are linked.</p>
  <div class="imo-byline dp-micro"><span>Dave Peñaranda</span><span>Metro Manila · UTC+8</span><span>3 entries</span></div>
</header>
<section class="imo-fig" style="margin-top:40px" aria-label="Entries">
  {corners()}
  <div class="dp-window"><div class="dp-window__bar"><span class="dp-window__title">ENTRIES.DIR</span><span class="dp-window__meta">3 FILES</span></div>
  <div class="dp-window__body" style="padding:0"><ul class="imo-list">
    <li class="imo-entry"><a href="/imo/frieren-episode-one/">
      <span class="dp-mono dp-muted" style="font-size:13px">2026-12-20<br>IMO-003</span>
      <span><span class="imo-entry__t">Frieren's first episode isn't about the journey. It's about the time you thought you had.</span>
      <span class="imo-entry__d">An elf cries at a funeral and doesn't know why. I did. On Frieren's first episode, and a friend I thought I'd always have time for.</span>
      <span class="imo-entry__tags dp-micro"><span class="dp-slash">Anime &amp; grief</span><span class="dp-slash">Personal</span><span class="dp-slash">5 min</span></span></span>
      <span class="dp-mono" aria-hidden="true">→</span></a></li>
    <li class="imo-entry"><a href="/imo/desert-chant/">
      <span class="dp-mono dp-muted" style="font-size:13px">2026-12-17<br>IMO-002</span>
      <span><span class="imo-entry__t">The voice that endures: why "Desert Chant" gives us chills</span>
      <span class="imo-entry__d">I don't understand a word of it, and it still gave me chills. A guess at the Chakobsa lyrics, a look at how the track is built, and why it hits so hard.</span>
      <span class="imo-entry__tags dp-micro"><span class="dp-slash">Music &amp; film</span><span class="dp-slash">Audio analysis</span><span class="dp-slash">7 min</span></span></span>
      <span class="dp-mono" aria-hidden="true">→</span></a></li>
    <li class="imo-entry"><a href="/imo/sara-duterte-verdict/">
      <span class="dp-mono dp-muted" style="font-size:13px">2026-12-16<br>IMO-001</span>
      <span><span class="imo-entry__t">Fourteen of fourteen: my read on the Sara Duterte verdict</span>
      <span class="imo-entry__d">The evidence favors the prosecution. The arithmetic favors the Vice President. A senator-by-senator read before the December 17 vote, the Imee trojan-horse question, and a vote simulator you can play with.</span>
      <span class="imo-entry__tags dp-micro"><span class="dp-slash">Philippine politics</span><span class="dp-slash">Interactive</span><span class="dp-slash">16 min</span></span></span>
      <span class="dp-mono" aria-hidden="true">→</span></a></li>
  </ul></div></div>
  <p class="dp-eof" aria-hidden="true">EOF · ENTRIES.DIR</p>
</section>
</div>
{foot('IMO-INDEX')}
</main>
{COMMON_JS}
</body></html>
'''
open(f'{ROOT}/imo/index.html', 'w').write(idx)

# ─────────────────────────── SITEMAP ───────────────────────────
# Adds every IMO entry to sitemap.xml and names it "IMO-NNN · Short title" in sitemap.xsl.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import build_sitemap
build_sitemap.ROOT = ROOT
build_sitemap.main()
print('ok')
