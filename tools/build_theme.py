"""Builds the Swing Shift Web WordPress block theme in theme/swingshift and zips it to theme/swingshift.zip.

Every block is written by the helpers below so the saved markup matches what WordPress itself saves
(no invalid blocks in the Site Editor). Content mirrors index.html; tokens mirror design-system/tokens.css.

Run: python3 tools/build_theme.py
"""
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "theme" / "swingshift"
BOOK = "/book/"
EMAIL = "jeanberrios53@gmail.com"
UPDATED = "November 30, 2026"
VERSION = "1.0.8"


# ---------------------------------------------------------------- block helpers
def attrs(d):
    d = {k: v for k, v in d.items() if v not in (None, "", {})}
    return (" " + json.dumps(d, separators=(",", ":"), ensure_ascii=False)) if d else ""


def cls(*names):
    return " ".join(n for n in names if n)


def p(text, c=None):
    a = attrs({"className": c})
    klass = f' class="{c}"' if c else ""
    return f"<!-- wp:paragraph{a} -->\n<p{klass}>{text}</p>\n<!-- /wp:paragraph -->"


def h(level, text, c=None, anchor=None):
    a = attrs({"level": level if level != 2 else None, "anchor": anchor, "className": c})
    idattr = f' id="{anchor}"' if anchor else ""
    return f'<!-- wp:heading{a} -->\n<h{level} class="{cls("wp-block-heading", c)}"{idattr}>{text}</h{level}>\n<!-- /wp:heading -->'


def group(children, c=None, tag="div", anchor=None):
    a = attrs({"tagName": tag if tag != "div" else None, "anchor": anchor, "className": c, "layout": {"type": "default"}})
    idattr = f' id="{anchor}"' if anchor else ""
    inner = "".join(children)
    return f'<!-- wp:group{a} -->\n<{tag}{idattr} class="{cls("wp-block-group", c)}">{inner}</{tag}>\n<!-- /wp:group -->'


def button(text, href, style=None):
    c = f"is-style-{style}" if style else None
    a = attrs({"className": c})
    return (f'<!-- wp:button{a} -->\n<div class="{cls("wp-block-button", c)}"><a class="wp-block-button__link wp-element-button" '
            f'href="{href}">{text}</a></div>\n<!-- /wp:button -->')


def buttons(*items, c=None):
    a = attrs({"className": c})
    return f'<!-- wp:buttons{a} -->\n<div class="{cls("wp-block-buttons", c)}">{"".join(items)}</div>\n<!-- /wp:buttons -->'


def image(src, alt, c=None, href=None):
    a = attrs({"sizeSlug": "full", "linkDestination": "custom" if href else "none", "className": c})
    img = f'<img src="{src}" alt="{alt}"/>'
    if href:
        img = f'<a href="{href}">{img}</a>'
    return f'<!-- wp:image{a} -->\n<figure class="{cls("wp-block-image size-full", c)}">{img}</figure>\n<!-- /wp:image -->'


def ul(items, c=None):
    a = attrs({"className": c})
    lis = "".join(f"<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->" for i in items)
    return f'<!-- wp:list{a} -->\n<ul class="{cls("wp-block-list", c)}">{lis}</ul>\n<!-- /wp:list -->'


def pattern(slug):
    return f'<!-- wp:pattern {{"slug":"swingshift/{slug}"}} /-->'


def part(slug, tag):
    return f'<!-- wp:template-part {{"slug":"{slug}","tagName":"{tag}"}} /-->'


def uri(path):
    return f"<?php echo esc_url( get_theme_file_uri( '{path}' ) ); ?>"


def home(path="/"):
    return f"<?php echo esc_url( home_url( '{path}' ) ); ?>"


def php_pattern(title, slug, desc, body, inserter=True):
    ins = "" if inserter else " * Inserter: no\n"
    return (f"<?php\n/**\n * Title: {title}\n * Slug: swingshift/{slug}\n * Description: {desc}\n"
            f" * Categories: swingshift\n{ins} */\n?>\n{body}\n")


def wrap(children, c=None):
    return group(children, cls("ssw-wrap", c))


# ---------------------------------------------------------------- patterns
def header():
    links = [("Services and prices", "/#services"), ("Sample sites", "/#work"), ("How it works", "/#steps"), ("About", "/#about")]
    nav_links = "\n".join(
        f'<!-- wp:navigation-link {{"label":"{label}","url":"{home(path)}","kind":"custom","isTopLevelLink":true}} /-->'
        for label, path in links)
    nav = ('<!-- wp:navigation {"overlayMenu":"mobile","overlayBackgroundColor":"midnight","overlayTextColor":"sleeve",'
           '"className":"ssw-nav","layout":{"type":"flex","justifyContent":"right"}} -->\n' + nav_links + "\n<!-- /wp:navigation -->")
    return wrap([
        image(uri("assets/brand/logo-dark-compact.svg"), "Swing Shift Web, home", "ssw-logo", home("/")),
        nav,
        buttons(button("Book a free call", BOOK), c="ssw-header-cta"),
    ], "ssw-header-bar")


def hero():
    sleeve = group([
        group([
            group([p('Swing Shift <em>Web</em>', "ssw-sleeve-name"), p("Websites that keep time", "ssw-sleeve-tag")], "ssw-sleeve-title"),
            p("SSW-000", "ssw-sleeve-no"),
        ], "ssw-sleeve-top"),
        group([image(uri("assets/brand/mark-dark-bare.svg"), "", "ssw-sleeve-mark")], "ssw-sleeve-art"),
        group([
            group([p("Side A, Build", "ssw-sleeve-side"), ul(["<span>A1</span> One-page site", "<span>A2</span> Five-page site", "<span>A3</span> WordPress theme"])]),
            group([p("Side B, Protect", "ssw-sleeve-side"), ul(["<span>B1</span> Security checkup", "<span>B2</span> Accessibility check"])]),
        ], "ssw-sleeve-sides"),
    ], "ssw-sleeve")
    return group([wrap([
        group([
            h(1, "Websites for Worcester small businesses"),
            p("Custom websites coded by hand in Worcester, Massachusetts, with security and accessibility checked on every page before launch. One-page sites start at $500.", "ssw-lede"),
            buttons(button("Book a free call", BOOK), button("See prices", "#services", "outline")),
        ], "ssw-hero-text"),
        group([image(uri("assets/brand/disc.svg"), "", "ssw-disc"), sleeve], "ssw-hero-visual"),
    ], "ssw-split")], "ssw-hero", "section")


def track(code, title, price, desc):
    return group([
        p(code, "ssw-track-code"),
        h(4, title, "ssw-track-title"),
        p(price, "ssw-track-price"),
        p(desc, "ssw-track-desc"),
    ], "ssw-track")


def services():
    side_a = group([
        p("Side A", "ssw-side-label"), h(3, "New websites"),
        track("A1", "One-page website", "From $500", "Your services, hours and contact details on one fast page, live on your own domain."),
        track("A2", "Small-business website, up to 5 pages", "From $1,500", "Home, services, about, contact and one more page, in WordPress you can edit yourself."),
        track("A3", "Custom WordPress theme", "From $2,500", "A theme coded from scratch for your brand, with no page builder slowing it down."),
    ], "ssw-side")
    side_b = group([
        p("Side B", "ssw-side-label"), h(3, "Security and accessibility checks"),
        track("B1", "WordPress security checkup", "From $150", "Logins, plugins, updates and backups checked, with a written list of what to fix first."),
        track("B2", "Accessibility check", "From $200", "Every page tested against WCAG 2.1 AA, the usual ADA benchmark, with each problem and its fix listed."),
    ], "ssw-side")
    return group([wrap([
        group([h(2, "Services and starting prices", anchor="services-h"),
               p("Side A builds the site. Side B checks the one you already have. Each price is where a project starts; the written quote has the final number.", "ssw-lede")], "ssw-section-head"),
        group([side_a, side_b], "ssw-sides"),
        group([buttons(button("Book a free call", BOOK)), p("The quote comes in writing after the call.", "ssw-note")], "ssw-services-cta"),
    ])], "ssw-section", "section", "services")


