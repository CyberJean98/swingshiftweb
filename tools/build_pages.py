"""Builds the legal pages with a shared header and footer.

Run: python3 tools/build_pages.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPDATED = "November 29, 2026"
EMAIL = "jeanberrios53@gmail.com"


def page(title, desc, body, depth, current=""):
    up = "../" * depth
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{up}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{up}assets/brand/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{up}assets/brand/apple-touch-icon.png">
<link rel="preload" href="{up}assets/fonts/instrument-serif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}assets/fonts/schibsted-grotesk-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}design-system/tokens.css">
<link rel="stylesheet" href="{up}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="topbar">
  <div class="wrap">
    <a class="brand" href="{up or './'}"><img src="{up}assets/brand/logo-dark-compact.svg" alt="Swing Shift Web" width="560" height="112"></a>
    <nav aria-label="Concept">
      <ul>
        {nav(up or './', 'Home', 'home')}
        {nav(up + 'brand/', 'Brand book', 'brand')}
        {nav(up + 'design-system/', 'Design system', 'ds')}
        {nav('https://github.com/CyberJean98/swingshiftweb', 'GitHub', '')}
      </ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="footer">
  <div class="wrap">
    <img src="{up}assets/brand/logo-dark.svg" alt="Swing Shift Web" width="560" height="112">
    <ul>
      <li><a href="{up}privacy/">Privacy</a></li>
      <li><a href="{up}terms/">Terms</a></li>
      <li><a href="{up}accessibility/">Accessibility</a></li>
      <li><a href="https://github.com/CyberJean98/swingshiftweb">Source on GitHub</a></li>
    </ul>
    <p>Fonts: Instrument Serif and Schibsted Grotesk, SIL Open Font License. No cookies, analytics or trackers.</p>
  </div>
</footer>
</body>
</html>
"""


def legal(h1, lede, sections, updated=UPDATED):
    parts = "".join(f'<section class="stack" aria-labelledby="s{i}"><h2 id="s{i}" style="font-size:var(--text-h3)">{h}</h2>{b}</section>'
                    for i, (h, b) in enumerate(sections))
    return f"""<div class="page-head"><div class="wrap stack"><h1>{h1}</h1><p class="lede">{lede}</p><p class="small muted">Last updated {updated}</p></div></div>
<div class="section"><div class="wrap stack-lg" style="max-width:48rem;margin-inline:auto;width:min(100% - 2 * var(--gutter), 48rem)">{parts}</div></div>"""


HUB = f"""
<div class="page-head" style="border-bottom:0">
  <div class="wrap two-col" style="align-items:center">
    <div class="stack-lg">
      <h1>Swing Shift Web</h1>
      <p class="lede">The brand, design system and website for Jean Berrios-Marquez's web design studio in Worcester, Massachusetts. Reliable, fast and honest websites, built like the liner notes on a great record.</p>
      <div class="btn-row"><a class="btn btn-primary" href="brand/">Open the brand book</a><a class="btn btn-secondary" href="design-system/">See the design system</a></div>
    </div>
    <img src="assets/brand/mark-light.svg" alt="" width="200" height="200" style="width:min(70vw, 22rem);justify-self:center">
  </div>
</div>
<section class="band-midnight section" aria-labelledby="whats">
  <div class="wrap stack-lg">
    <hr class="brass-rule">
    <h2 id="whats">What's in here</h2>
    <div class="side" style="border-color:var(--on-midnight-2)">
      <ol class="tracks">
        <li class="track" style="border-color:var(--rule-on-midnight)"><span class="track-code" style="color:var(--on-midnight-2)">01</span><span class="track-title"><a href="brand/">Brand book</a></span><span class="track-meta" style="color:var(--on-midnight-2)">Ready</span><span class="track-desc" style="color:var(--on-midnight-2)">The idea, voice, logo, color, type and the liner-notes details.</span></li>
        <li class="track" style="border-color:var(--rule-on-midnight)"><span class="track-code" style="color:var(--on-midnight-2)">02</span><span class="track-title"><a href="design-system/">Design system</a></span><span class="track-meta" style="color:var(--on-midnight-2)">Ready</span><span class="track-desc" style="color:var(--on-midnight-2)">Every color, size and live component the site is built from.</span></li>
        <li class="track" style="border-color:var(--rule-on-midnight)"><span class="track-code" style="color:var(--on-midnight-2)">03</span><span class="track-title">Homepage</span><span class="track-meta" style="color:var(--on-midnight-2)">Next</span><span class="track-desc" style="color:var(--on-midnight-2)">The track list of services, the catalog of work and the call to book.</span></li>
        <li class="track" style="border-color:var(--rule-on-midnight)"><span class="track-code" style="color:var(--on-midnight-2)">04</span><span class="track-title">WordPress theme</span><span class="track-meta" style="color:var(--on-midnight-2)">After the homepage</span><span class="track-desc" style="color:var(--on-midnight-2)">Installed on swingshiftweb.com, editable in the Site Editor.</span></li>
      </ol>
    </div>
  </div>
</section>
"""

