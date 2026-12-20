#!/usr/bin/env python3
"""Static site generator for anacortesablehousing.org (no dependencies).

  python3 tools/build.py          # images load from the live WordPress.com site (works immediately)
  python3 tools/fetch_assets.py   # downloads every image into assets/img
  python3 tools/build.py --local  # images load from /assets/img (do this BEFORE the old site goes away)

Output goes to the repo root, which is what Cloudflare publishes (no build step on their side).
"""
import json, os, sys, datetime, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT   # Cloudflare publishes the repo root
STAGING = True   # True = noindex + robots Disallow. Set to False on launch day, rebuild, push.
LOCAL = "--local" in sys.argv
SITE = "https://anacortesablehousing.org"
UP = "https://anacortesablehousing.org/wp-content/uploads/"
DONATE = "https://www.paypal.com/donate?hosted_button_id=ZHXW657GUWTYY"   # canonical (confirmed by client)
EMAIL = "info@anacortesablehousing.org"
FB = "https://www.facebook.com/profile.php?id=61565450856638"
TODAY = datetime.date.today().isoformat()

# key -> (path under wp-content/uploads, local filename)
IMG = {
 "logo":      ("2024/09/able-housing-logo-sept-2024-1004432359-e1738354369867.jpg", "logo.jpg"),  # ORIGINAL, never modified
 "hero":      ("2024/09/aktion-club-mtg-sept-2024.jpg", "aktion-club-meeting.jpg"),
 "picnic":    ("2024/09/aktion-kiwanis-picnic-aug-2024.jpg", "aktion-kiwanis-picnic.jpg"),
 "fishing":   ("2024/09/michele-bailey-fishing-aug-2024.jpg", "michele-bailey-fishing.jpg"),
 "ecycle":    ("2025/02/feb-2025-e-cycle-nick-and-jason.jpg", "e-cycle-nick-and-jason.jpg"),
 "olympians": ("2024/09/special-olympians.jpg", "special-olympians.jpg"),
 "home1":     ("2026/08/1115-20th-st-image-edited.jpg", "home-1115-20th-st.jpg"),
 "home2":     ("2026/08/2009-n-ave-image-edited.jpg", "home-2009-n-ave.jpg"),
 "bruce":     ("2026/08/bruce-headshot-2026.jpeg", "bruce-henderson.jpeg"),
 "deb":       ("2026/02/deb-flory-2026.jpg", "deb-flory.jpg"),
 "steve":     ("2025/11/steve-henery.jpg", "steve-henery.jpg"),
 "john":      ("2026/08/john-doyle-headshot.jpeg", "john-doyle.jpeg"),
 "amy":       ("2025/02/amy-dec-2024.jpg", "amy-morris-young.jpg"),
 "donna":     ("2025/02/donna-erlandson.jpg", "donna-erlandson.jpg"),
 "eric":      ("2025/02/eric.jpg", "eric-johnson.jpg"),
 "brooks":    ("2025/02/brooks.jpg", "brooks.jpg"),
 "curt":      ("2025/02/curt-johnson-meal-on-wheels-2024.jpg", "curt-johnson-meals-on-wheels.jpg"),
 "p_king26":  ("2025/02/screenshot-2026-02-25-at-08.53.13.png", "press-king5-2026.png"),
 "p_skagit":  ("2025/02/skagit-article.png", "press-goskagit-2025.png"),
 "p_king25":  ("2025/02/king-5-thumbnail.png", "press-king5-2025.png"),
}
def img(k):
    return "/assets/img/" + IMG[k][1] if LOCAL else UP + IMG[k][0]

VIDEOS = {  # guid -> poster file name on videos.files.wordpress.com
 "X8OAWP5b": "original_mp4_hd_1080p.original.jpg",
 "mPmI2jer": "aahi-powerpoint-video-march-2025_mp4_hd_1080p.original.jpg",
 "2Dd8MlJF": "aahi_mp4_hd_1080p.original.jpg",
}
def video(guid, title, caption=""):
    poster = f"https://videos.files.wordpress.com/{guid}/{VIDEOS[guid]}"
    embed = f"https://video.wordpress.com/embed/{guid}?hd=1&autoPlay=1"
    cap = f'<p class="video-cap">{title}<small>{caption}</small></p>' if title else ""
    return (f'<figure style="margin:0"><div class="video"><button type="button" data-embed="{embed}" data-title="{title}" '
            f'style="background-image:url(\'{poster}\')" aria-label="Play video: {title}"><span class="play"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg></span></button></div>{cap}</figure>')