def record(no, name, title, href, img, look):
    return group([
        image(uri(f"assets/work/{img}.webp"), f"The homepage of {name}", "ssw-record-art"),
        p(f"{no}, {name}", "ssw-record-no"),
        h(3, f'<a href="{href}">{title}</a>'),
        p(f"<span>Look</span> {look}", "ssw-record-credit"),
        p("<span>Includes</span> Brand book and WordPress theme", "ssw-record-credit"),
    ], "ssw-record", "article")


def work():
    return group([wrap([
        group([h(2, "Three sample sites with brand books", anchor="work-h"),
               p("Each concept site comes with a brand book, a design system, a WordPress theme and privacy, terms and accessibility pages. The businesses are fictional.", "ssw-lede")], "ssw-section-head"),
        group([
            record("SSW-001", "Northbound Roofing", "Website for a roofing company", "https://cyberjean98.github.io/northbound-roofing/", "northbound", "Clean and businesslike"),
            record("SSW-002", "Brasa", "Website for a pizza kitchen", "https://cyberjean98.github.io/brasa-restaurant/", "brasa", "Warm and local"),
            record("SSW-003", "Lockline Security", "Website for an IT security firm", "https://cyberjean98.github.io/lockline-security/", "lockline", "Dark and technical"),
        ], "ssw-catalog"),
    ])], "ssw-section ssw-work", "section", "work")


def statement():
    return group([wrap([
        p("One person builds your site, from the first call to launch day. You talk to the same person who writes the code, sets the price on paper and tests every page <strong>before it goes live</strong>.", "ssw-statement"),
    ])], "ssw-section ssw-statement-section ssw-dark", "section", "promise")


def step(n, title, text):
    return group([p(str(n), "ssw-step-no"), h(3, title), p(text)], "ssw-step")


def steps():
    return group([wrap([
        group([h(2, "How it works, in four steps", anchor="steps-h"),
               p("You see the plan and the price before any work starts, and the finished site is yours.", "ssw-lede")], "ssw-section-head"),
        group([
            group([
                step(1, "A free 20-minute call", "We go over your business, your customers and what the site has to do."),
                step(2, "A written price before work starts", "The price, the pages and the launch date on paper. Nothing is billed until you sign."),
                step(3, "Approve the website design", "You sign off on the colors and type, set out like this, and on a working draft."),
                step(4, "Launch the website on your domain", "The site runs on your domain and hosting, and you own all of it."),
            ], "ssw-steps"),
            image(uri("assets/work/design-system-colors.webp"), "The color page of the Swing Shift Web design system: midnight, sleeve, verdigris and brass swatches with their contrast ratios", "ssw-steps-art"),
        ], "ssw-split"),
        buttons(button("Book a free call", BOOK), c="ssw-steps-cta"),
    ])], "ssw-section", "section", "steps")


def about():
    credits = [("Based in", "Worcester, Massachusetts"), ("Served", "United States Navy veteran"),
               ("Security", "Google Cybersecurity Professional Certificate; studying for CompTIA Security+"),
               ("Languages", "English, Spanish and Portuguese"),
               ("Contributes to", "JAT Site Shield and JAT Shell Scanner, WordPress security plugins by Jeremy Anderson Tech: Spanish translations and testing")]
    return group([wrap([group([
        group([
            h(2, "About Jean Berrios-Marquez", anchor="about-h"),
            p("A web designer and developer in Worcester with a cybersecurity background, so every site starts with locked-down logins, current software and backups.", "ssw-lede"),
            group([p(f"<span>{k}</span> {v}", "ssw-credit") for k, v in credits], "ssw-credits"),
        ], "ssw-about-text"),
        group([image(uri("assets/brand/mark-dark-bare.svg"), "The Swing Shift Web mark: a record ringed like a planet")], "ssw-about-mark"),
    ], "ssw-split")])], "ssw-section ssw-about", "section", "about")


def footer():
    legal_links = " ".join([
        f'<a href="{home("/privacy/")}">Privacy</a>', f'<a href="{home("/terms/")}">Terms</a>',
        f'<a href="{home("/accessibility/")}">Accessibility</a>',
        '<a href="https://github.com/CyberJean98/swingshiftweb">Source on GitHub</a>'])
    return group([wrap([
        group([
            group([
                h(2, "Book a free 20-minute call", anchor="book-h"),
                p("Pick a time on the booking page. If you would rather write, email works too, in English, Spanish or Portuguese.", "ssw-lede"),
                group([buttons(button("Book a free call", BOOK)), p(f'<a href="mailto:{EMAIL}">Email Jean instead</a>', "ssw-mail")], "ssw-closing-actions"),
            ], "ssw-closing-cta"),
            group([
                h(3, "What to have ready for the call"),
                ul(["Your business name and what you sell", "The pages you think you need",
                    "One or two websites you like, from any business", "Your current site and domain, if you have them"]),
            ], "ssw-ready"),
        ], "ssw-split"),
        group([
            image(uri("assets/brand/logo-dark.svg"), "Swing Shift Web", "ssw-footer-logo"),
            p(legal_links, "ssw-footer-links"),
            p("© 2026 Swing Shift Web, Worcester, Massachusetts. No cookies for visitors and no ad trackers. Sample sites are concepts for fictional businesses.", "ssw-footer-note"),
        ], "ssw-legal"),
    ])], "ssw-closing", "div", "book")


# ---------------------------------------------------------------- legal pages
def legal_body(title, lede, sections, updated=UPDATED):
    blocks = [group([wrap([h(1, title), p(lede, "ssw-lede"), p(f"Last updated {updated}", "ssw-note")])], "ssw-page-head")]
    inner = []
    for head, parts in sections:
        inner.append(h(2, head))
        for kind, val in parts:
            inner.append(p(val) if kind == "p" else ul(val))
    blocks.append(group([group(inner, "ssw-prose")], "ssw-section ssw-legal-body"))
    return "".join(blocks)


MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
PRIVACY = ("Privacy policy", "Swing Shift Web collects as little as possible. This page explains what is collected, why, and your rights.", [
    ("Who we are", [("p", f"Swing Shift Web is a web design studio run by Jean Berrios-Marquez in Worcester, Massachusetts. Contact: {MAIL}.")]),
    ("What this site collects", [
        ("p", "This site has no advertising trackers and sets no cookies for visitors. Fonts are served from this site, not from a font service."),
        ("p", "WordPress sets login cookies only for the people who manage the site. Like every website, the servers that deliver these pages keep short technical logs (IP address, browser type, the page requested and the time). To protect the site, a security plugin also records sign-in attempts and suspicious requests, with the IP address and time.")]),
    ("Visitor statistics", [("p", "To learn which pages people read, this site counts visits with Independent Analytics, which runs on this site's own server and shares nothing with anyone else. It uses no cookies. It records the page, the site that sent you, your browser and device type and your rough location. Your IP address is used only to work out that location and is then turned into an anonymous code that changes every month; the address itself is not saved. People logged in to manage the site are not counted.")]),
    ("When you book a call", [("p", "The booking page asks for your name, your email address and, if you like, a note about your project. The booking is saved on this site and added to Jean's Google Calendar with a Google Meet link, and the confirmation and reminder emails are sent from Jean's Gmail account. These details are used only to hold the call and prepare a quote.")]),
    ("When you email us", [("p", "If you email us, we receive the details you choose to share, such as your name, email address and what your business needs. We use them only to reply to you and to prepare a quote. We never sell or rent personal information.")]),
    ("Service providers", [
        ("ul", ["<strong>Google</strong> (Calendar, Meet, Gmail and Drive) holds booked calls, hosts the video call, delivers the site's email and stores backup copies of the site, under Google's privacy policy.",
                "<strong>Cloudways</strong> hosts this site and <strong>Cloudflare</strong> provides its domain name service and protects it from attacks."]),
        ("p", "Each keeps its own technical logs under its own privacy policy.")]),
    ("How long we keep it", [("p", "Booking records and emails are kept while we work together and for up to three years afterward for records, then deleted. A copy of each email the site sends is kept for 14 days to check it was delivered. Security logs are kept for 90 days, backup copies of the site for up to four weeks, and visitor statistics for two years. Server logs are kept by the hosting providers for their standard periods.")]),
    ("Your rights", [("p", f"Wherever you live, you can ask to see, correct or delete the personal information we hold about you. Visitors in the EU and UK have these rights under the GDPR, and California residents under the CCPA. Email {MAIL} and we will answer within 30 days.")]),
    ("Children", [("p", "This site is not aimed at children under 13, and we do not knowingly collect their information.")]),
    ("Changes", [("p", "If this policy changes, the new version will be posted here with a new date.")]),
])
TERMS = ("Terms of service", "The plain-language terms for using this site and for working with Swing Shift Web.", [
    ("Using this site", [("p", "You may read and share this site. The brand, logo and written content belong to Swing Shift Web. The theme's code is published on GitHub for reference.")]),
    ("Quotes and prices", [("p", "Prices on this site are starting prices. Any price or timeline mentioned on this site or in a call is an estimate. Nothing is binding until we both agree to a written proposal.")]),
    ("Ownership of client work", [("p", "When a project is paid in full, the client owns their website content, domain and hosting accounts. Open-source fonts and software keep their own licenses.")]),
    ("Sample work", [("p", "Northbound Roofing, Brasa and Lockline Security are concept sites for fictional businesses, built to show the process.")]),
    ("Limitation of liability", [("p", "This site is provided as is. To the extent the law allows, Swing Shift Web is not liable for indirect losses from using it. Nothing in these terms limits rights you have under Massachusetts consumer protection law, including Chapter 93A.")]),
    ("Governing law", [("p", "These terms are governed by the laws of the Commonwealth of Massachusetts.")]),
    ("Contact", [("p", f"Questions about these terms: {MAIL}.")]),
])
A11Y = ("Accessibility statement", "Swing Shift Web wants every visitor to be able to use this site, including people who use screen readers, keyboards or zoom.", [
    ("Our goal", [("p", "We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA, the usual benchmark under the Americans with Disabilities Act.")]),
    ("What we've done", [("ul", ["Text contrast of at least 4.5:1, most of it 7:1 or better", "A skip link, clear headings and landmarks for screen readers",
                                 "Visible focus rings for keyboard users", "Pages that work at 200% zoom and on screens 320 pixels wide",
                                 "Reduced motion for visitors who ask for it in their settings", "Automated checks with axe-core before every release"])]),
    ("Known limitations", [("p", "The sample-site screenshots are pictures of other websites; each links to the live site, which can be read directly.")]),
    ("Feedback", [("p", f"If something on this site is hard to use, email {MAIL}. We will reply within 5 business days and fix what we can.")]),
])


# ---------------------------------------------------------------- templates
def template(main_blocks):
    main = f'<!-- wp:group {{"tagName":"main","anchor":"main","layout":{{"type":"default"}}}} -->\n<main id="main" class="wp-block-group">{main_blocks}</main>\n<!-- /wp:group -->'
    return f'{part("header", "header")}\n\n{main}\n\n{part("footer", "footer")}\n'


def page_main():
    return group([group([
        group(['<!-- wp:post-title {"level":1} /-->'], "ssw-wrap"),
    ], "ssw-page-head"), group(['<!-- wp:post-content {"layout":{"type":"default"},"className":"ssw-prose"} /-->'], "ssw-section ssw-legal-body")])


def index_main():
    query = ('<!-- wp:query {"queryId":1,"query":{"perPage":10,"postType":"post","order":"desc","orderBy":"date","inherit":true}} -->\n'
             '<div class="wp-block-query"><!-- wp:post-template -->\n'
             '<!-- wp:post-title {"isLink":true,"level":2} /-->\n<!-- wp:post-date /-->\n<!-- wp:post-excerpt /-->\n'
             '<!-- /wp:post-template -->\n<!-- wp:query-pagination -->\n<!-- wp:query-pagination-previous /-->\n<!-- wp:query-pagination-next /-->\n<!-- /wp:query-pagination -->\n'
             '<!-- wp:query-no-results -->\n' + p("Nothing here yet.") + '\n<!-- /wp:query-no-results --></div>\n<!-- /wp:query -->')
    return group([group([h(1, "Notes")], "ssw-wrap")], "ssw-page-head") + group([group([query], "ssw-prose")], "ssw-section ssw-legal-body")


def single_main():
    return group([group(['<!-- wp:post-title {"level":1} /-->', '<!-- wp:post-date /-->'], "ssw-wrap")], "ssw-page-head") + \
        group(['<!-- wp:post-content {"layout":{"type":"default"},"className":"ssw-prose"} /-->'], "ssw-section ssw-legal-body")


def notfound_main():
    return group([wrap([h(1, "That page isn't here"),
                        p("The link may be old or mistyped. The homepage has the services, prices and the booking link.", "ssw-lede"),
                        buttons(button("Go to the homepage", "/"))])], "ssw-page-head ssw-404")