PRIVACY = legal("Privacy policy", "Swing Shift Web collects as little as possible. This page explains what is collected, why, and your rights.", [
    ("Who we are", f"<p>Swing Shift Web is a web design studio run by Jean Berrios-Marquez in Worcester, Massachusetts. Contact: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
    ("What this site collects", "<p>This preview has no forms, no cookies, no analytics and no advertising trackers. Fonts are served from this site, not from a font service.</p><p>Like every website, the servers that deliver these pages keep short technical logs (IP address, browser type, the page requested and the time) to keep the site running and secure.</p>"),
    ("Visitor statistics", "<p>This design preview counts nothing. The live site at <a href=\"https://swingshiftweb.com/\">swingshiftweb.com</a> counts visits with Independent Analytics, which runs on that site's own server, uses no cookies and shares nothing with anyone else. It records the page, the referring site, browser and device type and rough location. IP addresses are used only to work out that location and are then turned into an anonymous code that changes every month; the address itself is not saved.</p>"),
    ("When you book a call", "<p>Calls are booked on <a href=\"https://swingshiftweb.com/book/\">swingshiftweb.com</a>. The booking page asks for your name, your email address and, if you like, a note about your project. The booking is added to Jean's Google Calendar with a Google Meet link, and the confirmation and reminder emails come from Jean's Gmail account. These details are used only to hold the call and prepare a quote.</p>"),
    ("When you email us", "<p>If you email us, we receive the details you choose to share, such as your name, email address and what your business needs. We use them only to reply to you and to prepare a quote. We never sell or rent personal information.</p>"),
    ("Service providers", "<ul><li><strong>Google</strong> (Calendar, Meet, Gmail and Drive) holds booked calls, hosts the video call, delivers email and stores backup copies of the live site, under Google's privacy policy.</li><li><strong>Cloudways</strong> hosts the live site and <strong>Cloudflare</strong> provides its domain name service and protects it from attacks.</li><li><strong>GitHub Pages</strong> hosts this design preview.</li></ul><p>Each keeps its own technical logs under its own privacy policy.</p>"),
    ("How long we keep it", "<p>Booking records and emails are kept while we work together and for up to three years afterward for records, then deleted. The live site keeps a copy of each email it sends for 14 days to check delivery, its security logs for 90 days, its backup copies for up to four weeks and its visitor statistics for two years. Server logs are kept by the hosting providers for their standard periods.</p>"),
    ("Your rights", f"<p>Wherever you live, you can ask to see, correct or delete the personal information we hold about you. Visitors in the EU and UK have these rights under the GDPR, and California residents under the CCPA. Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> and we will answer within 30 days.</p>"),
    ("Children", "<p>This site is not aimed at children under 13, and we do not knowingly collect their information.</p>"),
    ("Changes", "<p>If this policy changes, the new version will be posted here with a new date.</p>"),
], updated="December 5, 2026")

TERMS = legal("Terms of service", "The plain-language terms for using this site and for working with Swing Shift Web.", [
    ("Using this site", "<p>You may read and share this site. The brand, logo and written content belong to Swing Shift Web. The design system code is published on GitHub for reference.</p>"),
    ("Quotes and prices", "<p>Any price or timeline mentioned on this site or in a call is an estimate. Nothing is binding until we both agree to a written proposal.</p>"),
    ("Ownership of client work", "<p>When a project is paid in full, the client owns their website content, domain and hosting accounts. Open-source fonts and software keep their own licenses.</p>"),
    ("Sample work", "<p>Northbound Roofing, Brasa and Lockline Security are concept sites for fictional businesses, built to show the process.</p>"),
    ("Limitation of liability", "<p>This site is provided as is. To the extent the law allows, Swing Shift Web is not liable for indirect losses from using it. Nothing in these terms limits rights you have under Massachusetts consumer protection law, including Chapter 93A.</p>"),
    ("Governing law", "<p>These terms are governed by the laws of the Commonwealth of Massachusetts.</p>"),
    ("Contact", f"<p>Questions about these terms: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
])

A11Y = legal("Accessibility statement", "Swing Shift Web wants every visitor to be able to use this site, including people who use screen readers, keyboards or zoom.", [
    ("Our goal", "<p>We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA, the usual benchmark under the Americans with Disabilities Act.</p>"),
    ("What we've done", "<ul><li>Text contrast of at least 4.5:1, most of it well above</li><li>A skip link, clear headings and landmarks for screen readers</li><li>Visible focus rings for keyboard users</li><li>Pages that work at 200% zoom and on screens 320 pixels wide</li><li>Reduced motion for visitors who ask for it in their settings</li><li>Automated checks with axe-core on every page before release</li></ul>"),
    ("Known limitations", "<p>The portfolio screenshots are pictures of other websites; each links to the live site, which can be read directly.</p>"),
    ("Feedback", f"<p>If something on this site is hard to use, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. We will reply within 5 business days and fix what we can.</p>"),
])

if __name__ == "__main__":
    out = {
        "privacy/index.html": page("Privacy policy | Swing Shift Web", "How Swing Shift Web handles personal information.", PRIVACY, 1),
        "terms/index.html": page("Terms of service | Swing Shift Web", "Terms for using this site and working with Swing Shift Web.", TERMS, 1),
        "accessibility/index.html": page("Accessibility statement | Swing Shift Web", "Swing Shift Web's accessibility goal, measures and feedback contact.", A11Y, 1),
    }
    for rel, html in out.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html)
    print("built", ", ".join(out))
