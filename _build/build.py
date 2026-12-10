"""Build the six HTML pages, sitemap.xml and robots.txt for Whale Bay Realty.

Run:  python3 _build/build.py
Shared parts (head, header, footer, mobile bar, JSON-LD) live here once, so
every page stays consistent. Listings are NOT built here: edit js/listings.js.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://welcometothenextlevel.github.io/whale-bay-realty/"  # change when the custom domain is live
PHONE = "0431 557 367"
TEL = "+61431557367"
EMAIL = "[EMAIL]"
LICENCE = "[QLD LICENCE NUMBER]"
ABN = "35 746 434 179"
TAGLINE = "Local Knowledge. Real Experience. Genuine Results."
V = "3"  # bump to bust caches after CSS/JS changes
# Business name register (ASIC extract, 11 December 2026)
HOLDER = "Trudy Michelle Leedham"
REGISTERED = "6 November 2026"
BASE = "Urangan QLD 4655"
# Trudy's public profile with verified client reviews
RMA = "https://www.ratemyagent.com.au/real-estate-agent/trudy-leedham-bz607/sales/overview"
# Verified reviews on RateMyAgent: (who, where, summary, full wording).
# The summaries are in our own words and only QUOTE is verbatim.
# TO SHOW A CLIENT'S FULL WORDING: paste their review between the triple quotes of that entry
# (leave a blank line between paragraphs), then run  python3 _build/build.py
# The card then shows the client's words in quote marks instead of the summary.
QUOTE = ("We have no hesitation in recommending her.", "Sellers, Christies Beach, South Australia")
REVIEWS = [
    ("Sellers", "Christies Beach, South Australia",
     "Described Trudy as extremely experienced and helpful through the sale of their home. They pointed to her market knowledge and negotiating skills, and said any small problems were sorted out quickly.",
     """"""),
    ("First home buyers", "Adelaide's southern suburbs",
     "Found Trudy accommodating with their questions through what they called a daunting process. They valued her knowledge of the area, her negotiating on price, and that she arranged for them to meet the former owners and see the home again before settlement.",
     """"""),
    ("Sellers", "South Australia",
     "Appreciated being kept up to date throughout their sale, from open inspections to changes in a buyer's circumstances.",
     """"""),
]

SUBURBS = [
    ("Dundowran", "A semi-rural suburb on the western side of Hervey Bay, known for larger blocks and acreage between town and the coast."),
    ("Dundowran Beach", "A quiet beachside suburb at the western end of the Hervey Bay foreshore, with homes set close to the water."),
    ("Eli Waters", "A residential suburb known for its lakeside estates and walking paths, a short drive from the Pialba shopping centre."),
    ("Kawungan", "An established family suburb in central Hervey Bay, close to schools and an easy drive from the Esplanade."),
    ("Nikenbah", "A growing suburb on the southern edge of Hervey Bay, with newer housing estates and larger rural-residential blocks."),
    ("Pialba", "Hervey Bay's main commercial centre, with major shopping and services and the foreshore on its doorstep."),
    ("Point Vernon", "A peaceful suburb at the western point of the bay, known for its rocky foreshore, quiet streets and open water views."),
    ("River Heads", "A small waterside community at the mouth of the Mary River, where the vehicle barges leave for K'gari."),
    ("Scarness", "A central beachside suburb on the Esplanade, with cafés, parkland and a long, sheltered swimming beach."),
    ("Takura", "A rural-residential area on the outskirts of Hervey Bay, where acreage living sits within an easy drive of town."),
    ("Toogoom", "A relaxed coastal village west of Hervey Bay, set between the beach and Beelbi Creek."),
    ("Torquay", "A lively stretch of the Esplanade with cafés, restaurants and the calm beaches Hervey Bay is known for."),
    ("Urangan", "The eastern end of the Esplanade, home to the historic Urangan Pier and the Great Sandy Strait Marina."),
    ("Urraween", "A central residential suburb with newer estates, close to schools, shopping and medical services."),
    ("Walligan", "A rural locality on the fringe of Hervey Bay, with acreage properties and a quiet, country feel."),
    ("Wondunna", "A leafy residential suburb in southern Hervey Bay, popular with families for its established streets and parks."),
]
SUBURB_NAMES = [s for s, _ in SUBURBS]

# ---------------------------------------------------------------- icons
def icon(name, cls="ico"):
    p = {
        "phone": '<path d="M5.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 5.2 5.2l1.3-2 4 1.5v3a2 2 0 0 1-2.1 2A16 16 0 0 1 3.5 5.6a2 2 0 0 1 2-2.1z"/>',
        "mail": '<rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
        "pin": '<path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/>',
        "arrow": '<path d="M4 12h15M13.5 6.5 19 12l-5.5 5.5"/>',
        "bed": '<path d="M3 18.5v-11M3 14.5h18v4M21 14.5v-3a2.5 2.5 0 0 0-2.5-2.5H11v5.5"/><circle cx="7" cy="11.3" r="1.8"/>',
        "bath": '<path d="M4 12.5h16v2a4.5 4.5 0 0 1-4.5 4.5h-7A4.5 4.5 0 0 1 4 14.5zM6.5 12.5V6a2 2 0 0 1 3.7-1M7 19l-1 2M17 19l1 2"/>',
        "car": '<path d="M4.5 16.5v-4l2-5h11l2 5v4zM4.5 16.5V19M19.5 16.5V19M4.5 12.5h15"/><circle cx="8" cy="14.6" r=".6"/><circle cx="16" cy="14.6" r=".6"/>',
        "menu": '<path d="M4 8h16M4 16h16"/>',
        "close": '<path d="m6 6 12 12M18 6 6 18"/>',
        "home": '<path d="M4 11 12 4.5 20 11M6.5 9.5V19.5h11V9.5"/><path d="M10.5 19.5v-5h3v5"/>',
        "clip": '<rect x="5" y="4.5" width="14" height="16" rx="1.5"/><path d="M9 4.5V3.5h6v1M8.5 10h7M8.5 13.5h7M8.5 17h4"/>',
        "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 8.5-8.5M16 7l2.5 2.5M14 9l2 2"/>',
        "chat": '<path d="M4.5 5.5h15v10h-9l-4 3.5v-3.5h-2z"/>',
        "copy": '<rect x="8.5" y="8.5" width="11" height="11" rx="1.5"/><path d="M15.5 8.5v-3a1 1 0 0 0-1-1h-9a1 1 0 0 0-1 1v9a1 1 0 0 0 1 1h3"/>',
        "chev-l": '<path d="M14.5 5.5 8 12l6.5 6.5"/>',
        "chev-r": '<path d="M9.5 5.5 16 12l-6.5 6.5"/>',
        "ext": '<path d="M9 5.5H5.5v13h13V15M13 5.5h5.5V11M18.5 5.5 11 13"/>',
        "expand": '<path d="M4.5 9V4.5H9M15 4.5h4.5V9M19.5 15v4.5H15M9 19.5H4.5V15"/>',
    }[name]
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{p}</svg>'

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import logo_paths as LP

def mark_svg(cls):
    waves = "".join(f'<path fill="none" stroke="#2BA3B8" stroke-width="{w}" stroke-linecap="round" stroke-opacity="{o}" d="{d}"/>' for d, w, o in LP.WAVES)
    return f'<svg class="{cls}" viewBox="0 4 64 56" aria-hidden="true" focusable="false"><path fill="#C9A24B" d="{LP.TAIL}"/>{waves}</svg>'

def wave(cls="wave-rule"):
    return (f'<svg class="{cls}" viewBox="0 0 1200 24" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            '<path d="M0 12C100 3 200 3 300 12S500 21 600 12 800 3 900 12s200 9 300 0"/></svg>')

def pic(name, alt, sizes, w, h, lazy=True, cls="", small=None):
    """<img> with a 2-width WebP srcset. name like 'hb-sunrise', small = small width."""
    srcset = f'img/{name}-{small}.webp {small}w, img/{name}.webp {w}w' if small else f'img/{name}.webp {w}w'
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="img/{name}.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}>')

# ---------------------------------------------------------------- shared
NAV = [("appraisal.html", "Sell"), ("listings.html", "Buy"), ("about.html", "About"),
       ("hervey-bay.html", "Hervey Bay"), ("contact.html", "Contact")]

def jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "RealEstateAgent",
        "@id": SITE + "#agency",
        "name": "Whale Bay Realty",
        "url": SITE,
        "logo": SITE + "img/logo.svg",
        "image": SITE + "img/og-image.jpg",
        "slogan": TAGLINE,
        "description": "Boutique real estate agency in Hervey Bay, Queensland, run by director Trudy Leedham, with over 23 years of Australia wide sales.",
        "telephone": TEL,
        "email": EMAIL,
        "taxID": "ABN " + ABN,
        "founder": {"@type": "Person", "name": "Trudy Leedham", "jobTitle": "Director and Licensed Real Estate Agent", "sameAs": [RMA]},
        "foundingDate": "2026-11-06",
        "address": {"@type": "PostalAddress", "addressLocality": "Urangan", "addressRegion": "QLD",
                    "postalCode": "4655", "addressCountry": "AU"},
        "areaServed": [{"@type": "City", "name": "Hervey Bay, QLD"}]
                      + [{"@type": "Place", "name": f"{s}, QLD"} for s in SUBURB_NAMES]
                      + [{"@type": "AdministrativeArea", "name": "Fraser Coast, QLD"}],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

def head(file, title, desc, extra=""):
    url = SITE + ("" if file == "index.html" else file)
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0A1F33">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Whale Bay Realty">
<meta property="og:locale" content="en_AU">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Whale Bay Realty, Hervey Bay. {TAGLINE}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="css/style.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
{extra}{jsonld()}
</head>"""