# ---------------------------------------------------------------- theme.json
def theme_json():
    pal = [("midnight", "Midnight", "#1B2333"), ("midnight-2", "Midnight raised", "#2A3448"), ("sleeve", "Sleeve", "#EFEEE9"),
           ("sleeve-2", "Sleeve recessed", "#E4E2DB"), ("paper", "Paper", "#F8F7F3"), ("verdigris", "Verdigris", "#2F6F66"),
           ("verdigris-deep", "Verdigris deep", "#255A53"), ("brass", "Brass (on midnight only)", "#D4A24C"),
           ("ink-2", "Secondary text", "#3F4757"), ("on-midnight-2", "Secondary text on midnight", "#B9BFCC"), ("white", "White", "#FFFFFF")]
    return {
        "$schema": "https://schemas.wp.org/trunk/theme.json",
        "version": 3,
        "settings": {
            "appearanceTools": True,
            "useRootPaddingAwareAlignments": False,
            "layout": {"contentSize": "46rem", "wideSize": "76rem"},
            "color": {"defaultPalette": False, "defaultGradients": False, "defaultDuotone": False, "custom": False, "customGradient": False,
                      "palette": [{"slug": s, "name": n, "color": c} for s, n, c in pal]},
            "typography": {
                "defaultFontSizes": False, "fluid": False, "customFontSize": False,
                "fontFamilies": [
                    {"slug": "serif", "name": "Instrument Serif", "fontFamily": "\"Instrument Serif\", \"Iowan Old Style\", Georgia, serif",
                     "fontFace": [{"fontFamily": "Instrument Serif", "fontWeight": "400", "fontStyle": "normal", "fontDisplay": "swap", "src": ["file:./assets/fonts/instrument-serif-400.woff2"]},
                                  {"fontFamily": "Instrument Serif", "fontWeight": "400", "fontStyle": "italic", "fontDisplay": "swap", "src": ["file:./assets/fonts/instrument-serif-400-italic.woff2"]}]},
                    {"slug": "sans", "name": "Schibsted Grotesk", "fontFamily": "\"Schibsted Grotesk\", \"Segoe UI\", system-ui, sans-serif",
                     "fontFace": [{"fontFamily": "Schibsted Grotesk", "fontWeight": "400 900", "fontStyle": "normal", "fontDisplay": "swap", "src": ["file:./assets/fonts/schibsted-grotesk-variable.woff2"]}]},
                ],
                "fontSizes": [
                    {"slug": "small", "name": "Small", "size": "0.875rem"},
                    {"slug": "body", "name": "Body", "size": "1.0625rem"},
                    {"slug": "lede", "name": "Lede", "size": "clamp(1.1875rem, 1.05rem + 0.5vw, 1.375rem)"},
                    {"slug": "heading-3", "name": "Heading 3", "size": "clamp(1.5rem, 1.3rem + 0.6vw, 1.75rem)"},
                    {"slug": "heading-2", "name": "Heading 2", "size": "clamp(2.375rem, 1.6rem + 2.6vw, 3.5rem)"},
                    {"slug": "display", "name": "Display", "size": "clamp(2.5rem, 1.4rem + 3.6vw, 4.5rem)"},
                ],
            },
            "spacing": {"units": ["px", "rem", "%", "vw", "svh"], "defaultSpacingSizes": False,
                        "spacingSizes": [{"slug": str(i), "name": n, "size": s} for i, (n, s) in enumerate(
                            [("XS", "0.5rem"), ("S", "1rem"), ("M", "1.5rem"), ("L", "2rem"), ("XL", "3rem"), ("2XL", "4.5rem"), ("3XL", "7rem")], 1)]},
            "border": {"radius": True, "color": True, "width": True, "style": True},
            "shadow": {"defaultPresets": False},
        },
        "styles": {
            "color": {"background": "var(--wp--preset--color--sleeve)", "text": "var(--wp--preset--color--midnight)"},
            "typography": {"fontFamily": "var(--wp--preset--font-family--sans)", "fontSize": "var(--wp--preset--font-size--body)", "lineHeight": "1.6"},
            "spacing": {"blockGap": "1.5rem", "padding": {"top": "0", "right": "0", "bottom": "0", "left": "0"}},
            "elements": {
                "link": {"color": {"text": "var(--wp--preset--color--verdigris)"}, ":hover": {"color": {"text": "var(--wp--preset--color--verdigris-deep)"}}},
                "heading": {"typography": {"fontFamily": "var(--wp--preset--font-family--serif)", "fontWeight": "400", "lineHeight": "1.1"}},
                "h1": {"typography": {"fontSize": "var(--wp--preset--font-size--display)", "lineHeight": "1.02", "letterSpacing": "-0.02em"}},
                "h2": {"typography": {"fontSize": "var(--wp--preset--font-size--heading-2)", "letterSpacing": "-0.015em"}},
                "h3": {"typography": {"fontSize": "var(--wp--preset--font-size--heading-3)", "lineHeight": "1.2"}},
                "h4": {"typography": {"fontSize": "1.375rem", "lineHeight": "1.2"}},
                "button": {
                    "color": {"background": "var(--wp--preset--color--verdigris)", "text": "var(--wp--preset--color--white)"},
                    "border": {"radius": "6px"},
                    "typography": {"fontFamily": "var(--wp--preset--font-family--sans)", "fontWeight": "600", "fontSize": "1rem", "lineHeight": "1"},
                    "spacing": {"padding": {"top": "0.95rem", "bottom": "0.95rem", "left": "1.5rem", "right": "1.5rem"}},
                    ":hover": {"color": {"background": "var(--wp--preset--color--verdigris-deep)", "text": "var(--wp--preset--color--white)"}},
                    ":focus": {"outline": {"color": "var(--wp--preset--color--midnight)", "offset": "3px", "style": "solid", "width": "3px"}},
                },
            },
            "blocks": {
                "core/button": {"variations": {"outline": {
                    "color": {"background": "transparent", "text": "var(--wp--preset--color--midnight)"},
                    "border": {"color": "var(--wp--preset--color--midnight)", "width": "1px", "style": "solid"},
                    "spacing": {"padding": {"top": "calc(0.95rem - 1px)", "bottom": "calc(0.95rem - 1px)", "left": "calc(1.5rem - 1px)", "right": "calc(1.5rem - 1px)"}}}}},
                "core/navigation": {"typography": {"fontSize": "0.95rem"}},
            },
        },
        "templateParts": [{"name": "header", "title": "Header", "area": "header"}, {"name": "footer", "title": "Footer and booking call", "area": "footer"}],
        "customTemplates": [],
    }


STYLE_HEAD = f"""/*
Theme Name: Swing Shift Web
Theme URI: https://github.com/CyberJean98/swingshiftweb
Author: Jean Berrios-Marquez
Author URI: https://swingshiftweb.com/
Description: Block theme for Swing Shift Web, a web design studio in Worcester, Massachusetts. Coded from scratch: After hours palette (midnight, sleeve, verdigris, brass), Instrument Serif and Schibsted Grotesk, self-hosted. Built from the Swing Shift Web design system and brand book.
Requires at least: 6.6
Tested up to: 6.8
Requires PHP: 7.4
Version: {VERSION}
License: GNU General Public License v2 or later
License URI: http://www.gnu.org/licenses/gpl-2.0.html
Text Domain: swingshift
Tags: block-theme, full-site-editing, one-column, custom-colors, editor-style, block-patterns, accessibility-ready
*/

"""