ICON = {
 "home":'<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 "heart":'<path d="M20.8 5.6a5.2 5.2 0 0 0-7.4 0L12 7l-1.4-1.4a5.2 5.2 0 0 0-7.4 7.4L12 21.8l8.8-8.8a5.2 5.2 0 0 0 0-7.4z"/>',
 "users":'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.5-4 3.2-6 6.5-6s6 2 6.5 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M17 14c2.6.2 4.2 2 4.5 5"/>',
 "file":'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/><path d="M9 15l2 2 4-4"/>',
 "pin":'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "mega":'<path d="M3 11v2a1 1 0 0 0 1 1h3l8 4V6L7 10H4a1 1 0 0 0-1 1z"/><path d="M18.5 8.5a4.5 4.5 0 0 1 0 7"/>',
 "gift":'<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M5 12v8h14v-8"/><path d="M12 8c-1-3-5-3.5-5-1.2C7 8.4 9 8 12 8zm0 0c1-3 5-3.5 5-1.2C17 8.4 15 8 12 8z"/>',
 "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "fb":'<path d="M15 3h-2.5A4.5 4.5 0 0 0 8 7.5V10H5v4h3v7h4v-7h3l1-4h-4V7.5c0-.3.2-.5.5-.5H15z"/>',
}
def icon(name, cls=""):
    return f'<span class="icon {cls}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg></span>'

def mailto(subject): return f"mailto:{EMAIL}?subject={subject.replace(' ', '%20')}"
def donate_btn(label="Donate via PayPal", cls="btn-donate"):
    return f'<a class="btn {cls}" href="{DONATE}" target="_blank" rel="noopener">{label}</a>'

NAV = [("/our-mission/", "Our Mission"), ("/progress/", "Progress"), ("/about/", "About Us"), ("/contact-us/", "Contact")]

