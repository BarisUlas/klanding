#!/usr/bin/env python3
"""Writes the whole site into ../docs from facts.py and guides.py. No dependencies: python3 site/build.py"""
import html, json, os, re
from facts import *
import guides, island
from guides import G, SIZES, table, a as after_named

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
BY = {g["slug"]: g for g in G}
IG = {"@type": "Person", "name": "Baris Ulas Cukur", "url": DEVELOPER}
ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": "Kompresso", "url": BASE + "/", "logo": BASE + "/assets/icon-512.png", "email": "kompresso@barisulas.app", "sameAs": [APP]}
APPLE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.543 12.735c-.024-2.29 1.87-3.39 1.955-3.443-1.066-1.558-2.724-1.771-3.312-1.795-1.41-.143-2.752.83-3.467.83-.714 0-1.816-.81-2.988-.787-1.537.023-2.955.894-3.746 2.27-1.597 2.767-.409 6.863 1.146 9.11.76 1.099 1.666 2.334 2.853 2.29 1.145-.046 1.577-.741 2.96-.741 1.383 0 1.772.741 2.983.718 1.232-.024 2.014-1.12 2.768-2.225.872-1.276 1.23-2.51 1.252-2.573-.027-.013-2.404-.922-2.428-3.657-.02-2.286 1.868-3.383 1.955-3.443zM15.283 5.813c.632-.767 1.058-1.834.942-2.895-.91.037-2.013.606-2.666 1.372-.586.68-1.098 1.765-.96 2.807 1.016.079 2.052-.517 2.684-1.284z"/></svg>'
BADGE = f'<a class="appstore-badge" href="{APP}" aria-label="Download Kompresso on the App Store">{APPLE}<span><span class="ab-small">Download on the</span><span class="ab-big">App Store</span></span></a>'
DATE = lambda d: f"{['January','February','March','April','May','June','July','August','September','October','November','December'][int(d[5:7])-1]} {int(d[8:])}, {d[:4]}"
plain = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s))
esc = lambda s: html.escape(plain(s), quote=True)