FUNCTIONS = r"""<?php
/**
 * Swing Shift Web theme setup.
 *
 * @package Swing Shift Web
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function swingshift_assets() {
	$version = wp_get_theme()->get( 'Version' );
	wp_enqueue_style( 'swingshift-style', get_stylesheet_uri(), array(), $version );
	wp_enqueue_script( 'swingshift-script', get_theme_file_uri( 'assets/js/swingshift.js' ), array(), $version, array( 'in_footer' => true, 'strategy' => 'defer' ) );
}
add_action( 'wp_enqueue_scripts', 'swingshift_assets' );

function swingshift_setup() {
	add_editor_style( 'style.css' );
	remove_theme_support( 'core-block-patterns' );
}
add_action( 'after_setup_theme', 'swingshift_setup' );

function swingshift_pattern_categories() {
	register_block_pattern_category( 'swingshift', array( 'label' => __( 'Swing Shift Web', 'swingshift' ) ) );
}
add_action( 'init', 'swingshift_pattern_categories' );

/* No requests to outside servers for visitors: drop the emoji script, which can load images from s.w.org. */
function swingshift_no_emoji() {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'admin_print_scripts', 'print_emoji_detection_script' );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'admin_print_styles', 'print_emoji_styles' );
	add_filter( 'emoji_svg_url', '__return_false' );
}
add_action( 'init', 'swingshift_no_emoji' );

/* Brand icons until a Site Icon is set in Settings. */
function swingshift_icons() {
	if ( has_site_icon() ) {
		return;
	}
	printf( '<link rel="icon" href="%s" type="image/svg+xml">' . "\n", esc_url( get_theme_file_uri( 'assets/brand/favicon.svg' ) ) );
	printf( '<link rel="icon" href="%s" sizes="32x32">' . "\n", esc_url( get_theme_file_uri( 'assets/brand/favicon-32.png' ) ) );
	printf( '<link rel="apple-touch-icon" href="%s">' . "\n", esc_url( get_theme_file_uri( 'assets/brand/apple-touch-icon.png' ) ) );
}
add_action( 'wp_head', 'swingshift_icons' );

function swingshift_theme_color() {
	echo '<meta name="theme-color" content="#1b2333">' . "\n";
}
add_action( 'wp_head', 'swingshift_theme_color' );

/* Preload the two fonts the first screen uses. */
function swingshift_preload_fonts() {
	foreach ( array( 'instrument-serif-400.woff2', 'schibsted-grotesk-variable.woff2' ) as $font ) {
		printf( '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n", esc_url( get_theme_file_uri( 'assets/fonts/' . $font ) ) );
	}
}
add_action( 'wp_head', 'swingshift_preload_fonts', 1 );

/* One studio, no blog: author pages (and their feeds) would only reveal login names. Send them home. */
function swingshift_no_author_pages() {
	if ( is_author() ) {
		wp_safe_redirect( home_url( '/' ), 301 );
		exit;
	}
}
add_action( 'template_redirect', 'swingshift_no_author_pages' );
"""

JS = r"""/* Swing Shift Web: the one moving statement. Each word turns from half ink to ink as the statement
   crosses the screen; reduced motion or no script shows it in full ink. Screen readers get the plain text. */
(function () {
  var el = document.querySelector('.ssw-statement');
  if (!el || !('IntersectionObserver' in window)) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var text = el.textContent.replace(/\s+/g, ' ').trim();
  var strong = el.querySelector('strong');
  var strongText = strong ? strong.textContent.trim() : '';
  var sr = document.createElement('span');
  sr.className = 'screen-reader-text';
  sr.textContent = text;
  var vis = document.createElement('span');
  vis.setAttribute('aria-hidden', 'true');
  var before = strongText ? text.slice(0, text.indexOf(strongText)) : text;
  var after = strongText ? text.slice(text.indexOf(strongText) + strongText.length) : '';
  function add(str, isStrong) {
    str.split(/(\s+)/).forEach(function (w) {
      if (!w) return;
      if (/^\s+$/.test(w)) { vis.appendChild(document.createTextNode(w)); return; }
      var s = document.createElement('span');
      s.className = 'ssw-w' + (isStrong ? ' ssw-w--strong' : '');
      s.textContent = w;
      vis.appendChild(s);
    });
  }
  add(before, false); if (strongText) add(strongText, true); add(after, false);
  el.textContent = '';
  el.appendChild(sr); el.appendChild(vis);
  el.classList.add('is-split');
  var words = vis.querySelectorAll('.ssw-w');
  var ticking = false;
  function update() {
    ticking = false;
    var r = el.getBoundingClientRect(), vh = window.innerHeight;
    var start = vh * 0.85, end = vh * 0.45;
    var t = Math.min(1, Math.max(0, (start - r.top) / Math.max(1, (start - end) + r.height)));
    var k = Math.round(t * words.length);
    for (var i = 0; i < words.length; i++) words[i].classList.toggle('is-on', i < k);
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
})();
/* Underline the menu link of the section on screen as the page scrolls. */
(function () {
  if (!('IntersectionObserver' in window)) return;
  var links = Array.prototype.slice.call(document.querySelectorAll('.ssw-nav a[href*="#"]'));
  var byId = {};
  links.forEach(function (a) { var id = a.getAttribute('href').split('#')[1]; if (id && document.getElementById(id)) byId[id] = a; });
  var ids = Object.keys(byId);
  if (!ids.length) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var a = byId[e.target.id];
      if (e.isIntersecting) { links.forEach(function (l) { l.removeAttribute('aria-current'); }); a.setAttribute('aria-current', 'true'); }
      else if (a.getAttribute('aria-current') === 'true') a.removeAttribute('aria-current');
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  ids.forEach(function (id) { io.observe(document.getElementById(id)); });
})();
"""

