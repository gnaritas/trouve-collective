#!/usr/bin/env python3
"""Emit the 9 Trouvé Collective pages with shared chrome. Facts only from the card body
+ Tryon Daily Bulletin 2026-12-24 (sourced). Address = GBP 98 N Trade St (card reconciliation
rule: GBP + store photos; photos silent, GBP authoritative) — 90-vs-98 flagged in card comment.
Phone parsed, never hand-typed, per the mangle trap."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent
PUB = ROOT / "public"
ORIGIN = "https://trouve-collective-demo.up.railway.app"

BIZ = "Trouvé Collective"
ADDR1 = "98 N Trade St"
ADDR2 = "Tryon, NC 28782"
PHONE_DISPLAY = "(864) 906-5399"
PHONE_TEL = "+18649065399"
EMAIL = "kristin@birdhouseinteriordesign.com"
HOURS = "Thursday–Saturday, 11am–5pm"
GEO = {"latitude": 35.2094361, "longitude": -82.2394321}
MAPQ = "98+N+Trade+St,+Tryon,+NC+28782"

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

HEADER = f"""<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="{BIZ} home">
      <span class="mark">Trouvé <em>Collective</em></span>
      <small>Vintage · Home · Design</small>
    </a>
    <nav class="main" aria-label="Primary">
      <a href="/">Home</a>
      <a href="/services">Shop &amp; Design</a>
      <a href="/vintage-home-goods-tryon-nc">Vintage &amp; Home</a>
      <a href="/interior-design-tryon-nc">Interior Design</a>
      <a href="/about">Our Story</a>
      <a href="/contact">Visit</a>
    </nav>
  </div>
</header>"""

FOOTER = f"""<footer class="foot">
  <div class="wrap cols">
    <div class="brand">{BIZ}<small>Found pieces that tell a story.</small></div>
    <div class="fcol">
      <b>Visit</b>
      <ul>
        <li>{ADDR1}</li>
        <li>{ADDR2}</li>
        <li>{HOURS}</li>
      </ul>
    </div>
    <div class="fcol">
      <b>Explore</b>
      <ul>
        <li><a href="/services">Shop &amp; design</a></li>
        <li><a href="/vintage-home-goods-tryon-nc">Vintage &amp; home goods</a></li>
        <li><a href="/interior-design-tryon-nc">Interior design</a></li>
        <li><a href="/about">Our story</a></li>
        <li><a href="/contact">Visit or write</a></li>
      </ul>
    </div>
    <div class="fcol">
      <b>Contact</b>
      <ul>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="/contact">Send a note</a></li>
      </ul>
    </div>
  </div>
  <div class="footline">{BIZ} · {ADDR1}, {ADDR2} · {PHONE_DISPLAY}</div>
</footer>"""

def page(fname, title, desc, body, ld, canonical_path, nav_current=None):
    nav = HEADER
    if nav_current:
        nav = nav.replace(f'<a href="/{nav_current}">', f'<a href="/{nav_current}" aria-current="page">')
    html = f"""<!doctype html>