def header(active):
    cur = ' aria-current="page"'
    links = "".join(f'<li><a href="{h}"{cur if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html"><img src="img/logo-white.svg" alt="Whale Bay Realty home" width="318" height="64"></a>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul>{links}</ul>
      <div class="nav-extra">
        <a class="btn btn-gold" href="appraisal.html">Get a free appraisal</a>
        <a class="btn btn-ghost-light" href="tel:{TEL}">{icon("phone")}Call {PHONE}</a>
      </div>
    </nav>
    <a class="header-phone" href="tel:{TEL}" aria-label="Call Trudy on {PHONE}">{icon("phone")}<span>{PHONE}</span></a>
    <a class="btn btn-gold btn-sm header-cta" href="appraisal.html">Free appraisal</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span class="nt-open">{icon("menu")}</span><span class="nt-close">{icon("close")}</span><span class="nt-label">Menu</span></button>
  </div>
</header>
<main id="main">"""

def cta_band(h="What is your home worth in today's market?",
             p="Book a free, no-obligation appraisal with Trudy. She will walk through your home with you and give you an honest price guide, backed by recent local sales."):
    return f"""
<section class="cta-band">
  <div class="wrap cta-inner">
    {wave("wave-rule wave-light")}
    <div class="cta-copy reveal">
      <h2>{h}</h2>
      <p>{p}</p>
    </div>
    <div class="cta-actions reveal">
      <a class="btn btn-gold btn-lg" href="appraisal.html">Get a free appraisal {icon("arrow")}</a>
      <a class="btn btn-ghost-light btn-lg" href="tel:{TEL}">{icon("phone")}Call Trudy on {PHONE}</a>
    </div>
  </div>
</section>"""

def footer(scripts=""):
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in [("index.html", "Home")] + NAV)
    return f"""
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="img/logo-white.svg" alt="Whale Bay Realty" width="318" height="64" loading="lazy">
        <p class="footer-tagline">{TAGLINE}</p>
      </div>
      <div>
        <h2 class="footer-h">Contact</h2>
        <ul class="footer-list">
          <li><a href="tel:{TEL}">{icon("phone")}{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a></li>
        </ul>
      </div>
      <div>
        <h2 class="footer-h">Service area</h2>
        <p class="footer-area">{icon("pin")}<span>Hervey Bay and the Fraser Coast, Queensland.<br>Based in {BASE}.</span></p>
      </div>
      <div>
        <h2 class="footer-h">Pages</h2>
        <ul class="footer-list footer-nav">{nav}</ul>
      </div>
    </div>
    <div class="footer-legal">
      <p>Trudy Leedham, Licensed Real Estate Agent, Licence {LICENCE}</p>
      <p>Whale Bay Realty is a business name registered with ASIC, held by {HOLDER}. ABN {ABN}</p>
      <p>© 2026 Whale Bay Realty</p>
      <p class="credit">Website by <a href="https://nextdigitalevel.com">Next Digital Level</a></p>
    </div>
  </div>
</footer>
<nav class="mobile-bar" aria-label="Quick contact">
  <a href="tel:{TEL}">{icon("phone")}<span>Call</span></a>
  <a href="mailto:{EMAIL}">{icon("mail")}<span>Email</span></a>
  <a class="mb-cta" href="appraisal.html">{icon("home")}<span>Free appraisal</span></a>
</nav>
{scripts}<script src="js/main.js?v={V}" defer></script>
</body>
</html>
"""

def reviews(tone="tone-sand"):
    def card(who, where, summary, full):
        paras = [html.escape(p.strip(), quote=False) for p in full.strip().split("\n\n") if p.strip()]
        if paras:
            paras[0] = "&ldquo;" + paras[0]
            paras[-1] = paras[-1] + "&rdquo;"
            body = '<blockquote class="review-full">' + "".join(f"<p>{p}</p>" for p in paras) + "</blockquote>"
        else:
            body = f"<p>{summary}</p>"
        return f'<li class="reveal"><p class="review-who">{who}<span>{where}</span></p>{body}</li>'
    items = "".join(card(*r) for r in REVIEWS)
    all_full = all(r[3].strip() for r in REVIEWS)
    note = "Verified reviews, as published on RateMyAgent." if all_full else "Summarised from Trudy's verified reviews."
    link = "See them on RateMyAgent" if all_full else "Read them in full on RateMyAgent"
    return f"""
<section class="section reviews {tone}">
  <div class="wrap">
    <div class="reviews-top">
      <div class="reviews-head reveal">
        <h2>What Trudy's clients have said</h2>
        <p>Verified client reviews from Trudy's years selling homes in Adelaide's southern suburbs, published on RateMyAgent.</p>
      </div>
      <blockquote class="big-quote reveal">
        <p>&ldquo;{QUOTE[0][:-1]}.&rdquo;</p>
        <footer>{QUOTE[1]}. Verified review on RateMyAgent.</footer>
      </blockquote>
    </div>
    <ul class="review-list">{items}</ul>
    <p class="reviews-source reveal"><span>{note}</span> <a class="text-link" href="{RMA}" target="_blank" rel="noopener">{link} {icon("ext")}</a></p>
  </div>
</section>"""

def registry():
    rows = [("Business name", "Whale Bay Realty"),
            ("Registered", f"With ASIC on {REGISTERED}"),
            ("Business name holder", HOLDER),
            ("ABN", ABN),
            ("Based in", "Urangan, Hervey Bay QLD 4655"),
            ("Agent licence", f"Queensland licence {LICENCE}")]
    return '<dl class="registry">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"

def page_head(h1, lead, crumb):
    return f"""
<section class="page-head">
  <div class="wrap">
    <p class="crumb"><a href="index.html">Home</a><span aria-hidden="true">/</span>{crumb}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>"""

LISTINGS_JS = f'<script src="js/listings.js?v={V}" defer></script>\n'

# ---------------------------------------------------------------- pages
def index():
    burbs = "".join(f'<li><a href="appraisal.html?suburb={s.replace(" ", "%20")}"><span>{s}</span>{icon("arrow")}</a></li>' for s in SUBURB_NAMES)
    body = f"""
<section class="hero">
  <div class="hero-bg" aria-hidden="true">{pic("hb-island", "", "100vw", 1900, 814, lazy=False, small=900)}</div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1><span class="h1-a">Selling in Hervey Bay?</span> <span class="h1-b">Deal directly with the director.</span></h1>
      <p class="lead">Over 23 years of Australia wide sales, now working for Hervey Bay homeowners.</p>
      <div class="btn-row">
        <a class="btn btn-gold btn-lg" href="appraisal.html">Get a free appraisal {icon("arrow")}</a>
        <a class="btn btn-ghost-light btn-lg" href="tel:{TEL}">{icon("phone")}Call Trudy on {PHONE}</a>
      </div>
      <p class="signature">{TAGLINE}</p>
    </div>
    <figure class="hero-portrait">
      <div class="portrait-wrap">
        <picture class="portrait-frame">
          <source type="image/webp" srcset="img/trudy-520.webp 520w, img/trudy.webp 688w" sizes="(min-width: 900px) 30vw, 78vw">
          <img src="img/trudy.jpg" width="688" height="860" alt="Trudy Leedham, director of Whale Bay Realty, smiling on the coast in a black blazer" fetchpriority="high" decoding="async" onerror="this.style.visibility='hidden'">
        </picture>
      </div>
      <figcaption><strong>Trudy Leedham</strong><span>Director and licensed real estate agent</span></figcaption>
    </figure>
  </div>
</section>

<section class="section why">
  <div class="wrap why-grid">
    <div class="why-intro reveal">
      <h2>Why Whale Bay Realty</h2>
      <p>A new agency in Hervey Bay, built on a long career in real estate. When you list with Whale Bay Realty, the person you meet at your appraisal is the person who sells your home.</p>
      <a class="text-link" href="about.html">Read Trudy's story {icon("arrow")}</a>
    </div>
    <ul class="why-list">
      <li class="reveal">
        <h3>You deal with the director herself, start to finish.</h3>
        <p>Trudy appraises your home, plans your marketing, runs your inspections and negotiates your sale. You always know who to call, and she always knows your home.</p>
      </li>
      <li class="reveal">
        <h3>Over 23 years of sales across three states and territories.</h3>
        <p>From Adelaide's southern suburbs to Darwin's waterfront marina homes, and now Hervey Bay. That experience across very different markets now works for Queensland sellers.</p>
      </li>
      <li class="reveal">
        <h3>A boutique agency, so your home is never one of hundreds.</h3>
        <p>Whale Bay Realty is deliberately small. Your home gets proper attention, a marketing plan made for it and regular, honest updates from the person selling it.</p>
      </li>
    </ul>
  </div>
</section>

<div class="panorama" data-parallax>
  {pic("hb-sunrise", "Sunrise over the wet sand and calm water of Hervey Bay at low tide", "100vw", 1800, 1013, small=900)}
  <p class="photo-note">Sunrise, Hervey Bay</p>
</div>
{reviews()}

<section class="section featured">
  <div class="wrap">
    <div class="section-head reveal">
      <h2>On the market now</h2>
      <a class="text-link" href="listings.html">View all listings {icon("arrow")}</a>
    </div>
    <div class="featured-slot" data-featured>
      <p class="muted">See Trudy's current listing on the <a href="listings.html">Buy page</a>.</p>
    </div>
  </div>
</section>

<section class="section process tone-sand">
  <div class="wrap">
    <div class="process-head reveal">
      <h2>How selling with Trudy works</h2>
      <p>Four clear stages, one point of contact. Trudy explains each step before it happens, so there are no surprises between the appraisal and settlement day.</p>
    </div>
    <ol class="steps">
      <li class="reveal"><span class="step-no">Step 1</span><h3>Free appraisal</h3><p>Trudy visits your home, walks through it with you and gives you a realistic price guide based on recent local sales. No cost and no obligation.</p></li>
      <li class="reveal"><span class="step-no">Step 2</span><h3>Tailored marketing plan</h3><p>A plan built around your home and the buyers most likely to want it, with a clear timeline and budget you agree on before anything goes live.</p></li>
      <li class="reveal"><span class="step-no">Step 3</span><h3>Inspections and negotiation</h3><p>Trudy runs the inspections herself, follows up every interested buyer and negotiates firmly for the best price and terms.</p></li>
      <li class="reveal"><span class="step-no">Step 4</span><h3>Sold and settled</h3><p>She stays with you through the contract, any conditions and settlement day, keeping you informed until the keys are handed over.</p></li>
    </ol>
    <div class="process-cta reveal"><a class="btn btn-navy btn-lg" href="appraisal.html">Start with a free appraisal {icon("arrow")}</a></div>
  </div>
</section>

<section class="section index">
  <div class="wrap index-grid">
    <div class="index-intro reveal">
      <h2>Selling across Hervey Bay</h2>
      <p>Whale Bay Realty is based in Urangan and works across Hervey Bay and the Fraser Coast. Choose your suburb to request a free appraisal from Trudy.</p>
      <a class="text-link text-link-light" href="hervey-bay.html">Read the suburb guide {icon("arrow")}</a>
      <figure class="index-photo">{pic("hb-wharf", "Looking out through the timber pylons under a pier at Hervey Bay at dusk", "(min-width: 900px) 36vw, 92vw", 1600, 1067, small=800)}<figcaption>Under the pier, Hervey Bay</figcaption></figure>
    </div>
    <ul class="index-list reveal">{burbs}</ul>
  </div>
</section>

<section class="section meet">
  <div class="wrap meet-grid">
    <div class="meet-media reveal">
      {pic("hb-jetty", "A long timber jetty reaching out over the water at Hervey Bay under a soft evening sky", "(min-width: 900px) 34vw, 70vw", 1100, 1375, small=700, cls="meet-photo")}
      <img class="meet-portrait" src="img/trudy-square.webp" width="500" height="500" alt="Portrait of Trudy Leedham" loading="lazy" decoding="async">
    </div>
    <div class="meet-copy reveal">
      <h2>Meet Trudy</h2>
      <p class="meet-lead">Trudy Leedham has spent over 23 years selling homes across Australia.</p>
      <p>Her career started in South Australia, in Adelaide's southern suburbs, and took her to Darwin, where she sold family homes, units and waterfront marina homes with First National Real Estate O'Donoghues. In late 2026 she chose Hervey Bay to open her own boutique agency, Whale Bay Realty.</p>
      <p>Her approach is simple: a personal, director-led service for every seller, with the experience of a long career behind it.</p>
      <div class="btn-row">
        <a class="btn btn-navy" href="about.html">More about Trudy {icon("arrow")}</a>
        <a class="btn btn-line" href="tel:{TEL}">{icon("phone")}{PHONE}</a>
      </div>
    </div>
  </div>
</section>
{cta_band()}"""
    return (head("index.html", "Real Estate Agent Hervey Bay | Whale Bay Realty, Trudy Leedham",
                 "Selling in Hervey Bay? Deal directly with director Trudy Leedham, with over 23 years of Australia wide sales. Book a free property appraisal or call 0431 557 367.")
            + header("index.html") + body + footer(LISTINGS_JS))


def appraisal():
    opts = "".join(f'<option value="{s}">{s}</option>' for s in SUBURB_NAMES + ["Other"])
    body = f"""
<section class="page-head page-head-form">
  <div class="wrap form-layout">
    <div class="form-intro">
      <p class="crumb"><a href="index.html">Home</a><span aria-hidden="true">/</span>Sell</p>
      <h1>What is your Hervey Bay home worth?</h1>
      <p class="lead">Request a free property appraisal from Trudy Leedham. She will look at your home in person and give you a realistic price guide, with the recent local sales behind it.</p>
      <ul class="ticks">
        <li>Free, with no obligation to list</li>
        <li>Done by the director herself, not a junior</li>
        <li>Over 23 years of Australia wide sales experience</li>
        <li>Covering Hervey Bay and the Fraser Coast</li>
      </ul>
      <div class="talk-card">
        <img src="img/trudy-square.webp" width="500" height="500" alt="Trudy Leedham" loading="lazy" decoding="async">
        <div>
          <p class="talk-title">Prefer to talk?</p>
          <p>Speak with Trudy directly.</p>
          <a class="btn btn-ghost-light" href="tel:{TEL}">{icon("phone")}Call Trudy on {PHONE}</a>
        </div>
      </div>
    </div>

    <div class="form-card" id="appraisal-form-card">
      <h2 class="form-title">Free property appraisal</h2>
      <p class="form-note">Fields marked * are required. Sending opens your email app with everything filled in.</p>
      <form id="appraisal-form" class="form" novalidate data-mailto-form="appraisal">
        <div class="field">
          <label for="f-name">Your name *</label>
          <input id="f-name" name="Name" type="text" autocomplete="name" required>
        </div>
        <div class="field-row">
          <div class="field">
            <label for="f-phone">Phone *</label>
            <input id="f-phone" name="Phone" type="tel" autocomplete="tel" inputmode="tel" required>
          </div>
          <div class="field">
            <label for="f-email">Email *</label>
            <input id="f-email" name="Email" type="email" autocomplete="email" required>
          </div>
        </div>
        <div class="field">
          <label for="f-address">Property address *</label>
          <input id="f-address" name="Property address" type="text" autocomplete="street-address" required>
        </div>
        <div class="field-row">
          <div class="field">
            <label for="f-suburb">Suburb *</label>
            <select id="f-suburb" name="Suburb" required>
              <option value="">Choose a suburb</option>{opts}
            </select>
          </div>
          <div class="field">
            <label for="f-type">Property type</label>
            <select id="f-type" name="Property type">
              <option value="">Choose a type</option><option>House</option><option>Unit</option><option>Townhouse</option><option>Land</option><option>Acreage</option>
            </select>
          </div>
        </div>
        <div class="field-row">
          <div class="field">
            <label for="f-beds">Bedrooms</label>
            <select id="f-beds" name="Bedrooms">
              <option value="">Choose</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6 or more</option><option>Not applicable</option>
            </select>
          </div>
          <div class="field">
            <label for="f-when">Thinking of selling</label>
            <select id="f-when" name="Thinking of selling">
              <option value="">Choose</option><option>Now</option><option>In 1 to 3 months</option><option>In 3 to 6 months</option><option>Just curious</option>
            </select>
          </div>
        </div>
        <div class="field">
          <label for="f-msg">Message</label>
          <textarea id="f-msg" name="Message" rows="4" placeholder="Anything Trudy should know, such as renovations, a good time to visit or your plans."></textarea>
        </div>
        <p class="form-error" role="alert" hidden></p>
        <button class="btn btn-gold btn-lg btn-block" type="submit">Request my free appraisal {icon("arrow")}</button>
      </form>
      <div class="form-success" hidden tabindex="-1">
        <h3>Thank you. Your email is ready to send.</h3>
        <p>Your email app should have opened with your details filled in. Just press send and Trudy will be in touch.</p>
        <p>If nothing opened, copy your details and email them to <a href="mailto:{EMAIL}">{EMAIL}</a>, or call Trudy on <a href="tel:{TEL}">{PHONE}</a>.</p>
        <div class="btn-row">
          <button class="btn btn-navy" type="button" data-copy>{icon("copy")}<span>Copy details</span></button>
          <a class="btn btn-line" href="tel:{TEL}">{icon("phone")}Call Trudy</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section after tone-white">
  <div class="wrap">
    <h2 class="reveal">What happens after you send it</h2>
    <ol class="after-list">
      <li class="reveal"><span class="num">1</span><p>Trudy contacts you personally to arrange a time that suits you.</p></li>
      <li class="reveal"><span class="num">2</span><p>She visits your home, listens to your plans and looks at what makes it stand out.</p></li>
      <li class="reveal"><span class="num">3</span><p>You receive an honest price guide and a clear picture of how she would market and sell it.</p></li>
    </ol>
  </div>
</section>
"""
    return (head("appraisal.html", "Free Property Appraisal Hervey Bay | Sell My House | Whale Bay Realty",
                 "Find out what your Hervey Bay home is worth. Request a free, no-obligation property appraisal from director Trudy Leedham, covering Urangan, Pialba, Point Vernon and all Hervey Bay suburbs.")
            + header("appraisal.html") + body + footer())


def listings():
    body = f"""{page_head("Property for sale in Hervey Bay", "Homes currently listed with Whale Bay Realty. Every enquiry goes straight to Trudy, who can answer your questions and arrange an inspection.", "Buy")}
<section class="section listings-section">
  <div class="wrap" data-listings>
    <p class="muted">Loading listings. If nothing appears, call Trudy on <a href="tel:{TEL}">{PHONE}</a>.</p>
  </div>
</section>
{cta_band("Thinking of selling? Get a free appraisal.", "If you own a home in Hervey Bay, find out what it could sell for. Trudy will give you an honest price guide at no cost.")}
<dialog class="lightbox" aria-label="Photo gallery">
  <div class="lb-frame">
    <img class="lb-img" alt="">
    <p class="lb-count" aria-live="polite"></p>
  </div>
  <button class="lb-btn lb-prev" type="button" aria-label="Previous photo">{icon("chev-l")}</button>
  <button class="lb-btn lb-next" type="button" aria-label="Next photo">{icon("chev-r")}</button>
  <button class="lb-btn lb-close" type="button" aria-label="Close gallery">{icon("close")}</button>
</dialog>
"""
    return (head("listings.html", "Property for Sale Hervey Bay | Whale Bay Realty Listings",
                 "Browse property for sale in Hervey Bay with Whale Bay Realty. View photos and details, then enquire directly with director Trudy Leedham on 0431 557 367.")
            + header("listings.html") + body + footer(LISTINGS_JS))


def about():
    body = f"""
<section class="about-hero">
  <div class="wrap about-grid">
    <div class="about-copy">
      <p class="crumb"><a href="index.html">Home</a><span aria-hidden="true">/</span>About</p>
      <h1>Meet Trudy Leedham</h1>
      <p class="lead">Director of Whale Bay Realty and a licensed real estate agent with over 23 years of Australia wide sales.</p>
      <div class="btn-row">
        <a class="btn btn-gold btn-lg" href="appraisal.html">Book a free appraisal {icon("arrow")}</a>
        <a class="btn btn-ghost-light btn-lg" href="tel:{TEL}">{icon("phone")}{PHONE}</a>
      </div>
    </div>
    <figure class="about-portrait">
      <div class="portrait-wrap">
        <picture class="portrait-frame">
          <source type="image/webp" srcset="img/trudy-520.webp 520w, img/trudy.webp 688w" sizes="(min-width: 900px) 32vw, 78vw">
          <img src="img/trudy.jpg" width="688" height="860" alt="Trudy Leedham, licensed real estate agent and director of Whale Bay Realty in Hervey Bay" fetchpriority="high" decoding="async" onerror="this.style.visibility='hidden'">
        </picture>
      </div>
    </figure>
  </div>
</section>

<section class="section story">
  <div class="wrap story-grid">
    <div class="story-text">
      <h2 class="reveal">A long career, a new agency</h2>
      <p class="reveal">Trudy Leedham has worked in real estate sales for over 23 years, in three different states and territories. Her career began in South Australia, selling homes in Adelaide's southern suburbs, including Christies Beach.</p>
      <p class="reveal">From there she moved to the Northern Territory and spent years with First National Real Estate O'Donoghues in Darwin. She sold everything from family homes and units to waterfront marina homes, in suburbs such as Cullen Bay, Stuart Park, Alawa and Anula.</p>
      <p class="reveal">In late 2026 she chose Hervey Bay to open her own boutique agency, Whale Bay Realty, based in Urangan. The reason is simple: she wanted to give local sellers a personal, director-led service, with the experience of a long career behind every sale. At Whale Bay Realty you deal with Trudy from the first conversation to settlement day.</p>
    </div>
    <blockquote class="pull reveal">
      {mark_svg("pull-mark")}
      <p>{TAGLINE}</p>
      <footer>Trudy Leedham</footer>
    </blockquote>
  </div>
</section>

<section class="section timeline-section tone-sand">
  <div class="wrap">
    <h2 class="reveal">Trudy's path to Hervey Bay</h2>
    <ol class="timeline">
      <li class="reveal"><span class="tl-dot" aria-hidden="true"></span><p class="tl-place">South Australia</p><h3>Adelaide's southern suburbs</h3><p>Where Trudy's sales career began, helping families buy and sell in Adelaide's south, including Christies Beach.</p></li>
      <li class="reveal"><span class="tl-dot" aria-hidden="true"></span><p class="tl-place">Northern Territory</p><h3>First National Real Estate O'Donoghues, Darwin</h3><p>Family homes, units and waterfront marina homes in Cullen Bay, Stuart Park, Alawa, Anula and beyond.</p></li>
      <li class="reveal"><span class="tl-dot" aria-hidden="true"></span><p class="tl-place">Queensland</p><h3>Hervey Bay</h3><p>Trudy chose Hervey Bay and the Fraser Coast as the place to build her own agency.</p></li>
      <li class="reveal tl-now"><span class="tl-dot" aria-hidden="true"></span><p class="tl-place">2026</p><h3>Whale Bay Realty</h3><p>A boutique, director-led agency for Hervey Bay homeowners, registered on {REGISTERED} and based in Urangan.</p></li>
    </ol>
  </div>
</section>

{reviews("tone-white")}

<section class="section details tone-sand">
  <div class="wrap details-grid">
    <div class="details-intro reveal">
      <h2>A registered, accountable business</h2>
      <p>Whale Bay Realty is a registered Australian business name, held personally by Trudy. When you sign with the agency, you know exactly who you are dealing with.</p>
    </div>
    <div class="reveal">{registry()}</div>
  </div>
</section>

<div class="panorama panorama-short" data-parallax>
  {pic("hb-jetty", "A long timber jetty reaching out over the water at Hervey Bay under a soft evening sky", "100vw", 1100, 1375, small=700)}
  <p class="photo-note">The jetty, Hervey Bay</p>
</div>
{cta_band("Work with Trudy on your sale.", "Start with a free appraisal. Trudy will visit your home, talk through your plans and give you an honest price guide.")}"""
    return (head("about.html", "About Trudy Leedham | Real Estate Agent Hervey Bay | Whale Bay Realty",
                 "Meet Trudy Leedham, director of Whale Bay Realty in Hervey Bay. Over 23 years of Australia wide sales across South Australia, the Northern Territory and Queensland.")
            + header("about.html") + body + footer())


def hervey_bay():
    cards = "".join(
        f"""<li class="suburb reveal"><h3>{s}</h3><p>{d}</p><a class="text-link" href="appraisal.html?suburb={s.replace(' ', '%20')}">Selling in {s}? Get a free appraisal {icon("arrow")}</a></li>"""
        for s, d in SUBURBS)
    body = f"""{page_head("Hervey Bay real estate, suburb by suburb", "Whale Bay Realty works across Hervey Bay and the Fraser Coast. Here is a short guide to the area and the suburbs Trudy covers.", "Hervey Bay")}
<section class="section area">
  <div class="wrap area-grid">
    <div class="area-text">
      <h2 class="reveal">Living in Hervey Bay</h2>
      <p class="reveal">Hervey Bay is known as the whale watching capital of Australia. Each year humpback whales rest in the calm, sheltered waters of the bay on their migration, and the town's long Esplanade runs along the water from Point Vernon to Urangan.</p>
      <p class="reveal">It is also the gateway to K'gari, the world's largest sand island, with barges leaving from River Heads. Brisbane is about 3.5 hours' drive south, which puts the city within reach while daily life stays relaxed and coastal.</p>
      <p class="reveal">For sellers, that mix of beachside streets, family suburbs and acreage means every home has its own buyer. Knowing which buyers suit your home is where a good agent earns their fee.</p>
    </div>
    <div class="area-media">
      <figure class="reveal">{pic("hb-whale", "A humpback whale surfacing in the deep blue water of Hervey Bay", "(min-width: 900px) 40vw, 92vw", 1200, 900, small=700)}<figcaption>Humpback whale in Hervey Bay</figcaption></figure>
      <figure class="reveal">{pic("kgari-lake", "Clear turquoise water and white sand at Lake McKenzie on K'gari", "(min-width: 900px) 30vw, 92vw", 1200, 800, small=700)}<figcaption>Lake McKenzie, K'gari</figcaption></figure>
    </div>
  </div>
</section>

<section class="section suburbs tone-sand">
  <div class="wrap">
    <div class="section-head reveal">
      <h2>Suburbs we cover</h2>
      <p>Thinking of selling? Choose your suburb to request a free appraisal from Trudy.</p>
    </div>
    <ul class="suburb-grid">{cards}</ul>
    <p class="suburb-other reveal">Your suburb not listed? Trudy covers the wider Fraser Coast too. <a href="appraisal.html?suburb=Other">Request an appraisal</a> or call <a href="tel:{TEL}">{PHONE}</a>.</p>
  </div>
</section>
{cta_band("Selling a home in Hervey Bay?", "Book a free, no-obligation appraisal with Trudy Leedham and find out what your home could sell for.")}"""
    return (head("hervey-bay.html", "Sell My House Hervey Bay | Suburb Guide | Whale Bay Realty",
                 "Hervey Bay suburb guide from Whale Bay Realty: Urangan, Pialba, Scarness, Torquay, Point Vernon, Eli Waters, Kawungan, Toogoom, River Heads and more. Free property appraisals.")
            + header("hervey-bay.html") + body + footer())


def contact():
    body = f"""{page_head("Contact Trudy Leedham", "Call, email or send a message. Every enquiry comes straight to Trudy, the director of Whale Bay Realty.", "Contact")}
<section class="section contact-section">
  <div class="wrap contact-grid">
    <div class="contact-details">
      <ul class="contact-list">
        <li><span class="cl-ico">{icon("phone")}</span><div><h2>Phone</h2><a href="tel:{TEL}">{PHONE}</a></div></li>
        <li><span class="cl-ico">{icon("mail")}</span><div><h2>Email</h2><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><span class="cl-ico">{icon("pin")}</span><div><h2>Based in</h2><p>Urangan, Hervey Bay QLD 4655. Trudy comes to you, anywhere in Hervey Bay and the Fraser Coast.</p></div></li>
      </ul>
      <div class="map">
        <iframe title="Map of Urangan, Hervey Bay, Queensland" src="https://www.google.com/maps?q=Urangan%20QLD%204655&amp;z=12&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      </div>
    </div>
    <div class="form-card">
      <h2 class="form-title">Send Trudy a message</h2>
      <p class="form-note">Sending opens your email app with your message ready to go.</p>
      <form id="contact-form" class="form" novalidate data-mailto-form="contact">
        <div class="field">
          <label for="c-name">Your name *</label>
          <input id="c-name" name="Name" type="text" autocomplete="name" required>
        </div>
        <div class="field-row">
          <div class="field">
            <label for="c-phone">Phone *</label>
            <input id="c-phone" name="Phone" type="tel" autocomplete="tel" inputmode="tel" required>
          </div>
          <div class="field">
            <label for="c-email">Email</label>
            <input id="c-email" name="Email" type="email" autocomplete="email">
          </div>
        </div>
        <div class="field">
          <label for="c-topic">I would like to</label>
          <select id="c-topic" name="Enquiry">
            <option>Sell my home</option><option>Ask about a listing</option><option>Ask a general question</option>
          </select>
        </div>
        <div class="field">
          <label for="c-msg">Message *</label>
          <textarea id="c-msg" name="Message" rows="5" required></textarea>
        </div>
        <p class="form-error" role="alert" hidden></p>
        <button class="btn btn-gold btn-lg btn-block" type="submit">Send message {icon("arrow")}</button>
      </form>
      <div class="form-success" hidden tabindex="-1">
        <h3>Thank you. Your email is ready to send.</h3>
        <p>Your email app should have opened with your message. Just press send.</p>
        <p>If nothing opened, copy your message and email it to <a href="mailto:{EMAIL}">{EMAIL}</a>, or call <a href="tel:{TEL}">{PHONE}</a>.</p>
        <div class="btn-row">
          <button class="btn btn-navy" type="button" data-copy>{icon("copy")}<span>Copy details</span></button>
          <a class="btn btn-line" href="tel:{TEL}">{icon("phone")}Call Trudy</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section details tone-sand">
  <div class="wrap details-grid">
    <div class="details-intro reveal">
      <h2>Business details</h2>
      <p>Whale Bay Realty is a registered Australian business name, held personally by Trudy Leedham.</p>
    </div>
    <div class="reveal">{registry()}</div>
  </div>
</section>
{cta_band()}"""
    return (head("contact.html", "Contact Whale Bay Realty | Real Estate Agent Hervey Bay",
                 "Contact Trudy Leedham at Whale Bay Realty, based in Urangan, Hervey Bay. Call 0431 557 367 for a free property appraisal across Hervey Bay and the Fraser Coast.")
            + header("contact.html") + body + footer())


PAGES = {"index.html": index, "appraisal.html": appraisal, "listings.html": listings,
         "about.html": about, "hervey-bay.html": hervey_bay, "contact.html": contact}

def main():
    for f, fn in PAGES.items():
        with open(os.path.join(ROOT, f), "w") as fh:
            fh.write(fn())
    urls = "".join(
        f"  <url><loc>{SITE}{'' if f == 'index.html' else f}</loc><lastmod>2026-12-10</lastmod><priority>{'1.0' if f in ('index.html', 'appraisal.html') else '0.8'}</priority></url>\n"
        for f in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    print("built", ", ".join(PAGES))

if __name__ == "__main__":
    main()