CSS = r"""/* Most tokens live in theme.json (mirrored from design-system/tokens.css). This file holds the layout and
   components theme.json can't express. Prefix: ssw-. */

:root {
  --ssw-gutter: clamp(1.25rem, 0.6rem + 3vw, 3rem);
  --ssw-max: 76rem;
  --ssw-header: 72px;
  --ssw-section-pad: clamp(3rem, 2rem + 3vw, 4.5rem);
  --ssw-rule: rgb(27 35 51 / 0.16);
  --ssw-rule-strong: rgb(27 35 51 / 0.32);
  --ssw-rule-dark: rgb(239 238 233 / 0.18);
  --ssw-ease: cubic-bezier(0.16, 1, 0.3, 1);
  --ssw-admin: 0px;
}
body.admin-bar { --ssw-admin: 32px; }
@media (max-width: 782px) { body.admin-bar { --ssw-admin: 46px; } }

body { -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility; }
::selection { background: var(--wp--preset--color--verdigris); color: var(--wp--preset--color--white); }
h1, h2, h3, h4 { text-wrap: balance; margin: 0; }
p { text-wrap: pretty; }
a { text-decoration-thickness: 1px; text-underline-offset: 0.22em; }
a:hover { text-decoration-thickness: 2px; }
:focus-visible { outline: 3px solid var(--wp--preset--color--midnight); outline-offset: 3px; border-radius: 2px; }
.ssw-closing :focus-visible, .ssw-header-bar :focus-visible, .ssw-about-mark :focus-visible { outline-color: var(--wp--preset--color--brass); }
.skip-link.screen-reader-text:focus { z-index: 100000; background: var(--wp--preset--color--midnight); color: var(--wp--preset--color--sleeve); }
html { scroll-padding-top: calc(var(--ssw-header) + var(--ssw-admin)); }
.wp-site-blocks > * + * { margin-block-start: 0; }
main.wp-block-group { margin-block-start: 0; }
main > .wp-block-group, .ssw-wrap > * { margin-block-start: 0; }

.ssw-wrap { width: min(100% - 2 * var(--ssw-gutter), var(--ssw-max)); margin-inline: auto; }
.ssw-lede { font-size: var(--wp--preset--font-size--lede); line-height: 1.5; color: var(--wp--preset--color--ink-2); max-width: 46ch; }
.ssw-note { font-size: var(--wp--preset--font-size--small); color: var(--wp--preset--color--ink-2); }
.ssw-split { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 24px; align-items: start; }
.ssw-split > :first-child { grid-column: 1 / span 6; }
.ssw-split > :last-child { grid-column: 7 / -1; }

/* Buttons step and press */
.wp-block-button__link { transition: background-color 140ms var(--ssw-ease), transform 140ms var(--ssw-ease), border-color 140ms; min-height: 48px; display: inline-flex; align-items: center; }
.wp-block-button__link:hover { transform: translateY(-1px); }
.wp-block-button__link:active { transform: translateY(1px) scale(0.985); }
.wp-block-button.is-style-outline .wp-block-button__link:hover { background: var(--wp--preset--color--sleeve-2); color: var(--wp--preset--color--midnight); }
.wp-block-buttons { gap: 0.75rem; }

/* Header */
header.wp-block-template-part { position: sticky; top: var(--ssw-admin); z-index: 50; background: var(--wp--preset--color--midnight); color: var(--wp--preset--color--sleeve); }
.ssw-header-bar { display: flex; align-items: center; gap: 1.5rem; min-height: var(--ssw-header); }
.ssw-header-bar > * { margin: 0; }
.ssw-logo { margin: 0; }
.ssw-logo a { display: inline-flex; align-items: center; min-height: 44px; }
.ssw-logo img { height: 40px; width: auto; }
.ssw-nav { margin-left: auto; }
.ssw-nav .wp-block-navigation-item__content { color: var(--wp--preset--color--sleeve); text-decoration: none; display: inline-flex; align-items: center; min-height: 44px; }
.ssw-nav .wp-block-navigation-item__content:hover { color: var(--wp--preset--color--white); text-decoration: underline; text-decoration-color: var(--wp--preset--color--brass); }
.ssw-nav .wp-block-navigation__responsive-container-open, .ssw-nav .wp-block-navigation__responsive-container-close { color: var(--wp--preset--color--sleeve); min-width: 44px; min-height: 44px; justify-content: center; }
.ssw-nav .wp-block-navigation__responsive-container.is-menu-open { padding: 1.5rem var(--ssw-gutter); }
.ssw-nav .wp-block-navigation__responsive-container.is-menu-open .wp-block-navigation-item__content { font-size: 1.5rem; font-family: var(--wp--preset--font-family--serif); }
.ssw-header-cta .wp-block-button__link { min-height: 44px; padding: 0.7rem 1rem; font-size: 0.95rem; white-space: nowrap; }
.ssw-nav .wp-block-navigation__container { flex-wrap: nowrap; gap: 1.5rem; }
.ssw-nav .wp-block-navigation-item__content { white-space: nowrap; }
/* Tablets: the menu folds into the overlay below 1024px, not only below 600px */
@media (max-width: 1023px) {
  .ssw-nav .wp-block-navigation__responsive-container-open:not(.always-shown) { display: flex; }
  .ssw-nav .wp-block-navigation__responsive-container:not(.hidden-by-default):not(.is-menu-open) { display: none; }
  .ssw-nav { margin-left: auto; }
}
@media (max-width: 599px) { .ssw-nav { order: 3; margin-left: 0.25rem; } .ssw-header-cta { margin-left: auto; } .ssw-logo img { height: 30px; } .ssw-header-bar { gap: 0.5rem; } }

/* Hero */
.ssw-hero { padding-block: 3rem; min-height: calc(100svh - var(--ssw-header) - var(--ssw-admin)); display: grid; align-content: start; }
.ssw-hero-text { display: grid; gap: 1.5rem; padding-right: 2rem; }
.ssw-hero-text h1 { max-width: 12ch; }
.ssw-hero-text .wp-block-buttons { margin-top: 0.75rem; }
.ssw-hero-visual { position: relative; isolation: isolate; height: calc(100svh - var(--ssw-header) - var(--ssw-admin) - 6rem); min-height: 460px; max-height: 50rem; }
.ssw-disc { position: absolute; z-index: 0; left: 0; top: 50%; width: 52%; margin: 0 !important; transform: translateY(-50%);
  animation: ssw-disc-out 1400ms var(--ssw-ease) 350ms both; transition: transform 900ms var(--ssw-ease); }
.ssw-disc img { width: 100%; height: auto; display: block; }
.ssw-hero-visual:hover .ssw-disc { transform: translate(-3%, -50%) rotate(18deg); }
@keyframes ssw-disc-out { from { transform: translate(28%, -50%) rotate(-140deg); } to { transform: translate(0, -50%) rotate(0deg); } }
.ssw-sleeve { position: absolute; z-index: 1; top: 0; right: 0; bottom: 0; width: 76%; margin: 0 !important; border-radius: 12px;
  background: var(--wp--preset--color--midnight); color: var(--wp--preset--color--sleeve); padding: clamp(1.25rem, 0.6rem + 2vw, 2.25rem);
  display: grid; grid-template-rows: auto 1fr auto; gap: 1.25rem; box-shadow: -22px 0 40px -26px rgb(27 35 51 / 0.6); }
.ssw-sleeve > *, .ssw-sleeve-top > *, .ssw-sleeve-title > *, .ssw-sleeve-sides > *, .ssw-sleeve-sides > * > * { margin: 0; }
.ssw-sleeve-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; }
.ssw-sleeve-name { font-family: var(--wp--preset--font-family--serif); font-size: clamp(2rem, 1rem + 2.6vw, 3.25rem); line-height: 1; letter-spacing: -0.02em; }
.ssw-sleeve-name em { color: var(--wp--preset--color--brass); }
.ssw-sleeve-tag { font-family: var(--wp--preset--font-family--serif); font-style: italic; font-size: clamp(1.0625rem, 0.9rem + 0.5vw, 1.375rem); color: var(--wp--preset--color--on-midnight-2); margin-top: 0.35rem !important; }
.ssw-sleeve-no, .ssw-sleeve-side { font-size: 0.8125rem; color: var(--wp--preset--color--on-midnight-2); white-space: nowrap; }
.ssw-sleeve-side { color: var(--wp--preset--color--brass); margin-bottom: 0.5rem !important; }
.ssw-sleeve-art { display: grid; place-items: center; min-height: 0; }
.ssw-sleeve-mark { margin: 0; width: min(78%, 22rem); }
.ssw-sleeve-mark img { width: 100%; height: auto; }
.ssw-sleeve-sides { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; border-top: 1px solid var(--ssw-rule-dark); padding-top: 1rem; }
.ssw-sleeve-sides ul { list-style: none; padding: 0; display: grid; gap: 0.35rem; font-size: 0.9375rem; line-height: 1.35; }
.ssw-sleeve-sides span { display: inline-block; width: 2em; color: var(--wp--preset--color--on-midnight-2); }
.ssw-dark { background: var(--wp--preset--color--midnight); color: var(--wp--preset--color--sleeve); }
.ssw-dark .ssw-statement { color: var(--wp--preset--color--sleeve); }
.ssw-dark .ssw-statement strong { color: var(--wp--preset--color--brass); }
.ssw-dark .ssw-statement.is-split .ssw-w { color: color-mix(in oklab, var(--wp--preset--color--sleeve) 45%, var(--wp--preset--color--midnight)); }
.ssw-dark .ssw-statement.is-split .ssw-w.is-on { color: var(--wp--preset--color--sleeve); }
.ssw-dark .ssw-statement.is-split .ssw-w--strong.is-on { color: var(--wp--preset--color--brass); }
@keyframes ssw-breathe { 50% { opacity: 0.35; } }
@keyframes ssw-rise { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@keyframes ssw-settle { from { opacity: 0; transform: scale(1.02); } to { opacity: 1; transform: none; } }
.ssw-hero-text > * { animation: ssw-rise 700ms var(--ssw-ease) both; }
.ssw-hero-text > :nth-child(2) { animation-delay: 120ms; }
.ssw-hero-text > :nth-child(3) { animation-delay: 220ms; }

/* Sections */
.ssw-section { padding-block: var(--ssw-section-pad); }
.ssw-section-head { display: grid; gap: 1rem; margin-bottom: 3rem; max-width: 46rem; }
.ssw-sides { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 24px; row-gap: 3rem; }
.ssw-side { border-top: 2px solid var(--wp--preset--color--midnight); padding-top: 1rem; }
.ssw-side > * { margin: 0; }
.ssw-side-label { font-size: var(--wp--preset--font-size--small); color: var(--wp--preset--color--ink-2); }
.ssw-side > h3 { margin-bottom: 0.75rem; }
.ssw-track { display: grid; grid-template-columns: 3.25rem minmax(0, 1fr) auto; gap: 0.5rem 1rem; align-items: baseline; padding-block: 1rem; border-bottom: 1px solid var(--ssw-rule); }
.ssw-track > * { margin: 0; }
.ssw-track-code { font-weight: 600; color: var(--wp--preset--color--ink-2); font-size: var(--wp--preset--font-size--small); font-variant-numeric: tabular-nums; }
.ssw-track-price { font-weight: 600; white-space: nowrap; text-align: right; }
.ssw-track-desc { grid-column: 2 / 3; color: var(--wp--preset--color--ink-2); max-width: 58ch; }
.ssw-services-cta { display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; margin-top: 3rem; }
.ssw-services-cta > * { margin: 0; }

.ssw-work { background: var(--wp--preset--color--sleeve-2); }
.ssw-work .ssw-lede, .ssw-work .ssw-note { color: var(--wp--preset--color--ink-2); }
.ssw-catalog { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; }
.ssw-record { position: relative; display: grid; gap: 0.6rem; align-content: start; transition: transform 260ms var(--ssw-ease); }
.ssw-record > * { margin: 0; }
.ssw-record:hover { transform: translateY(-2px); }
.ssw-record-art { aspect-ratio: 16 / 10; overflow: hidden; border-radius: 12px; border: 1px solid var(--ssw-rule); margin-bottom: 0.75rem !important; }
.ssw-record-art img { width: 100%; height: 100%; object-fit: cover; object-position: top; transition: transform 600ms var(--ssw-ease); }
.ssw-record:hover .ssw-record-art img { transform: scale(1.025); }
.ssw-record-no { font-size: var(--wp--preset--font-size--small); font-weight: 600; color: var(--wp--preset--color--ink-2); }
.ssw-record h3 a { color: var(--wp--preset--color--midnight); text-decoration: none; display: inline-flex; min-height: 44px; align-items: center; }
.ssw-record h3 a::after { content: ""; position: absolute; inset: 0; }
.ssw-record h3 a:hover { text-decoration: underline; text-decoration-color: var(--wp--preset--color--verdigris); }
.ssw-record-credit, .ssw-credit { font-size: var(--wp--preset--font-size--small); display: grid; grid-template-columns: 6rem minmax(0, 1fr); gap: 1rem; }
.ssw-record-credit span, .ssw-credit span { color: var(--wp--preset--color--ink-2); }

.ssw-statement-section { min-height: 80svh; display: grid; align-content: center; }
.ssw-statement { font-family: var(--wp--preset--font-family--serif); font-size: clamp(2.125rem, 1.2rem + 3.2vw, 3.75rem); line-height: 1.14; letter-spacing: -0.02em; max-width: 22ch; }
.ssw-statement strong { font-weight: 400; color: var(--wp--preset--color--verdigris); }
.ssw-statement.is-split .ssw-w { color: color-mix(in oklab, var(--wp--preset--color--midnight) 50%, var(--wp--preset--color--sleeve)); transition: color 160ms ease; }
.ssw-statement.is-split .ssw-w.is-on { color: var(--wp--preset--color--midnight); }
.ssw-statement.is-split .ssw-w--strong.is-on { color: var(--wp--preset--color--verdigris); }

.ssw-steps { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 2rem 24px; }
.ssw-step { border-top: 2px solid var(--wp--preset--color--midnight); padding-top: 1rem; display: grid; gap: 0.75rem; align-content: start; }
.ssw-step > * { margin: 0; }
.ssw-step-no { font-family: var(--wp--preset--font-family--serif); font-size: 2rem; line-height: 1; color: var(--wp--preset--color--verdigris); }
.ssw-step p:last-child { color: var(--wp--preset--color--ink-2); }
.ssw-steps-art { margin: 0; border-radius: 12px; overflow: hidden; border: 1px solid var(--ssw-rule); }
.ssw-steps-art img { width: 100%; display: block; }
.ssw-steps-cta { margin-top: var(--wp--preset--spacing--60, 3rem); }
.ssw-nav .wp-block-navigation-item__content[aria-current="true"] { color: var(--wp--preset--color--white); text-decoration: underline; text-decoration-color: var(--wp--preset--color--brass); text-decoration-thickness: 2px; text-underline-offset: 6px; }

.ssw-about { background: var(--wp--preset--color--sleeve-2); }
.ssw-about-text { display: grid; gap: 1.5rem; align-content: start; }
.ssw-about-text > * { margin: 0; }
.ssw-credits { display: grid; gap: 0.75rem; }
.ssw-credits > * { margin: 0; }
.ssw-credit { font-size: 1rem; grid-template-columns: 8rem minmax(0, 1fr); }
.ssw-about-mark { background: var(--wp--preset--color--midnight); border-radius: 12px; display: grid; place-items: center; aspect-ratio: 1; }
.ssw-about-mark figure { margin: 0; width: 78%; }
.ssw-about-mark img { width: 100%; height: auto; }

/* Closing call and footer */
.ssw-closing { background: var(--wp--preset--color--midnight); color: var(--wp--preset--color--sleeve); padding-block: 4.5rem 2rem; }
.ssw-closing a { color: var(--wp--preset--color--sleeve); text-decoration-color: var(--wp--preset--color--brass); }
.ssw-closing a:hover { color: var(--wp--preset--color--white); }
.ssw-closing .ssw-lede, .ssw-footer-note { color: var(--wp--preset--color--on-midnight-2); }
.ssw-closing-cta { display: grid; gap: 1.5rem; align-content: start; }
.ssw-closing-cta > * { margin: 0; }
.ssw-closing-cta h2 { max-width: 16ch; }
.ssw-closing-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; }
.ssw-closing-actions > * { margin: 0; }
.ssw-mail a { display: inline-flex; align-items: center; min-height: 48px; }
.ssw-ready { border: 1px solid var(--ssw-rule-dark); border-radius: 12px; padding: 2rem; display: grid; gap: 1rem; }
.ssw-ready > * { margin: 0; }
.ssw-ready ul { padding-left: 1.1rem; display: grid; gap: 0.75rem; margin: 0; }
.ssw-ready li::marker { color: var(--wp--preset--color--brass); }
.ssw-legal { margin-top: 4.5rem; padding-top: 1.5rem; border-top: 1px solid var(--ssw-rule-dark); display: grid; gap: 0.75rem; font-size: var(--wp--preset--font-size--small); }
.ssw-legal > * { margin: 0; }
.ssw-footer-logo img { height: 64px; width: auto; }
.ssw-footer-links { display: flex; flex-wrap: wrap; gap: 0 1.5rem; }
.ssw-footer-links a { display: inline-flex; align-items: center; min-height: 44px; }

/* Pages: legal, posts, 404 */
.ssw-page-head { padding-block: 4.5rem 3rem; border-bottom: 1px solid var(--ssw-rule); }
.ssw-page-head .ssw-wrap { display: grid; gap: 1rem; }
.ssw-404 { min-height: 60svh; }
.ssw-prose { width: min(100% - 2 * var(--ssw-gutter), 46rem); margin-inline: auto; }
/* JAT Calendar Sync booking widget: its default secondary text is 62% ink, under 4.5:1 on sleeve. */
.jatcs { --jatcs-muted: var(--wp--preset--color--ink-2, #3f4757); }
.ssw-prose > * + * { margin-block-start: 1rem; }
.ssw-prose h2 { font-size: var(--wp--preset--font-size--heading-3); margin-block-start: 3rem; }
.ssw-prose h2:first-child { margin-block-start: 0; }
.ssw-prose ul { padding-left: 1.2rem; }

/* Tablets and phones */
@media (max-width: 899px) { .ssw-catalog { grid-template-columns: 1fr; } .ssw-catalog .ssw-record { max-width: 36rem; } }
@media (max-width: 860px) {
  .ssw-split > :first-child, .ssw-split > :last-child { grid-column: 1 / -1; }
  .ssw-split > :last-child { margin-top: 3rem; }
  .ssw-hero { min-height: 0; padding-block: 2rem 1.5rem; }
  .ssw-hero-text { padding-right: 0; }
  .ssw-hero-visual { height: auto; min-height: 0; max-height: none; margin-top: 2rem !important; }
  .ssw-sleeve { position: relative; top: auto; bottom: auto; width: 70%; margin-left: auto !important; aspect-ratio: 1; }
  .ssw-disc { width: 58%; }
  .ssw-hero-text .wp-block-button, .ssw-hero-text .wp-block-button__link { width: 100%; justify-content: center; }
  .ssw-hero-text .wp-block-buttons { flex-direction: column; align-items: stretch; }
  .ssw-sides { grid-template-columns: 1fr; }
}
@media (max-width: 480px) { .ssw-sleeve-art, .ssw-sleeve-tag, .ssw-sleeve-sides > :last-child { display: none; } .ssw-sleeve-sides { grid-template-columns: 1fr; } .ssw-sleeve-name { font-size: 1.875rem; } }
@media (max-width: 560px) {
  .ssw-steps { grid-template-columns: 1fr; }
  .ssw-track { grid-template-columns: 2.5rem minmax(0, 1fr); }
  .ssw-track-price { grid-column: 2; text-align: left; }
  .ssw-closing-actions .wp-block-buttons, .ssw-closing-actions .wp-block-button, .ssw-closing-actions .wp-block-button__link,
  .ssw-services-cta .wp-block-buttons, .ssw-services-cta .wp-block-button, .ssw-services-cta .wp-block-button__link { width: 100%; justify-content: center; }
  .ssw-credit { grid-template-columns: 1fr; gap: 0.1rem; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
  .ssw-hero-visual:hover .ssw-disc { transform: translateY(-50%); }
}
"""