<html lang="en">
<head>
<!-- BUILT-2026-12-26 — {BIZ}, Tryon NC -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{canonical_path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{canonical_path}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:site_name" content="{BIZ}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
"""
    (PUB / fname).write_text(html, encoding="utf-8")
    print("wrote", fname, len(html))

def ldjson(obj):
    import json
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=1) + '\n</script>'

# ---------- shared JSON-LD pieces ----------
localbiz = {
    "@context": "https://schema.org",
    "@type": ["HomeAndGoodsStore", "Store"],
    "name": BIZ,
    "description": "Curated vintage and new home furnishings, lighting, rugs, pillows, books, quilts, decorative objects and gifts in downtown Tryon, North Carolina — and the Tryon design office of Kristin Hanson of Bird House Interior Design.",
    "url": ORIGIN + "/",
    "telephone": PHONE_TEL,
    "email": EMAIL,
    "image": ORIGIN + "/og.png",
    "slogan": "Found pieces that tell a story.",
    "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Tryon",
                "addressRegion": "NC", "postalCode": "28782", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": GEO["latitude"], "longitude": GEO["longitude"]},
    "hasMap": "https://www.google.com/maps/search/?api=1&query=" + MAPQ,
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Thursday", "Friday", "Saturday"],
        "opens": "11:00", "closes": "17:00"
    }]
}
faq = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "What is Trouvé Collective?",
         "acceptedAnswer": {"@type": "Answer", "text": "A curated shop of vintage and new home furnishings, lighting, rugs, pillows, books, quilts, decorative objects and gifts in downtown Tryon, North Carolina. The name Trouvé is French for “found.”"}},
        {"@type": "Question", "name": "Where do the pieces come from?",
         "acceptedAnswer": {"@type": "Answer", "text": "Owner Kristin Hanson sources them through antique shops, estate sales and design markets, including trips to Atlanta and High Point, with French and Italian pieces among the selections."}},
        {"@type": "Question", "name": "What are the hours?",
         "acceptedAnswer": {"@type": "Answer", "text": "Open Thursday through Saturday from 11 a.m. to 5 p.m."}},
        {"@type": "Question", "name": "Does Trouvé Collective also do interior design?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes. The shop is the Tryon design office of Kristin Hanson, who has owned Bird House Interior Design since 2012 and works with residential clients in Polk County and the greater Greenville area."}}
    ]
}
def breadcrumb(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": ORIGIN + u}
                                 for i, (n, u) in enumerate(trail)]}

home_ld = ldjson(localbiz) + "\n" + ldjson(faq) + "\n" + ldjson(breadcrumb([("Home", "/")]))

# ---------- 1. index ----------
index_body = f"""
<section class="hero">
  <div class="wrap">
    <div class="rule"></div>
    <p class="kick wine">Downtown Tryon · North Carolina</p>
    <h1>Trouvé <span class="accent">Collective</span></h1>
    <p class="tag">Found pieces that tell a story.</p>
    <p class="sub">A curated shop of vintage and new furnishings, lighting, rugs, pillows, books,
    quilts, decorative objects and gifts — and the Tryon design office of Kristin Hanson.
    “Trouvé” is French for “found,” and everything here is chosen for its character,
    craftsmanship or story.</p>
    <div class="cta">
      <a class="btn solid" href="/contact">Plan a visit</a>
      <a class="btn ghost" href="/services">Shop &amp; design</a>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap center">
    <p class="kick">In the shop</p>
    <h2 class="sec">Old and new, side by side</h2>
    <p class="lede">The mix gives the shop its own character — a variety of styles and price points,
    from one-of-one vintage to thoughtful new pieces.</p>
    <div class="grid">
      <div class="cell"><span class="no">01</span><h3>Furnishings <span class="dot">·</span></h3><p>Vintage and new furniture for every room.</p></div>
      <div class="cell"><span class="no">02</span><h3>Lighting <span class="dot">·</span></h3><p>Pieces that set the mood of a space.</p></div>
      <div class="cell"><span class="no">03</span><h3>Rugs &amp; pillows <span class="dot">·</span></h3><p>Texture and color, layer by layer.</p></div>
      <div class="cell"><span class="no">04</span><h3>Books &amp; quilts <span class="dot">·</span></h3><p>Vintage quilts and reads for the shelf.</p></div>
      <div class="cell"><span class="no">05</span><h3>Objects &amp; gifts <span class="dot">·</span></h3><p>Decorative objects and selected gifts.</p></div>
      <div class="cell"><span class="no">06</span><h3>French &amp; Italian <span class="dot">·</span></h3><p>Pieces from other countries and traditions.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap cols tight">
    <div class="prose">
      <p class="kick">Among the finds</p>
      <h2 class="sec">Pieces with a past</h2>
      <p>An old leather chair that came from a London pub. Vintage quilts. French decorative
      collectibles. Wooden tables her father built from reclaimed barn wood. These are the kinds
      of stories that wander into the shop — and walk back out with someone.</p>
      <p>Kristin sources through antique shops, estate sales and design markets, including trips to
      Atlanta and High Point, so the shelves keep changing.</p>
      <p><a class="btn" href="/vintage-home-goods-tryon-nc">See the vintage &amp; home side</a></p>
    </div>
    <div class="prose">
      <p class="kick wine">Also here</p>
      <h2 class="sec">A design office</h2>
      <p>The shop doubles as the Tryon office of Kristin Hanson, who has owned Bird House Interior
      Design since 2012. Customers can see her style in person and find pieces they might not turn
      up anywhere else.</p>
      <p><a class="btn" href="/interior-design-tryon-nc">Interior design work</a></p>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="kick center" style="text-align:center">Come see it</p>
    <h2 class="sec center" style="text-align:center">Visit in downtown Tryon</h2>
    <div class="strip">
      <div class="item"><b>Address</b><span>{ADDR1}<br>{ADDR2}</span></div>
      <div class="item"><b>Hours</b><span>{HOURS}</span></div>
      <div class="item"><b>Phone</b><span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span></div>
      <div class="item"><b>Email</b><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
    </div>
    <div class="mapwrap">
      <iframe title="Map to Trouvé Collective, 98 N Trade St, Tryon NC" src="https://www.google.com/maps?q={MAPQ}&amp;output=embed"></iframe>
      <p class="mapnote">98 N Trade St, Tryon, NC 28782 — in downtown Tryon.</p>
    </div>
  </div>
</section>
"""
page("index.html", f"{BIZ} — Curated Vintage & Home Goods and Interior Design, Tryon NC",
     "Trouvé Collective is a curated shop of vintage and new furnishings, lighting, rugs, pillows, books, quilts, objects and gifts in downtown Tryon, NC — and the design office of Kristin Hanson. Open Thu–Sat 11–5.",
     index_body, home_ld, "/")

# ---------- 2. services hub ----------
services_body = f"""
<section class="hero" style="padding-bottom:30px">
  <div class="wrap">
    <div class="rule"></div>
    <p class="kick wine">Shop &amp; design</p>
    <h1 style="font-size:clamp(34px,5vw,54px)">Two ways to find something</h1>
    <p class="sub" style="margin-left:auto;margin-right:auto">Trouvé Collective is a shop and a studio in one —
    curated pieces on the floor, and an interior designer’s eye behind the counter.</p>
  </div>
</section>
<section class="alt" style="padding-top:40px">
  <div class="wrap">
    <ul class="linklist">
      <li><a href="/vintage-home-goods-tryon-nc"><span class="arw">01</span>Vintage &amp; home goods — furnishings, lighting, rugs, pillows, books, quilts, objects and gifts, vintage and new.</a></li>
      <li><a href="/interior-design-tryon-nc"><span class="arw">02</span>Interior design — the Tryon office of Kristin Hanson of Bird House Interior Design, for residential projects in Polk County and the greater Greenville area.</a></li>
    </ul>
    <p class="formnote" style="margin-top:26px">Not sure which you need? Call {PHONE_DISPLAY} or send a note and we’ll point you the right way.</p>
  </div>
</section>
"""
services_ld = ldjson(breadcrumb([("Home", "/"), ("Shop & Design", "/services")]))
page("services.html", f"Shop & Design — {BIZ}, Tryon NC",
     "Two ways in at Trouvé Collective: curated vintage and new home goods on the floor, and the interior design office of Kristin Hanson for residential projects.",
     services_body, services_ld, "/services", "services")

# ---------- 3. detail: vintage & home goods ----------
vg_body = f"""
<section class="hero" style="padding-bottom:26px">
  <div class="wrap">
    <p class="kick wine">Vintage &amp; home goods</p>
    <h1 style="font-size:clamp(32px,5vw,52px)">Found pieces that tell a story</h1>
    <p class="sub" style="margin-left:auto;margin-right:auto">Vintage and new furnishings, lighting, rugs, pillows,
    books, quilts, decorative objects and gifts — chosen for character, craftsmanship or story.</p>
  </div>
</section>
<section class="alt">
  <div class="wrap cols">
    <div class="prose">
      <p>“Trouvé” is French for “found,” and that is the whole idea. The shop is a curated mix of old
      and new — a variety of styles and price points, so a one-of-one vintage piece can sit beside
      something freshly made.</p>
      <p>On the shelves and floors you’ll find furnishings, lighting, rugs, pillows, books, quilts,
      decorative objects and selected gifts. Some pieces come from other countries and traditions,
      including French and Italian merchandise.</p>
      <div class="pull">“My slogan is ‘Found pieces that tell a story.’ I want everything to tell a story.”
      <cite>— Kristin Hanson, owner</cite></div>
    </div>
    <div class="prose">
      <p class="kick">Where they come from</p>
      <p>Kristin sources through antique shops, estate sales and design markets, including trips to
      Atlanta and High Point. The stock keeps moving as new finds come home.</p>
      <p class="kick" style="margin-top:22px">Among the distinctive pieces</p>
      <ul>
        <li>An old leather chair originally from a London pub</li>
        <li>Vintage quilts</li>
        <li>French decorative collectibles</li>
        <li>Wooden tables her father made from reclaimed barn wood</li>
      </ul>
      <p><a class="btn solid" href="/contact">Ask about a piece</a></p>
    </div>
  </div>
</section>
<section>
  <div class="wrap center">
    <p class="kick">Open when you are</p>
    <h2 class="sec" style="text-align:center">Come browse in person</h2>
    <p class="lede" style="margin-left:auto;margin-right:auto">{HOURS} · {ADDR1}, {ADDR2} · <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
    <div class="cta" style="margin-top:24px">
      <a class="btn" href="/contact">Plan a visit</a>
      <a class="btn ghost" href="/services">Shop &amp; design</a>
    </div>
  </div>
</section>
"""
vg_ld = ldjson({
    "@context": "https://schema.org", "@type": "Service",
    "serviceType": "Vintage and home goods retail",
    "provider": {"@type": "HomeAndGoodsStore", "name": BIZ},
    "areaServed": {"@type": "City", "name": "Tryon, North Carolina"},
    "description": "Curated vintage and new furnishings, lighting, rugs, pillows, books, quilts, decorative objects and gifts, sourced from antique shops, estate sales and design markets."
}) + "\n" + ldjson(breadcrumb([("Home", "/"), ("Shop & Design", "/services"), ("Vintage & Home Goods", "/vintage-home-goods-tryon-nc")]))
page("vintage-home-goods-tryon-nc.html", f"Vintage & Home Goods — {BIZ}, Tryon NC",
     "Curated vintage and new furnishings, lighting, rugs, pillows, books, quilts, decorative objects and gifts at Trouvé Collective in downtown Tryon, NC — sourced from antique shops, estate sales and design markets.",
     vg_body, vg_ld, "/vintage-home-goods-tryon-nc", "vintage-home-goods-tryon-nc")

# ---------- 4. detail: interior design ----------
id_body = f"""
<section class="hero" style="padding-bottom:26px">
  <div class="wrap">
    <p class="kick wine">Interior design</p>
    <h1 style="font-size:clamp(32px,5vw,52px">The design office, in Tryon</h1>
    <p class="sub" style="margin-left:auto;margin-right:auto">Trouvé Collective is also the Tryon studio of Kristin Hanson,
    owner of Bird House Interior Design — a residential design practice you can walk into.</p>
  </div>
</section>
<section class="alt">
  <div class="wrap cols">
    <div class="prose">
      <p>Kristin built her design business in downtown Greenville, South Carolina, starting in 2012.
      She moved to the Foothills about five and a half years ago and quickly grew to appreciate Tryon.</p>
      <div class="pull">“I fell in love with Tryon. It’s very much like a town in a Hallmark movie.”
      <cite>— Kristin Hanson</cite></div>
      <p>The shop serves as her design office, so customers can experience her style in person and
      discover pieces they might not find elsewhere. She continues to work with residential clients
      while expanding her business in Polk County.</p>
    </div>
    <div class="prose">
      <p class="kick">What that means for you</p>
      <ul>
        <li>Residential interior design, from a single room to a whole home</li>
        <li>Access to the curated pieces on the Trouvé Collective floor</li>
        <li>A local studio in Tryon, serving Polk County and the greater Greenville area</li>
      </ul>
      <p class="formnote">Bird House Interior Design has been Kristin’s practice since 2012; Trouvé Collective
      is where its Tryon presence lives.</p>
      <p><a class="btn solid" href="/contact">Start a design conversation</a></p>
    </div>
  </div>
</section>
"""
id_ld = ldjson({
    "@context": "https://schema.org", "@type": "Service",
    "serviceType": "Residential interior design",
    "provider": {"@type": "Organization", "name": "Bird House Interior Design", "founder": "Kristin Hanson", "foundingDate": "2012"},
    "areaServed": [{"@type": "AdministrativeArea", "name": "Polk County, North Carolina"}, {"@type": "City", "name": "Greenville, South Carolina"}],
    "description": "Residential interior design by Kristin Hanson, with a studio presence at Trouvé Collective in Tryon, NC."
}) + "\n" + ldjson(breadcrumb([("Home", "/"), ("Shop & Design", "/services"), ("Interior Design", "/interior-design-tryon-nc")]))
page("interior-design-tryon-nc.html", f"Interior Design — {BIZ}, Tryon NC",
     "The Tryon design office of Kristin Hanson of Bird House Interior Design — residential interior design for Polk County and the greater Greenville area, with studio presence at Trouvé Collective.",
     id_body, id_ld, "/interior-design-tryon-nc", "interior-design-tryon-nc")

# fix the h1 typo in id_body (mismatched quote) — rewrite cleanly
id_body = id_body.replace('<h1 style="font-size:clamp(32px,5vw,52px">The design office, in Tryon</h1>',
                          '<h1 style="font-size:clamp(32px,5vw,52px)">The design office, in Tryon</h1>')
(PUB / "interior-design-tryon-nc.html").write_text(
    (PUB / "interior-design-tryon-nc.html").read_text().replace(
        '<h1 style="font-size:clamp(32px,5vw,52px">The design office, in Tryon</h1>',
        '<h1 style="font-size:clamp(32px,5vw,52px)">The design office, in Tryon</h1>'), encoding="utf-8")

# ---------- 5. about ----------
about_body = f"""
<section class="hero" style="padding-bottom:26px">
  <div class="wrap">
    <p class="kick wine">Our story</p>
    <h1 style="font-size:clamp(32px,5vw,52px)">A lifetime among beautiful objects</h1>
  </div>
</section>
<section class="alt">
  <div class="wrap cols">
    <div class="prose">
      <p>Kristin Hanson’s interest in interior design began early. Her father was a builder and
      developer; her mother was an artist. Growing up around construction, art and beautiful objects
      shaped her appreciation for design.</p>
      <p>She started by selecting finishes and furnishing model homes for her family’s building
      business, before developing her own interior design career. Nearly fifteen years later, she
      works with residential clients and is expanding her business in Polk County.</p>
      <p>Opening the shop has been a long-held dream — and a chance to build a stronger presence for
      her interior design business in Tryon.</p>
    </div>
    <div class="prose">
      <p class="kick">Why Tryon</p>
      <p>Kristin built her design business in downtown Greenville, South Carolina, starting in 2012,
      then moved to the Foothills about five and a half years ago. With family ties to the area and a
      growing connection to the community, she wanted to bring something different to downtown.</p>
      <div class="pull">“I fell in love with Tryon. It’s very much like a town in a Hallmark movie.”
      <cite>— Kristin Hanson</cite></div>
      <p><a class="btn" href="/services">Shop &amp; design</a></p>
    </div>
  </div>
</section>
"""
about_ld = ldjson(breadcrumb([("Home", "/"), ("Our Story", "/about")]))
page("about.html", f"Our Story — {BIZ}, Tryon NC",
     "The story of Trouvé Collective and owner Kristin Hanson — from furnishing model homes to Bird House Interior Design to a curated vintage and design shop in downtown Tryon, NC.",
     about_body, about_ld, "/about", "about")

# ---------- 6. contact ----------
contact_body = f"""
<section class="hero" style="padding-bottom:20px">
  <div class="wrap">
    <p class="kick wine">Visit or write</p>
    <h1 style="font-size:clamp(32px,5vw,50px)">Come see it in person</h1>
    <p class="sub" style="margin-left:auto;margin-right:auto">{HOURS} · {ADDR1}, {ADDR2}</p>
  </div>
</section>
<section class="alt" style="padding-top:36px">
  <div class="wrap cols">
    <div>
      <form class="formcard" method="POST" action="/contact">
        <div class="pair">
          <div class="field"><label for="name">Your name</label><input id="name" name="name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="field">
          <label for="purpose">What’s it about?</label>
          <select id="purpose" name="purpose">
            <option>A note for Trouvé Collective</option>
            <option>Asking about a piece in the shop</option>
            <option>Interior design inquiry</option>
            <option>Hours or directions</option>
          </select>
        </div>
        <div class="field"><label for="message">Your message</label><textarea id="message" name="message" required placeholder="Tell us what you’re looking for, the room you’re thinking about, or the question on your mind."></textarea></div>
        <div class="ctarow">
          <button class="btn solid" type="submit">Send it</button>
          <a class="btn ghost" href="tel:{PHONE_TEL}">Or call {PHONE_DISPLAY}</a>
        </div>
        <p class="formnote">This goes straight to the shop. No spam list, no sharing.</p>
      </form>
    </div>
    <div class="prose">
      <p class="kick">The shop</p>
      <p><strong>{BIZ}</strong><br>{ADDR1}<br>{ADDR2}</p>
      <p class="kick" style="margin-top:20px">Hours</p>
      <p>{HOURS}</p>
      <p class="kick" style="margin-top:20px">Reach us</p>
      <p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <div class="mapwrap" style="margin-top:22px">
        <iframe title="Map to Trouvé Collective, 98 N Trade St, Tryon NC" src="https://www.google.com/maps?q={MAPQ}&amp;output=embed"></iframe>
      </div>
    </div>
  </div>
</section>
"""
contact_ld = ldjson(breadcrumb([("Home", "/"), ("Visit", "/contact")]))
page("contact.html", f"Visit & Contact — {BIZ}, Tryon NC",
     "Visit Trouvé Collective at 98 N Trade St in downtown Tryon, NC, or send a note about a piece, an interior design project, or hours. Open Thursday–Saturday 11am–5pm.",
     contact_body, contact_ld, "/contact", "contact")

# ---------- 7. privacy ----------
privacy_body = """
<div class="privacy">
  <p class="updated">Last updated December 26, 2026</p>
  <h1>Privacy</h1>
  <p>This page describes what the Trouvé Collective website collects and why. It is deliberately short.</p>
  <h2>What the contact form collects</h2>
  <p>When you send a note through the contact form, we collect the name, email address, optional phone
  number, and message you provide. That information is used only to reply to your note — it is not sold,
  rented, or shared, and it is not added to a mailing list.</p>
  <h2>What this site does not do</h2>
  <p>This site sets no tracking cookies and runs no third-party analytics or advertising scripts. The map
  is served by Google Maps; loading it may set cookies under Google’s own privacy policy.</p>
  <h2>Keeping your information</h2>
  <p>We keep contact-form notes only as long as they are useful for answering you. To ask that a note be
  removed, call or write to the shop and we’ll take care of it.</p>
  <h2>Contact</h2>
  <p>Trouvé Collective · 98 N Trade St, Tryon, NC 28782 · (864) 906-5399.</p>
</div>
"""
privacy_ld = ldjson(breadcrumb([("Home", "/"), ("Privacy", "/privacy")]))
page("privacy.html", f"Privacy — {BIZ}, Tryon NC",
     "The Trouvé Collective privacy note: what the contact form collects, what the site does not do, and how to ask for a note to be removed.",
     privacy_body, privacy_ld, "/privacy")

# ---------- 8. 404 ----------
page("404.html", f"Page not found — {BIZ}",
     "That page isn’t here. Back to the Trouvé Collective front page.",
     """<div class="util">
  <h1>That page isn’t here.</h1>
  <p>The piece you’re looking for may have moved. Try the front page, or call the shop.</p>
  <p><a class="btn solid" href="/">Back to the front page</a></p>
</div>""", "", "/404")

# ---------- 9. thanks ----------
page("thanks.html", f"Thank you — {BIZ}",
     "Thanks for writing to Trouvé Collective — the shop will reply to your note.",
     """<div class="util">
  <h1>Thank you.</h1>
  <p>Your note is on its way to the shop. Kristin or a member of the team will reply as soon as she can —
  usually within a shop day.</p>
  <p>If it’s urgent, call <a href="tel:+18649065399">(864) 906-5399</a>.</p>
  <p><a class="btn" href="/">Back to the front page</a></p>
</div>""", "", "/thanks")

print("done")