def header(active):
    cur = ' aria-current="page"'
    links = "".join('<a href="%s"%s>%s</a>' % (h, cur if h == active else "", t) for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="container bar">
<a class="brand" href="/" aria-label="Anacortes Able Housing Initiative, home"><img src="{img('logo')}" alt="" width="1099" height="845"><span class="brand-text">Anacortes Able<br>Housing Initiative</span></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="nav" id="site-nav" aria-label="Main">{links}{donate_btn("Donate", "btn-donate btn-sm")}</nav>
</div></header>'''

def footer():
    return f'''<footer class="site-footer"><div class="container">
<div class="foot-grid">
<div><img src="{img('logo')}" alt="Anacortes Able Housing Initiative logo" width="1099" height="845" loading="lazy">
<p>A parent-founded non-profit creating and sustaining supported living homes for adults with intellectual and developmental disabilities on Fidalgo Island, Washington.</p></div>
<div><h3>Explore</h3><ul><li><a href="/our-mission/">Our Mission</a></li><li><a href="/progress/">Progress</a></li><li><a href="/about/">About Us</a></li><li><a href="/donate/">Donate</a></li></ul></div>
<div><h3>Contact</h3><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li><li><a href="/contact-us/">Ways to get involved</a></li></ul></div>
<div><h3>Give</h3><p>Help us purchase, remodel and sustain the first homes.</p>{donate_btn("Donate via PayPal", "btn-donate btn-sm")}</div>
</div>
<div class="legal"><span>&copy; {datetime.date.today().year} Anacortes Able Housing Initiative. Federal 501(c)(3) non-profit status granted December 2024.</span><span>Anacortes, Washington</span></div>
</div></footer>'''

def press_strip(title="People are noticing"):
    return f'''<section class="bg-cream"><div class="container">
<div class="section-head"><p class="eyebrow">In the news</p><h2>{title}</h2></div>
<div class="press">
<a href="https://www.king5.com/article/news/local/skagit-county-nonprofit-receives-housing-adults-with-disabilities/281-107fcb2c-7c1c-4b23-acba-de8f7b209c27" target="_blank" rel="noopener" data-modal-embed="https://media.king5.com/embeds/video/responsive/281-cb3120ac-f9f8-4b9c-a469-7dc7626ddfa2/iframe" data-title="NBC King 5: Skagit County nonprofit receives grant" data-source="https://www.king5.com/article/news/local/skagit-county-nonprofit-receives-housing-adults-with-disabilities/281-107fcb2c-7c1c-4b23-acba-de8f7b209c27"><img src="{img('p_king26')}" alt="Screenshot of the NBC King 5 article about the AAHI grant" loading="lazy"><div><small>NBC King 5 News</small><strong>Skagit County nonprofit receives grant to build housing for adults with disabilities</strong><span>king5.com &middot; January 28, 2026</span></div></a>
<a href="https://www.goskagit.com/news/local_news/anacortes-group-confronts-disabled-housing-crisis/article_8f83b5b2-d9e6-11ef-ac8c-5fbedb9d241f.html" target="_blank" rel="noopener"><img src="{img('p_skagit')}" alt="Screenshot of the GoSkagit article about AAHI" loading="lazy"><div><small>GoSkagit.com</small><strong>New nonprofit confronts looming disabled housing crisis</strong><span>James Matson, Anacortes American &middot; January 22, 2025</span></div></a>
<a href="https://www.king5.com/video/news/local/aging-parents-seek-stable-care-for-disabled-children/281-f3bdc511-e64a-4242-ac06-8a3ffc85013c" target="_blank" rel="noopener" data-modal-embed="https://media.king5.com/embeds/video/responsive/281-f3bdc511-e64a-4242-ac06-8a3ffc85013c/iframe" data-title="NBC King 5: Aging parents seek stable care for disabled children" data-source="https://www.king5.com/video/news/local/aging-parents-seek-stable-care-for-disabled-children/281-f3bdc511-e64a-4242-ac06-8a3ffc85013c"><img src="{img('p_king25')}" alt="Thumbnail of the NBC King 5 video segment about AAHI" loading="lazy"><div><small>NBC King 5 News</small><strong>Aging parents seek stable care for disabled children</strong><span>king5.com &middot; January 30, 2025</span></div></a>
</div></div></section>'''

def cta(title="Help us build the first homes.", text="Every gift goes toward purchasing, remodeling and sustaining supported living homes so adults with disabilities can stay in the community they call home."):
    return f'''<section class="cta"><div class="container"><h2>{title}</h2><p>{text}</p>
<div class="btn-row">{donate_btn()}<a class="btn btn-light" href="{mailto("Volunteering with AAHI")}">Volunteer or donate land</a></div></div></section>'''

PAGES = []
def page(path, title, desc, body, og="hero", extra_ld=None):
    url = SITE + path
    ld = {"@context": "https://schema.org", "@type": "NGO", "name": "Anacortes Able Housing Initiative", "alternateName": "AAHI",
          "url": SITE + "/", "logo": UP + IMG["logo"][0], "email": EMAIL, "sameAs": [FB],
          "description": "Parent-founded non-profit creating and sustaining supported living homes for adults with intellectual and developmental disabilities on Fidalgo Island, Washington.",
          "areaServed": "Fidalgo Island, Anacortes, Washington"}
    STAGE_META = '<meta name="robots" content="noindex, nofollow">\n' if STAGING else ""
    doc = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{STAGE_META}<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Anacortes Able Housing Initiative"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{UP + IMG[og][0]}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1f1f63">
<link rel="icon" href="{img('logo')}"><link rel="apple-touch-icon" href="{img('logo')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/css/style.css">
<script>document.documentElement.classList.add("js")</script>
<script type="application/ld+json">{json.dumps(ld)}</script>
</head><body>
{header(path if path != "/" else None)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/site.js" defer></script>
</body></html>'''
    out = os.path.join(OUT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(OUT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)
    if path != "/404.html": PAGES.append(path)

# ---------------------------------------------------------------- HOME
home = f'''
<section class="hero"><div class="container hero-grid">
<div>
<p class="eyebrow">Fidalgo Island, Washington</p>
<h1>A home of their own, <em>in the community they love.</em></h1>
<p class="lead">Anacortes Able Housing Initiative is a parent-founded non-profit creating and sustaining perpetual supported living homes for adults with developmental disabilities, right here on Fidalgo Island.</p>
<div class="btn-row">{donate_btn()}<a class="btn btn-outline" href="/progress/">See our progress</a></div>
</div>
<div class="hero-photo"><img src="{img('hero')}" alt="Aktion Club members, their parents and supporters gathered at a community meeting in Anacortes" width="2048" height="1146" fetchpriority="high">
<div class="hero-badge"><strong>$4.5M</strong><span>awarded in January 2026 by the Washington State Department of Commerce Housing Trust Fund</span></div></div>
</div></section>

<section class="stats bg-indigo"><div class="container"><div class="stat-grid">
<div class="stat"><b>45</b><span>adults with IDD identified in Anacortes who need supported living</span></div>
<div class="stat"><b>0</b><span>supported living homes or caregiving agencies based in Anacortes today</span></div>
<div class="stat"><b>$4.5M</b><span>state housing grant awarded, the full amount requested</span></div>
<div class="stat"><b>2 of 3</b><span>first homes purchased, with remodeling underway</span></div>
</div></div></section>

<section><div class="container split">
<div class="reveal"><p class="eyebrow">Why we exist</p><h2>Our children are adults now. Their parents are aging.</h2>
<p>AAHI was formed by parents of adult children with intellectual and developmental disabilities (IDD) living in or near Anacortes. Most of these adults live with family or caregivers who are getting older themselves. If those caregivers can no longer provide a home, the State of Washington may place them in any available bed, far from the friends, jobs, routines and medical support that make up their lives.</p>
<p>The high cost of living on Fidalgo Island means there are currently no supported living homes in Anacortes, and no caregiving agencies based here. We are changing that.</p>
<div class="callout">When Brooks&rsquo;s 93-year-old caregiver retired, he was relocated to an Adult Family Home 45 minutes away, far from the community where he grew up.</div>
<div class="btn-row"><a class="btn btn-outline" href="/about/#trigger">Read the full story</a></div></div>
<img class="photo photo-sq reveal" src="{img('picnic')}" alt="Aktion Club members and friends enjoying a picnic by the water at a Kiwanis event" loading="lazy" width="869" height="869">
</div></section>

<section class="bg-cream"><div class="container">
<div class="section-head center"><p class="eyebrow">What we&rsquo;re building</p><h2>Homes, and peace of mind for the people who love them</h2></div>
<div class="cards c3">
<div class="card reveal">{icon("home")}<h3>Housing &amp; community</h3><p>Multiple supported living homes on Fidalgo Island, each tailored to its tenants: houses, apartments, duplexes, with caregiving shaped around individual needs. Everyone stays near their job, friends and community.</p></div>
<div class="card reveal">{icon("heart","red")}<h3>Support for families &amp; guardians</h3><p>AAHI serves the parents, siblings and caregivers too, offering the peace of mind that comes from knowing their loved one will have a protected, supported home when they can no longer provide one.</p></div>
<div class="card reveal">{icon("file","blue")}<h3>Shovel-ready projects</h3><p>We begin by buying and remodeling existing homes for those with the most urgent need, then grow toward village-style settings that offer affordable, sustainable housing for tenants and neighbors alike.</p></div>
</div>
<p style="text-align:center;margin-top:2rem"><a href="/our-mission/">Read our full mission &rarr;</a></p>
</div></section>

<section><div class="container">
<div class="section-head"><p class="eyebrow">The first homes</p><h2>Two homes. One shared heart.</h2>
<p class="lead">AAHI has purchased two of its first three homes. Remodeling for supported living is underway, with groundbreaking planned for spring 2027.</p></div>
<div class="cards c2">
<article class="home-card reveal"><img src="{img('home1')}" alt="Architectural rendering of the remodeled home at 1115 20th Street, Anacortes" loading="lazy" width="1600" height="905"><div><span class="tag">Remodel underway</span><h3>1115 20th Street</h3><p>Anacortes &middot; 4 bedrooms &middot; 4 bathrooms</p></div></article>
<article class="home-card reveal"><img src="{img('home2')}" alt="Architectural rendering of the remodeled home at 2009 N Avenue, Anacortes" loading="lazy" width="1600" height="907"><div><span class="tag">Remodel underway</span><h3>2009 N Avenue</h3><p>Anacortes &middot; 5 bedrooms &middot; 4 bathrooms</p></div></article>
</div></div></section>

<section class="bg-cream"><div class="container split">
<div class="reveal">{video("X8OAWP5b", "Board members &amp; parents: why we need your support", "Now and in the future")}</div>
<div class="reveal"><p class="eyebrow">In their own words</p><h2>Hear from our families</h2>
<p>Parents and board members share why supported living in Anacortes matters, and what it will mean for the 45 adults who work, make friends and thrive here.</p>
<p><a href="/our-mission/#videos">More videos &rarr;</a></p></div>
</div></section>

<section><div class="container">
<div class="section-head"><p class="eyebrow">Recent milestones</p><h2>From a parking-lot conversation to a $4.5M award</h2></div>
<div class="cards c3">
<div class="card"><p class="eyebrow">January 5, 2026</p><h3>$4.5M awarded</h3><p>AAHI received its full ask from the Washington State Department of Commerce Housing Trust Fund.</p></div>
<div class="card"><p class="eyebrow">January 30, 2025</p><h3>Featured on King 5 News</h3><p>The story of Curt Johnson and his parents aired on NBC affiliates across Washington.</p></div>
<div class="card"><p class="eyebrow">December 17, 2024</p><h3>501(c)(3) status granted</h3><p>Federal non-profit status let AAHI begin fundraising.</p></div>
</div>
<p style="margin-top:2rem"><a href="/progress/">See the full timeline &rarr;</a></p>
</div></section>

<section class="bg-cream"><div class="container">
<div class="section-head center"><p class="eyebrow">How you can help</p><h2>Four ways to be part of this</h2></div>
<div class="cards c4">
<div class="card">{icon("gift","red")}<h3>Donate</h3><p>Give securely through PayPal toward buying and remodeling homes.</p><p>{donate_btn("Donate", "btn-donate btn-sm")}</p></div>
<div class="card">{icon("pin")}<h3>Donate land or homes</h3><p>Property gifts to our foundation can become supported living homes.</p><p><a href="{mailto("Donating land or a home to AAHI")}">Email us &rarr;</a></p></div>
<div class="card">{icon("users","blue")}<h3>Volunteer</h3><p>Share your skills with the many needs of a growing non-profit.</p><p><a href="{mailto("Volunteering with AAHI")}">Email us &rarr;</a></p></div>
<div class="card">{icon("mega","red")}<h3>Spread the word</h3><p>Tell friends and neighbors about our vision and follow us on Facebook.</p><p><a href="{FB}" target="_blank" rel="noopener">Find us on Facebook &rarr;</a></p></div>
</div></div></section>
{press_strip()}
{cta()}'''
page("/", "Anacortes Able Housing Initiative | Supported living homes on Fidalgo Island",
     "A parent-founded non-profit creating perpetual supported living homes for adults with developmental disabilities in Anacortes, Washington. $4.5M state grant awarded January 2026.", home)

# ---------------------------------------------------------------- MISSION
mission = f'''
<section class="page-hero"><div class="container"><p class="eyebrow">Our mission</p><h1>Create and sustain perpetual supported living homes.</h1>
<p class="lead">For the developmentally disabled community here on Fidalgo Island, so they can live as independently as they can, close to the people and places they love.</p></div></section>

<section><div class="container">
<div class="section-head"><h2>What we do</h2></div>
<div class="cards c3">
<div class="card">{icon("home")}<h3>Housing &amp; community</h3>
<p>AAHI will create and sustain multiple supported living homes on Fidalgo Island.</p>
<p>Within the IDD community there is a wide spectrum of abilities and needs for support, so we will tailor each dwelling (house, apartment, duplex) and its caregiving to each tenant&rsquo;s needs.</p>
<p>Our goal is that <strong>all</strong> IDD individuals can continue to live in the Anacortes area, staying connected to their jobs, friends and wider community.</p></div>
<div class="card">{icon("heart","red")}<h3>Support families &amp; guardians</h3>
<p>AAHI is not only a resource for IDD individuals, but for those who love and care for them: parents, siblings and non-related caregivers.</p>
<p>One of our biggest motivators is peace of mind, assuring families that their vulnerable adults will live in a protected, supported home once caregivers can no longer provide one.</p></div>
<div class="card">{icon("file","blue")}<h3>Seek grants for shovel-ready projects</h3>
<p>In our first years as a foundation, we focus on buying and remodeling existing homes for the individuals and families with the most urgent need.</p>
<p>Over time, AAHI aims to develop land and build village-type settings that offer affordable, sustainable housing to IDD tenants and typical community members alike.</p></div>
</div></div></section>

<section class="bg-cream"><div class="container split">
<img class="photo photo-tall reveal" src="{img('ecycle')}" alt="Aktion Club members Nick and Jason at a monthly E-Cycle electronics collection, February 2025" loading="lazy" width="544" height="869" style="max-height:620px">
<div class="reveal"><p class="eyebrow">Who we&rsquo;re doing this for</p><h2>45 adults who work here, have friends here, and thrive here</h2>
<p>As of February 2025, AAHI has identified 45 IDD adults in our community who need supported living housing now and in the future.</p>
<p>That also means there are at least 45 parents, siblings, other family members or non-related caregivers who worry about what will happen if they can no longer provide a home and supportive care.</p>
<p><strong>AAHI hopes the needs of both will be met, now and in the future.</strong></p>
<div class="btn-row">{donate_btn()}<a class="btn btn-outline" href="/about/">Meet the board</a></div></div>
</div></section>

<section id="videos"><div class="container">
<div class="section-head"><p class="eyebrow">Watch</p><h2>Our members, our mission, our families</h2></div>
<div class="cards c2">
<div>{video("mPmI2jer", "Our members &amp; mission", "A brief video presentation, March 2025")}</div>
<div>{video("X8OAWP5b", "Board members &amp; parents: why we need your support", "Now and in the future")}</div>
</div></div></section>

<section class="bg-cream"><div class="container">
<div class="section-head"><p class="eyebrow">Our community</p><h2>The Anacortes Aktion Club</h2><p class="lead">Most of the people we serve belong to the Kiwanis Aktion Club. They work together, play together and make Anacortes a richer, more compassionate place.</p></div>
<div class="cards c3">
<img class="photo photo-wide" src="{img('hero')}" alt="Aktion Club members and parents at a club meeting" loading="lazy" width="2048" height="1146">
<img class="photo photo-wide" src="{img('olympians')}" alt="Anacortes Special Olympians" loading="lazy" width="480" height="640">
<img class="photo photo-wide" src="{img('picnic')}" alt="Aktion Club members at the Kiwanis picnic, August 2024" loading="lazy" width="869" height="869">
</div>
<p style="margin-top:2rem">City of Anacortes approves grant to Able Housing, March 12, 2025: <a href="https://www.goskagit.com/anacortes/news/anacortes-city-council-talks-about-use-of-federal-grant-funds/article_85c66424-feae-11ef-b72c-7767b59c0926.html" target="_blank" rel="noopener">read the GoSkagit report &rarr;</a></p>
</div></section>
{press_strip()}
{cta()}'''
page("/our-mission/", "Our Mission | Anacortes Able Housing Initiative",
     "AAHI will create and sustain tailored supported living homes on Fidalgo Island so adults with IDD can stay connected to their jobs, friends and community.", mission, og="picnic")

# ---------------------------------------------------------------- PROGRESS
TL = [
 ("January 5, 2026", "$4.5M awarded by the Washington State Housing Trust Fund", "AAHI was awarded its full ask of $4.5M from the Washington State Department of Commerce Housing Trust Fund. AAHI has purchased two of its first three homes, and remodeling for supported living for adults with IDD is underway, with groundbreaking in spring 2027.", True),
 ("January 30, 2025", "AAHI featured on King 5 News", "King 5 anchor Eric Wilkinson saw the AAHI story in the Skagit Herald and contacted Amy Morris-Young to schedule an interview with one of our Aktion Club families. Curt Johnson and his parents Iver and Cheryl welcomed the camera into their home, and the story aired that evening on NBC affiliates throughout Washington. AAHI has since heard from many people wishing to donate or volunteer. <a href=\"https://www.king5.com/video/news/local/aging-parents-seek-stable-care-for-disabled-children/281-f3bdc511-e64a-4242-ac06-8a3ffc85013c\" target=\"_blank\" rel=\"noopener\" data-modal-embed=\"https://media.king5.com/embeds/video/responsive/281-f3bdc511-e64a-4242-ac06-8a3ffc85013c/iframe\" data-title=\"NBC King 5: Aging parents seek stable care for disabled children\" data-source=\"https://www.king5.com/video/news/local/aging-parents-seek-stable-care-for-disabled-children/281-f3bdc511-e64a-4242-ac06-8a3ffc85013c\">Watch the video on King 5 &rarr;</a>", False),
 ("January 21, 2025", "AAHI retains Parkview as Development Consultant", "After a second Zoom and a review of costs and benefits, AAHI retained Marc Cote of Parkview Services as Development Consultant. Cote assists with grant writing, other funding options, and creating supported homes case by case, whether purchased or built.", False),
 ("December 19, 2024", "First public service announcement sent to local newspapers", "Media &amp; Communications lead Amy Morris-Young wrote AAHI&rsquo;s first PSA for the Anacortes American. Journalist James Matson interviewed AAHI board members and parents, and the story ran in the Anacortes American and Skagit Herald on January 22, 2025.", False),
 ("December 17, 2024", "Federal 501(c)(3) non-profit status granted", "Thanks to Deb Flory and Darene Follett, who completed the applications and all follow-up documentation, AAHI was granted non-profit status and could begin fundraising.", True),
 ("December 12, 2024", "First Zoom with Parkview Services", "Parkview explained that it could help with grant writing for Washington State Department of Commerce funds, and outlined the local funding applications required before submitting those grants.", False),
 ("November 25 &ndash; December 3, 2024", "Two meetings with the Developmental Disabilities Administration", "DDA officials confirmed support for our mission and shared what will be allowed and what resources already exist to move forward with fundraising. They recommended Parkview Services.", False),
 ("October 2, 2024", "Presentation to the City of Anacortes Housing Authority", "Eric Johnson and Amy Morris-Young presented a mission sheet and a dozen 8x10 photos of Aktion Club members who will need supported living, some sooner than others. Without exception, city officials pledged their support and asked for more specific models and plans.", False),
 ("August 27 &amp; September 24, 2024", "Two more monthly meetings", "Volunteers invited government entities, caregiving providers and local resources to help determine what housing projects would be viable.", False),
 ("July 30, 2024", "Website kickoff with a volunteer digital consultant", "A senior executive of a productivity and accessibility software company volunteered to help AAHI build a non-profit website. Amy Morris-Young had already created social media pages and placeholder emails.", False),
 ("May 28, June 25 &amp; July 23, 2024", "Name, logo and officers chosen", "Over three monthly meetings the Needs Survey was reviewed, and 44 disabled adults and their parents or caregivers were identified as needing supported housing. The name Anacortes Able Housing Initiative was chosen, along with a logo and founding officers: Bruce Henderson (President), Darene Follett (Vice President), Donna Erlandson (Secretary) and Amy Morris-Young (Media &amp; Communications).", False),
 ("April 22, 2024", "First Parents Housing Group meeting", "Parents and Kiwanis supporters met at the Anacortes Masonic Hall, in person and on Zoom, to discuss the spectrum of needs among Aktion Club members. Members were urged to complete the Needs Survey, and meetings were set for the fourth Thursday of each month.", False),
 ("January 30, 2024", "Parents tour Cascade Connections in Bellingham", "Through Donna Erlandson&rsquo;s connections, she and Doug Erlandson, Bruce Henderson and Eric Johnson toured Cascade Connections in Whatcom County. Also started by parents at a church in Lynden, it now provides supported living for over 40 disabled adults with more than 170 caregivers, in apartments, duplexes and houses. The seeds of best and sustainable practices were planted.", False),
 ("January 13, 2024", "It started in a parking lot", "At the monthly E-Cycle Saturday, Aktion Club parents Bruce Henderson and Doug Erlandson and Kiwanis liaison Eric Johnson stood in the freezing cold Frontier Lumber parking lot waiting for people to donate electronics. They began to ask what would happen to their adult children when parents became too old or infirm. They decided it was time to research options.", True),
]
tl = "".join(f'<li class="{"big" if big else ""}"><time>{d}</time><h3>{t}</h3><p>{p}</p></li>' for d, t, p, big in TL)
progress = f'''
<section class="page-hero"><div class="container"><p class="eyebrow">Our progress</p><h1>Many houses, one shared heart.</h1>
<p class="lead">Creating and sustaining supported living homes. Here is where we are.</p></div></section>

<section><div class="container">
<div class="cards c2">
<article class="home-card"><img src="{img('home1')}" alt="Architectural rendering of the remodeled home at 1115 20th Street, Anacortes" width="1600" height="905"><div><span class="tag">Remodel underway</span><h3>1115 20th Street, Anacortes</h3><p>4 bedrooms &middot; 4 bathrooms</p></div></article>
<article class="home-card"><img src="{img('home2')}" alt="Architectural rendering of the remodeled home at 2009 N Avenue, Anacortes" width="1600" height="907"><div><span class="tag">Remodel underway</span><h3>2009 N Avenue, Anacortes</h3><p>5 bedrooms &middot; 4 bathrooms</p></div></article>
</div>
<div class="callout" style="margin-top:2.5rem">On January 5, 2026, AAHI was awarded its full ask of $4.5M from the Washington State Department of Commerce Housing Trust Fund. Two of our first three homes are purchased, and groundbreaking is planned for spring 2027.</div>
</div></section>

<section class="bg-cream"><div class="container">
<div class="section-head"><p class="eyebrow">Timeline</p><h2>How we got here</h2></div>
<ol class="timeline">{tl}</ol>
</div></section>

<section><div class="container split">
<div>{video("2Dd8MlJF", "Anacortes Able Housing Initiative", "Overview video")}</div>
<div><p class="eyebrow">Be part of the next chapter</p><h2>The first homes are only the beginning.</h2>
<p>Beyond our first three homes, AAHI will look at more single-family homes, duplexes and apartments to meet the needs of the many IDD adults in our community, now and in the future.</p>
<div class="btn-row">{donate_btn()}<a class="btn btn-outline" href="/contact-us/">Get involved</a></div></div>
</div></section>
{press_strip()}
{cta()}'''
page("/progress/", "Our Progress | Anacortes Able Housing Initiative",
     "From a 2024 parking-lot conversation to a $4.5M state award: the timeline of Anacortes Able Housing Initiative and its first supported living homes.", progress, og="home1")

# ---------------------------------------------------------------- ABOUT
BOARD = [
 ("bruce", "Bruce Henderson", "President", "Dad of Michele"),
 ("deb", "Deb Flory", "Secretary", "Mom of Abby"),
 ("steve", "Steve Henery", "Vice President", "VP, Harborstone Credit Union, and uncle of Simon"),
 ("john", "John Doyle", "Construction Coordinator", "Dad of Stella"),
 ("amy", "Amy Morris-Young", "Treasurer / PR", "Mom of Nick Ring"),
 ("donna", "Donna Erlandson", "Government &amp; Benefits Liaison", "Mom of Sonja Erlandson"),
 ("eric", "Eric Johnson", "Member at Large &amp; Government Liaison", "Former City Councilman and founder of the Anacortes Family Center"),
]
people = "".join(f'<article class="person reveal"><img src="{img(k)}" alt="Portrait of {n}" loading="lazy"><div><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></div></article>' for k, n, r, b in BOARD)
about = f'''
<section class="page-hero"><div class="container"><p class="eyebrow">About us</p><h1>Parents, neighbors and friends building something that will outlast us.</h1>
<p class="lead">AAHI began in 2024 when a handful of Aktion Club parents asked what would happen to their adult children when they could no longer care for them. Today we are a federally recognized non-profit with a state grant and our first homes underway.</p></div></section>

<section><div class="container">
<div class="section-head"><p class="eyebrow">Our volunteer board</p><h2>Meet the board</h2></div>
<div class="board">{people}</div>
</div></section>

<section class="bg-cream" id="trigger"><div class="container split">
<div><p class="eyebrow">The trigger event</p><h2>The scenario most families of IDD people fear</h2>
<p>The long-time caregiver for Brooks, a beloved member of Aktion Club, retired at the age of 93.</p>
<p>After efforts to obtain local support were unsuccessful, the State of Washington relocated Brooks to an Adult Family Home.</p>
<p>That facility is 45 minutes away, far from the community in which Brooks grew up and thrived.</p>
<p><strong>AAHI exists so that no one in Anacortes has to face that choice.</strong></p></div>
<img class="photo photo-tall" src="{img('brooks')}" alt="Brooks, a longtime member of the Anacortes Aktion Club" loading="lazy" style="max-width:380px;justify-self:center">
</div></section>

<section><div class="container split">
<img class="photo photo-tall" src="{img('curt')}" alt="Curt Johnson volunteering with Meals on Wheels in 2024" loading="lazy" style="max-width:420px;justify-self:center">
<div><p class="eyebrow">By, for and in the community</p><h2>They work together, play together, and make Anacortes richer.</h2>
<p>Most of the 45 IDD individuals in Anacortes are members of the Kiwanis Aktion Club. They have been members for 15 years and competed in Special Olympics for more than 20.</p>
<p>They work together monthly to collect donated electronics at E-Cycle, and every year they fundraise for Skagit County&rsquo;s Meals on Wheels.</p>
<div class="btn-row"><a class="btn btn-primary" href="https://www.king5.com/article/news/local/skagit-county-nonprofit-receives-housing-adults-with-disabilities/281-107fcb2c-7c1c-4b23-acba-de8f7b209c27" target="_blank" rel="noopener" data-modal-embed="https://media.king5.com/embeds/video/responsive/281-cb3120ac-f9f8-4b9c-a469-7dc7626ddfa2/iframe" data-title="NBC King 5: Skagit County nonprofit receives grant" data-source="https://www.king5.com/article/news/local/skagit-county-nonprofit-receives-housing-adults-with-disabilities/281-107fcb2c-7c1c-4b23-acba-de8f7b209c27">Watch our $4.5M King 5 segment</a></div></div>
</div></section>
{press_strip()}
{cta()}'''
page("/about/", "About Us | Anacortes Able Housing Initiative",
     "Meet the parent-led volunteer board of Anacortes Able Housing Initiative and learn why we are building supported living homes on Fidalgo Island.", about, og="picnic")

# ---------------------------------------------------------------- DONATE
donate = f'''
<section class="page-hero"><div class="container"><p class="eyebrow">Donate</p><h1>Help us build the first homes.</h1>
<p class="lead">Your gift helps us purchase, remodel and sustain supported living homes so adults with disabilities can stay in the community they call home.</p>
<div class="btn-row">{donate_btn("Donate via PayPal")}</div>
<p style="margin-top:1rem;font-size:.95rem;color:var(--muted)">You&rsquo;ll be taken to PayPal&rsquo;s secure site to complete your gift. AAHI was granted federal 501(c)(3) non-profit status in December 2024.</p></div></section>

<section><div class="container split">
<div><p class="eyebrow">What your gift supports</p><h2>From a purchased house to a place called home</h2>
<ul class="ticks"><li>Purchasing existing homes and retrofitting them to ADA standards</li>
<li>Supported living tailored to each tenant&rsquo;s needs</li>
<li>Keeping adults with IDD near their jobs, friends and community in Anacortes</li>
<li>Building a sustainable, perpetual resource that will outlive us parents</li></ul>
<p>We have already purchased two of our first three homes, and a $4.5M state grant is helping fund their remodel. Private gifts help us do more, and sooner.</p></div>
<img class="photo photo-wide" src="{img('home2')}" alt="Architectural rendering of the home at 2009 N Avenue, Anacortes" loading="lazy" width="1600" height="907">
</div></section>

<section class="bg-cream"><div class="container">
<div class="section-head"><p class="eyebrow">Other ways to give</p><h2>Not every gift is a check</h2></div>
<div class="cards c3">
<div class="card">{icon("pin")}<h3>Donate land or a home</h3><p>Property donations to our foundation can become supported living homes.</p><p><a href="{mailto("Donating land or a home to AAHI")}">Talk with us &rarr;</a></p></div>
<div class="card">{icon("users","blue")}<h3>Volunteer your skills</h3><p>From construction to communications, there are many needs. Tell us what you can offer.</p><p><a href="{mailto("Volunteering with AAHI")}">Email us &rarr;</a></p></div>
<div class="card">{icon("mega","red")}<h3>Spread the word</h3><p>Share our story with friends, neighbors and organizations.</p><p><a href="{FB}" target="_blank" rel="noopener">Follow on Facebook &rarr;</a></p></div>
</div></div></section>'''
page("/donate/", "Donate | Anacortes Able Housing Initiative",
     "Donate through PayPal to help Anacortes Able Housing Initiative purchase, remodel and sustain supported living homes for adults with disabilities.", donate, og="home2")

# ---------------------------------------------------------------- CONTACT
contact = f'''
<section class="page-hero"><div class="container"><p class="eyebrow">Contact</p><h1>We&rsquo;d love to hear from you.</h1>
<p class="lead">Whether you want to donate, volunteer, offer property, or simply learn more, reach out.</p></div></section>
<section><div class="container split" style="align-items:start">
<div><ul class="contact-list">
<li><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><b>Facebook</b><a href="{FB}" target="_blank" rel="noopener">Anacortes Able Housing Initiative on Facebook</a></li>
<li><b>Location</b>Anacortes, Fidalgo Island, Washington</li></ul>
<div class="btn-row">{donate_btn()}</div></div>
<div class="cards" style="gap:1rem">
<a class="card" style="text-decoration:none;color:inherit" href="{mailto("Volunteering with AAHI")}">{icon("users","blue")}<h3>I want to volunteer</h3><p>Tell us about your skills and availability.</p></a>
<a class="card" style="text-decoration:none;color:inherit" href="{mailto("Donating land or a home to AAHI")}">{icon("pin")}<h3>I have land or a home to offer</h3><p>Start a conversation about a property gift.</p></a>
<a class="card" style="text-decoration:none;color:inherit" href="{mailto("Question for AAHI")}">{icon("mail","red")}<h3>I have a question</h3><p>Families, caregivers, press and partners are welcome.</p></a>
</div></div></section>'''
page("/contact-us/", "Contact Us | Anacortes Able Housing Initiative",
     "Contact Anacortes Able Housing Initiative to donate, volunteer, offer property or ask a question.", contact)

# ---------------------------------------------------------------- 404
page("/404.html", "Page not found | Anacortes Able Housing Initiative", "Page not found.",
     f'<section class="page-hero"><div class="container"><p class="eyebrow">404</p><h1>We couldn&rsquo;t find that page.</h1><p class="lead">It may have moved. Try one of these instead.</p><div class="btn-row"><a class="btn btn-primary" href="/">Home</a><a class="btn btn-outline" href="/progress/">Our progress</a>{donate_btn()}</div></div></section>')

# ---------------------------------------------------------------- plumbing files
os.makedirs(OUT, exist_ok=True)
urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in PAGES)
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n" if STAGING else f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(OUT, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/assets/img/*\n  Cache-Control: public, max-age=31536000, immutable\n")
open(os.path.join(OUT, "_redirects"), "w").write(
 "# Old WordPress.com URLs\n/2026/01/27/january-2026-4-5m-grant-award/  /progress/  301\n/2024/09/25/hello-world/  /  301\n/category/uncategorized/  /  301\n/feed/  /  301\n/author/*  /  301\n# Keep build tooling out of the public site\n/tools/*  /  302\n/README.md  /  302\n")
print(f"Built {len(PAGES)+1} pages -> {OUT}  ({'local' if LOCAL else 'live'} images)")