README = f"""=== Swing Shift Web ===
Contributors: Jean Berrios-Marquez
Requires at least: 6.6
Tested up to: 6.8
Requires PHP: 7.4
Stable tag: {VERSION}
License: GPLv2 or later

Block theme for swingshiftweb.com, coded from scratch from the Swing Shift Web design system and brand book.

== Setup ==

1. Upload swingshift.zip in Appearance > Themes > Add New > Upload Theme, then activate it.
2. Settings > Reading: the homepage uses the front-page template automatically.
3. Settings > Permalinks: Post name.
4. Create three empty pages with the slugs privacy, terms and accessibility. Their templates (page-privacy, page-terms,
   page-accessibility) hold the text, editable in Appearance > Editor > Templates.

== Privacy ==

No Google Fonts, cookies for visitors, outside analytics or third-party embeds. Fonts are in assets/fonts. The emoji script is
removed so pages make no requests to outside servers.

== Copyright ==

Instrument Serif and Schibsted Grotesk: SIL Open Font License 1.1 (assets/fonts/LICENSE-*.txt).
Theme code: GPLv2 or later.
"""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    for d in ["templates", "parts", "patterns", "assets/fonts", "assets/brand", "assets/work", "assets/js"]:
        (OUT / d).mkdir(parents=True, exist_ok=True)

    for f in (ROOT / "assets/fonts").iterdir():
        shutil.copy(f, OUT / "assets/fonts" / f.name)
    for f in ["logo-dark-compact.svg", "logo-dark.svg", "mark-dark-bare.svg", "disc.svg", "favicon.svg", "favicon-32.png", "apple-touch-icon.png"]:
        shutil.copy(ROOT / "assets/brand" / f, OUT / "assets/brand" / f)
    for f in ["northbound.webp", "brasa.webp", "lockline.webp", "design-system-colors.webp"]:
        shutil.copy(ROOT / "assets/work" / f, OUT / "assets/work" / f)

    pats = {
        "header": ("Header", "Logo, menu and the book-a-call button on midnight.", header(), False),
        "hero": ("Hero", "Headline, starting price, two buttons and the record sliding out of its sleeve.", hero(), True),
        "services": ("Services and starting prices", "Side A and Side B track list with prices.", services(), True),
        "work": ("Sample sites", "Three sample sites credited like records.", work(), True),
        "statement": ("Statement", "One large sentence that turns to ink as it scrolls.", statement(), True),
        "steps": ("How it works", "Four steps beside a picture of the design system.", steps(), True),
        "about": ("About Jean", "Credits list beside the brand mark.", about(), True),
        "footer": ("Footer and booking call", "Closing call to book, what to have ready, logo and legal links.", footer(), False),
        "legal-privacy": ("Privacy policy", "Privacy policy text.", legal_body(*PRIVACY, updated="December 5, 2026"), False),
        "legal-terms": ("Terms of service", "Terms of service text.", legal_body(*TERMS), False),
        "legal-accessibility": ("Accessibility statement", "Accessibility statement text.", legal_body(*A11Y), False),
    }
    for slug, (title, desc, body, ins) in pats.items():
        (OUT / "patterns" / f"{slug}.php").write_text(php_pattern(title, slug, desc, body, ins))

    (OUT / "parts/header.html").write_text(pattern("header") + "\n")
    (OUT / "parts/footer.html").write_text(pattern("footer") + "\n")

    front = "".join(pattern(s) for s in ["hero", "services", "work", "statement", "steps", "about"])
    templates = {
        "front-page.html": template(front),
        "index.html": template(index_main()),
        "page.html": template(page_main()),
        "single.html": template(single_main()),
        "404.html": template(notfound_main()),
        "page-privacy.html": template(pattern("legal-privacy")),
        "page-terms.html": template(pattern("legal-terms")),
        "page-accessibility.html": template(pattern("legal-accessibility")),
    }
    for name, body in templates.items():
        (OUT / "templates" / name).write_text(body)

    (OUT / "theme.json").write_text(json.dumps(theme_json(), indent="\t", ensure_ascii=False) + "\n")
    (OUT / "style.css").write_text(STYLE_HEAD + CSS)
    (OUT / "functions.php").write_text(FUNCTIONS)
    (OUT / "assets/js/swingshift.js").write_text(JS)
    (OUT / "readme.txt").write_text(README)
    shot = ROOT / "design" / "theme-screenshot.png"
    if shot.exists():
        shutil.copy(shot, OUT / "screenshot.png")

    zpath = OUT.parent / "swingshift.zip"
    if zpath.exists():
        zpath.unlink()
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob("*")):
            if f.is_file():
                z.write(f, Path("swingshift") / f.relative_to(OUT))
    print("built", OUT, "and", zpath, f"({zpath.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    build()