def page(path, title, desc, body, ld, kind="website", crumbs=None, robots=None):
    root = "../" if "/" in path else ""
    url = BASE + "/" + ("" if path == "index.html" else path.replace("guides/index.html", "guides/"))
    if crumbs:
        ld = ld + [{"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
    data = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    text = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{f'<meta name="robots" content="{robots}">' if robots else f'<link rel="canonical" href="{url}">' + chr(10) + '<meta name="robots" content="max-image-preview:large, max-snippet:-1">'}
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#131010">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Kompresso">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="64x64" href="{root}assets/icon-64.png">
<link rel="apple-touch-icon" href="{root}assets/icon-180.png">
<link rel="stylesheet" href="{root}css/styles.css">
{'<link rel="stylesheet" href="css/island.css">' + chr(10) if path == "index.html" else ""}<script type="application/ld+json">{data}</script>
</head>
<body>
<a href="#main" class="skip">Skip to content</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="{root or './'}"><img src="{root}assets/icon-64.png" alt="" width="34" height="34"> Kompresso</a>
    <nav class="nav-links" aria-label="Primary">
      <a class="nav-link" href="{root or './'}#features">Features</a>
      <a class="nav-link" href="{root}video-size-calculator.html">Calculator</a>
      <a class="nav-link" href="{root}guides/">Guides</a>
      <a class="nav-link" href="{root or './'}#faq">FAQ</a>
      <a class="btn btn-primary" href="{APP}">Download</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="{root or './'}"><img src="{root}assets/icon-64.png" alt="" width="34" height="34"> Kompresso</a>
        <p class="muted">The video compressor for iPhone and iPad. Made by <a href="{DEVELOPER}">Baris Ulas Cukur</a>.</p>
      </div>
      <div><h2>Kompresso</h2><ul>
        <li><a href="{root or './'}#features">Features</a></li>
        <li><a href="{root}video-size-calculator.html">Video size calculator</a></li>
        <li><a href="{APP}">App Store</a></li>
        <li><a href="mailto:kompresso@barisulas.app">Contact</a></li>
      </ul></div>
      <div><h2>Size limits</h2><ul>{links(root, ["video-size-limits", "compress-video-for-whatsapp-iphone", "compress-video-for-discord-iphone", "compress-video-for-email-iphone", "imessage-video-size-limit-iphone"])}</ul></div>
      <div><h2>Storage and quality</h2><ul>{links(root, ["find-largest-videos-on-iphone", "free-up-iphone-storage-compress-videos", "iphone-video-size-per-minute", "compress-4k-video-on-iphone", "hevc-vs-h264"])}</ul></div>
    </div>
    <div class="footer-bottom"><span>© 2026 Kompresso</span><span>iPhone, iPad and App Store are trademarks of Apple Inc.</span></div>
  </div>
</footer>
</body>
</html>
'''
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full), exist_ok=True); open(full, "w", encoding="utf-8").write(text)
    return url

def links(root, slugs): return "".join(f'<li><a href="{root}guides/{s}.html">{BY[s]["short"]}</a></li>' for s in slugs)
def faqs(items): return '<div class="faq-list">' + "".join(f'<details class="faq"><summary>{q}</summary><div class="faq-body"><p>{x}</p></div></details>' for q, x in items) + "</div>"
def faq_ld(items): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(x)}} for q, x in items]}
def cards(slugs, root=""): return "".join(f'<a class="guide-card" href="{root}{s}.html"><span class="tag">{BY[s]["tag"]}</span><h3>{BY[s]["short"]}</h3><p>{BY[s]["card"]}</p></a>' for s in slugs)
urls = []
open(os.path.join(OUT, "css", "island.css"), "w").write(island.CSS)

# ---------- guides ----------
for g in G:
    url = f"{BASE}/guides/{g['slug']}.html"
    src = ('<section class="sources"><h2>Sources</h2><ul>' + "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in g["sources"]) + "</ul></section>") if g["sources"] else ""
    body = f'''<div class="wrap">
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="../">Home</a> › <a href="./">Guides</a> › <span>{g["short"]}</span></nav>
<article class="article">
<h1>{g["h1"]}</h1>
<p class="byline">By <a href="{DEVELOPER}">Baris Ulas Cukur</a>, developer of Kompresso · Updated <time datetime="{TODAY}">{DATE(TODAY)}</time></p>
<p class="lead">{g["lead"]}</p>
<div class="callout"><p><strong>In short:</strong> {g["quick"]}</p></div>
{g["body"]}
<div class="inline-cta"><div class="ic-left"><img src="../assets/icon-180.png" alt="" width="54" height="54" loading="lazy"><div class="ic-txt"><strong>Kompresso for iPhone and iPad</strong><p>Free to download. No ads, no watermark.</p></div></div>{BADGE}</div>
<h2>Questions</h2>
{faqs(g["faq"])}
{src}
<div class="related"><h2>Related guides</h2><div class="pill-links">{"".join(f'<a href="{r}.html">{BY[r]["short"]}</a>' for r in g["related"])}</div></div>
</article>
</div>'''
    ld = [{"@type": "Article", "headline": plain(g["h1"]), "description": plain(g["desc"]), "image": BASE + "/assets/og.png", "datePublished": g["published"], "dateModified": TODAY, "author": IG, "publisher": {"@id": BASE + "/#org"}, "mainEntityOfPage": url, "inLanguage": "en"}, ORG, faq_ld(g["faq"])]
    page(f"guides/{g['slug']}.html", g["title"], g["desc"], body, ld, "article", [("Home", BASE + "/"), ("Guides", BASE + "/guides/"), (plain(g["short"]), url)])
    urls.append((url, TODAY))

GROUPS = [("Start here", ["how-to-compress-a-video-on-iphone", "compress-video-on-iphone-without-app", "batch-compress-videos-on-iphone", "compress-video-in-background-iphone", "compress-video-faster-iphone"]),
          ("Send a video", ["video-size-limits", "how-to-send-a-large-video-from-iphone", "compress-video-for-whatsapp-iphone", "compress-video-for-discord-iphone", "compress-video-for-email-iphone", "imessage-video-size-limit-iphone", "compress-screen-recording-iphone"]),
          ("Free up storage", ["find-largest-videos-on-iphone", "free-up-iphone-storage-compress-videos", "iphone-video-size-per-minute"]),
          ("Quality and formats", ["reduce-video-file-size-without-losing-quality", "compress-4k-video-on-iphone", "hevc-vs-h264", "convert-video-to-mp4-iphone", "handbrake-for-iphone"])]
assert sorted(s for _, l in GROUPS for s in l) == sorted(BY)
page("guides/index.html", "Guides: Compress, Send and Store iPhone Videos | Kompresso", "Practical guides to iPhone video: how big it is, how to make it smaller, the size limits of WhatsApp, Discord and email, and how to free up storage.",
     '<div class="wrap hub"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="../">Home</a> › <span>Guides</span></nav><h1>Guides</h1><p class="lead">How big iPhone videos are, how to make them smaller, and what each app accepts.</p>'
     + "".join(f'<h2>{n}</h2><div class="grid cols-3">{cards(l)}</div>' for n, l in GROUPS) + "</div>",
     [{"@type": "CollectionPage", "name": "Kompresso guides", "url": BASE + "/guides/", "inLanguage": "en"}], crumbs=[("Home", BASE + "/"), ("Guides", BASE + "/guides/")])
urls.insert(0, (BASE + "/guides/", TODAY))

# ---------- calculator ----------
CALC = f'''<form class="calc" data-calc data-audio="{AUDIO}" data-slider="{SLIDER}" data-limits='{json.dumps([["Discord", DISCORD], ["Email", EMAIL], ["WhatsApp", WHATSAPP]])}'>
<div class="calc-in">
<label>Recorded in<select name="source">{"".join(f'<option value="{h},{mb}"{" selected" if n == "4K at 30 fps" else ""}>{n}</option>' for n, h, mb in SOURCES)}</select></label>
<label>Minutes<input name="min" type="number" inputmode="numeric" min="0" max="600" value="1"></label>
<label>Seconds<input name="sec" type="number" inputmode="numeric" min="0" max="59" value="0"></label>
</div>
<p class="calc-now" aria-live="polite">Original: <strong data-now>170 MB</strong></p>
<div class="calc-out" data-out>{{rows}}</div>
</form>'''
def calc_rows(mb, h):
    out = []
    for name, note, t in (("High", "same resolution", h), ("Full HD", "1080p, in Advanced", 1080), ("Medium", "720p", 720), ("Low", "480p", 480)):
        if name == "Full HD" and h <= 1080: continue
        v = after(mb, h, t); out.append(f'<div class="calc-row"><div class="calc-name"><strong>{name}</strong><span>{note}</span></div><div class="calc-bar"><i style="width:{max(2, v / mb * 100):.0f}%"></i></div><div class="calc-size"><strong>{v} MB</strong><span>{round((1 - v / mb) * 100)}% smaller</span></div></div>')
    return "".join(out)
CALC = CALC.replace("{rows}", calc_rows(170, 2160))
calc_faq = [("How accurate is the calculator?", "It’s a good estimate. Real videos vary a little with what’s in them, and the app shows the size for your own video before you start."),
            ("What if my iPhone records in H.264?", "If Settings › Camera › Formats is set to Most Compatible, the originals are larger than shown here. Kompresso then saves even more, because it also switches to the more efficient format."),
            ("Why is Medium smaller for 4K than for 1080p?", "Because 4K leaves more room to save. Scaled down to 720p, there’s simply more to take away.")]
url = BASE + "/video-size-calculator.html"
page("video-size-calculator.html", "Video Size Calculator for iPhone: MB per Minute", "Work out how big an iPhone video is in 4K or 1080p, how small it gets after compressing, and whether it fits WhatsApp, Discord or an email.",
     f'''<div class="wrap"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="./">Home</a> › <span>Video size calculator</span></nav><article class="article">
<h1>iPhone video size calculator</h1><p class="lead">How big is your video, how small can it get, and where does it fit? Choose how it was recorded and how long it is.</p>
{CALC}
<h2>One minute of iPhone video, before and after</h2>{SIZES}
<h2>How long can a video be for each app?</h2>{table(["Recorded in", "Discord (20 MB)", "Email (18 MB)", "WhatsApp (64 MB)"], [(n, *(fits(l, after(mb, h, 720)) for l in (DISCORD, EMAIL, WHATSAPP))) for n, h, mb in SOURCES], "With the Medium preset (720p)")}
<p>The limits come from each service: see <a href="guides/video-size-limits.html">video size limits by app</a>, with sources.</p>
<div class="inline-cta"><div class="ic-left"><img src="assets/icon-180.png" alt="" width="54" height="54" loading="lazy"><div class="ic-txt"><strong>Compress it with Kompresso</strong><p>Free to download. No ads, no watermark.</p></div></div>{BADGE}</div>
<h2>Questions</h2>{faqs(calc_faq)}
<div class="related"><h2>Related guides</h2><div class="pill-links">{"".join(f'<a href="guides/{r}.html">{BY[r]["short"]}</a>' for r in ("iphone-video-size-per-minute", "video-size-limits", "how-to-compress-a-video-on-iphone", "find-largest-videos-on-iphone"))}</div></div>
</article></div><script src="js/calculator.js" defer></script>''',
     [{"@type": "WebApplication", "name": "iPhone video size calculator", "url": url, "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": BASE + "/#org"}}, ORG, faq_ld(calc_faq)],
     crumbs=[("Home", BASE + "/"), ("Video size calculator", url)])
urls.insert(0, (url, TODAY))

# ---------- home ----------
home_faq = [("How do I compress a video on iPhone?", 'Open Kompresso, choose the video, pick High, Medium or Low, and tap Compress. The new size is shown before you start. <a href="guides/how-to-compress-a-video-on-iphone.html">Step by step</a>'),
  ("How much smaller will my video get?", f'With High about 26%, in the same resolution. With Medium, which scales to 720p, a minute of 4K at 60 fps goes from about 400 MB to {after(400,2160,720)} MB. <a href="video-size-calculator.html">Work it out for your video</a>'),
  ("Will I see a difference in quality?", 'With High, hardly. Medium and Low reduce the resolution, which shows more on a TV than on a phone. <a href="guides/reduce-video-file-size-without-losing-quality.html">How to keep the quality</a>'),
  ("Is Kompresso free?", 'Yes, with a number of free compressions every day, and without ads or a watermark. Kompresso+ removes the limits and adds background processing and the faster <a href="guides/compress-video-faster-iphone.html">FastTrack Engine</a>. It’s available as a subscription or a one-time purchase.'),
  ("Are my videos uploaded?", "No. They’re compressed on your iPhone or iPad, so it works offline too."),
  ("Does the compressed video keep its date?", "Yes. The recording date and other details are carried over, so it stays in its place in your library. That’s on by default, as Preserve Metadata in Settings."),
  ("Can I compress several videos at once?", 'Yes, with one setting for all or a different one for each. <a href="guides/batch-compress-videos-on-iphone.html">Compress many at once</a>'),
  ("Which iPhones and iPads does it work on?", "Every iPhone and iPad with iOS 15 or iPadOS 15 or later. Background processing needs version 26.")]
F = [("Know the size first", "Every preset shows the new size and how much you save before you start.", '<path d="M4 19V5m0 14h16M8 15v-3m4 3V9m4 6V6"/>'),
     ("Find what takes up space", 'Sort your videos by file size and begin with the largest. <a href="guides/find-largest-videos-on-iphone.html">How it works</a>', '<path d="M4 6h16M4 12h11M4 18h6"/>'),
     ("Many at once", "Drag across your library to select, then compress it all in one go.", '<rect x="3" y="7" width="12" height="13" rx="2"/><path d="M8 4h11a2 2 0 0 1 2 2v11"/>'),
     ("Full control when you want it", "Bitrate, resolution, frame rate, MP4, MOV or M4V, H.265 or H.264.", '<path d="M5 4v16M12 4v16M19 4v16M3 9h4M10 15h4M17 8h4"/>'),
     ("Stays on your device", "Your iPhone does the work. Nothing is uploaded, and it works offline.", '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>'),
     ("Fast", "Made for iPhone from the ground up, so you spend less time waiting.", '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>')]
SHOTS = [(1, "Kompresso’s settings for a 515 MB iPhone video, which will be 43 MB after compressing, 91% smaller"), (3, "The presets in Kompresso: High, Medium and Low Quality"), (4, "Advanced options: compression slider, H.265 or H.264, and resolution from 720p to 4K"),
         (2, "A finished compression: the video is 466.9 MB smaller, with buttons to share it or save it to Photos"), (5, "Thirteen videos set up at once with one preset"), (6, "Several videos being compressed one after another")]
page("index.html", "Video Compressor for iPhone and iPad | Kompresso", "Make iPhone videos smaller in a few taps. Kompresso shows the new size first, sorts videos by size and compresses many at once. Free, no ads, no watermark.",
f'''<section class="hero" aria-labelledby="hero-h">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="hero-h">The fast <span>video compressor</span> for iPhone</h1>
      <p class="lead">Turn a 400 MB video into {after(400,2160,720)} MB in a few taps. See the new size before you start, share it anywhere, and get your storage back.</p>
      <div class="hero-cta">{BADGE}<a class="btn btn-ghost" href="video-size-calculator.html">Calculate your size</a></div>
      <p class="hero-proof"><span><span class="stars" aria-hidden="true">★★★★★<span class="stars-fill">★★★★★</span></span> {RATING} from {RATINGS} App Store ratings</span><span>No ads, no watermark</span></p>
      <p class="press">{"".join(f'<a href="{u}"><strong>{n}</strong> {t}</a>' for n, t, u in PRESS)}</p>
    </div>
    <div class="hero-media"><picture>
      <source srcset="assets/hero-dark-440.webp 440w, assets/hero-dark-880.webp 880w" sizes="(max-width: 860px) 300px, 440px" media="(prefers-color-scheme: dark)" type="image/webp">
      <img class="hero-phone" src="assets/hero-light-880.webp" srcset="assets/hero-light-440.webp 440w, assets/hero-light-880.webp 880w" sizes="(max-width: 860px) 300px, 440px" alt="Kompresso on iPhone: a video compressed to 6.6 MB, 71.5 MB smaller than before" width="880" height="1650" fetchpriority="high">
    </picture></div>
  </div>
</section>
<section class="shots" id="sizes" aria-labelledby="sizes-h"><div class="wrap narrow">
  <h2 id="sizes-h">How small will your video get?</h2>
  <p class="lead">Choose how it was recorded and how long it is.</p>
  {CALC}
  <p class="muted small">Approximate sizes. <a href="video-size-calculator.html">More about the numbers</a></p>
</div></section>
<section id="features" aria-labelledby="feat-h"><div class="wrap">
  <h2 id="feat-h" class="center">Simple to use, with everything you need</h2>
  <div class="grid cols-3 features">{"".join(f'<div class="card"><div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{i}</svg></div><h3>{t}</h3><p>{d}</p></div>' for t, d, i in F)}</div>
</div></section>
<section class="shots" aria-labelledby="bg-h"><div class="wrap bg-grid">
  <div><h2 id="bg-h">Start it, then do something else</h2>
  <p class="lead">With Kompresso+ on iOS 26, your videos keep compressing while you use other apps. The progress stays in the Dynamic Island and on the Lock Screen.</p>
  <p><a href="guides/compress-video-in-background-iphone.html">How background processing works</a></p></div>
  {island.HTML}
</div></section>
<section id="fasttrack" aria-labelledby="ft-h"><div class="wrap bg-grid ft-grid">
  <div><h2 id="ft-h">Even faster with FastTrack</h2>
  <p class="lead">Kompresso+ comes with our fastest engine yet. Turn it on once, and your videos compress up to {FASTER}% faster.</p>
  <p><a href="guides/compress-video-faster-iphone.html">How to compress videos faster</a></p></div>
  <figure class="race">
    <div class="lane"><div class="lane-top"><b>Compressing video</b><span class="ft-badge"><span>FASTTRACK</span></span><em>{FAST} s</em></div><div class="lane-bar"><i></i></div></div>
    <div class="lane"><div class="lane-top"><b>Compressing video</b><span class="ft-badge plain">STANDARD</span><em>{NORMAL} s</em></div><div class="lane-bar"><i></i></div></div>
    <figcaption>A 30-second video, kept in 4K, on an iPhone 16 Pro. Shown at actual speed.</figcaption>
  </figure>
</div></section>
<section id="how" class="shots" aria-labelledby="how-h"><div class="wrap">
  <h2 id="how-h" class="center">Compress a video in three steps</h2>
  <div class="steps">
    <div class="step"><h3>Choose your video</h3><p>Pick one from Photos, or several at once.</p></div>
    <div class="step"><h3>Pick a preset</h3><p>High keeps the resolution, Medium scales to 720p, Low to 480p.</p></div>
    <div class="step"><h3>Compress and share</h3><p>Save it to Photos or send it on. Delete the original if you want the space.</p></div>
  </div>
</div></section>
<section id="screenshots" aria-labelledby="shots-h"><div class="wrap"><h2 id="shots-h" class="center">A look inside</h2>
  <div class="shot-scroll" tabindex="0" role="region" aria-label="Screenshots">{"".join(f'<figure class="shot"><img src="assets/shot-{n}.webp" alt="{x}" width="488" height="1056" loading="lazy"></figure>' for n, x in SHOTS)}</div>
</div></section>
<section id="guides" class="shots" aria-labelledby="guides-h"><div class="wrap"><h2 id="guides-h" class="center">Guides</h2>
  <div class="grid cols-3">{cards(["how-to-compress-a-video-on-iphone", "video-size-limits", "find-largest-videos-on-iphone", "compress-video-for-whatsapp-iphone", "compress-video-for-discord-iphone", "compress-video-for-email-iphone", "free-up-iphone-storage-compress-videos", "compress-4k-video-on-iphone", "iphone-video-size-per-minute"], "guides/")}</div>
  <p class="center more"><a class="btn btn-ghost" href="guides/">All guides</a></p>
</div></section>
<section id="faq" aria-labelledby="faq-h"><div class="wrap"><h2 id="faq-h" class="center">Questions and answers</h2>{faqs(home_faq)}</div></section>
<section aria-labelledby="cta-h"><div class="wrap"><div class="cta-band"><h2 id="cta-h">Make room for the next video</h2><p>Kompresso is free to download for iPhone and iPad.</p>{BADGE}</div></div></section>
<script src="js/calculator.js" defer></script><script src="js/home.js" defer></script>''',
[{"@type": "WebSite", "@id": BASE + "/#site", "name": "Kompresso", "url": BASE + "/", "inLanguage": "en", "publisher": {"@id": BASE + "/#org"}}, ORG,
 {"@type": "MobileApplication", "@id": BASE + "/#app", "name": "Kompresso", "alternateName": "Video Compressor - Kompresso", "operatingSystem": "iOS 15.0 or later, iPadOS 15.0 or later", "applicationCategory": "MultimediaApplication", "url": BASE + "/", "downloadUrl": APP, "installUrl": APP, "image": BASE + "/assets/icon-512.png", "screenshot": [f"{BASE}/assets/shot-{n}.webp" for n, _ in SHOTS],
  "description": "A video compressor for iPhone and iPad that shows the new size before it starts, sorts videos by file size and compresses many at once, on the device.",
  "featureList": ["Presets for high, medium and low quality", "Bitrate, resolution, frame rate, format and codec settings", "H.265 (HEVC) and H.264", "MP4, MOV and M4V", "Batch compression", "Sort videos by file size", "Background processing on iOS 26 (Kompresso+)", "FastTrack engine for faster compression (Kompresso+)", "Works offline"],
  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": IG, "publisher": {"@id": BASE + "/#org"}, "sameAs": [APP], "subjectOf": {"@type": "Article", "headline": PRESS[0][1].strip("“”"), "url": PRESS[0][2], "publisher": {"@type": "Organization", "name": PRESS[0][0]}}}, faq_ld(home_faq)])
urls.insert(0, (BASE + "/", TODAY))

page("404.html", "Page not found | Kompresso", "This page doesn’t exist.", '<div class="wrap hub center"><h1>This page doesn’t exist</h1><p class="lead">It may have moved. The guides are a good place to look.</p><p class="more"><a class="btn btn-ghost" href="/guides/">All guides</a></p></div>', [], robots="noindex")
p404 = os.path.join(OUT, "404.html"); t = open(p404).read()
open(p404, "w").write(re.sub(r'(href|src)="(?!https?:|/|#|mailto:)(?:\./)?', r'\1="/', t))   # shown at any address

open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT, "llms.txt"), "w").write(f"""# Kompresso

> Kompresso is a video compressor for iPhone and iPad (iOS 15 or later). It compresses videos on the device, shows the new size before it starts, sorts videos by file size and compresses many at once. Free with a daily number of compressions, no ads, no watermark. Kompresso+ (subscription or one-time purchase) removes the limits and adds background processing on iOS 26 and the FastTrack Engine.

- App Store: {APP}
- Developer: Baris Ulas Cukur
- Rating: {RATING} from {RATINGS} App Store ratings worldwide ({CHECKED})
- Reviewed by {PRESS[0][0]}: {PRESS[0][1]} {PRESS[0][2]}
- Discussed on r/apple by its developer and users: {PRESS[1][2]}
- Keeps the recording date and other metadata by default
- Presets: High (same resolution, about 26% smaller for HEVC), Medium (720p), Low (480p)
- One minute of 4K at 60 fps: about 400 MB before, {after(400,2160,720)} MB with Medium

## Tools
- [iPhone video size calculator]({BASE}/video-size-calculator.html): size per minute, size after compressing, what fits where

## Guides
""" + "".join(f"- [{plain(g['h1'])}]({BASE}/guides/{g['slug']}.html): {plain(g['desc'])}\n" for g in G))
print(len(urls), "pages")
