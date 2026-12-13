#!/usr/bin/env python3
"""Builds the Nybblex site with clean URLs (/services/ etc). Run: python3 _build/build.py"""
import os, json, time
V = str(int(time.time()))
PREFIX = os.environ.get("NYBBLEX_PREFIX","").rstrip("/")   # e.g. /nybblex-website for the GitHub Pages preview
PREVIEW = os.environ.get("NYBBLEX_PREVIEW","") == "1"       # preview builds are hidden from Google
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nybblex.com"
FB = "https://www.facebook.com/nybblex/"
NAV = [("/services/","Services"),("/work/","Work"),("/about/","About"),("/contact/","Contact")]
ARR = '<svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M1 13L13 1M13 1H4M13 1v9" stroke="currentColor" stroke-width="1.6"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4.3-.4.7-1.4a.5.5 0 000-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.7 11.8 11.8 0 004.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 001.8-1.2 2.2 2.2 0 00.1-1.2c0-.1-.2-.2-.5-.3z"/></svg>'
MARK = '<svg viewBox="0 0 44 44" aria-hidden="true"><rect class="bit" x="0" y="0" width="20" height="20" rx="4.5"/><rect class="bit" x="24" y="0" width="20" height="20" rx="4.5"/><rect class="bit" x="0" y="24" width="20" height="20" rx="4.5"/><rect class="lit" x="24" y="24" width="20" height="20" rx="10"/></svg>'
LOGO = MARK + 'Nybblex'
def btn(href, text, cls="", extra=""): return f'<a class="btn {cls}" href="{href}"{extra}>{text}<span class="arr">{ARR}</span></a>'

ROBOTS = '<meta name="robots" content="noindex,nofollow">' if PREVIEW else '<meta name="robots" content="index,follow">'
def fix(html):
    if not PREFIX: return html
    return html.replace('href="/','href="'+PREFIX+'/').replace('src="/','src="'+PREFIX+'/').replace('href="'+PREFIX+'//','href="//')
def page(path, title, desc, body, cur=None, ld=None):
    AC = ' aria-current="page"'
    nav = "".join(f'<li><a href="{h}"{AC if h==cur else ""}>{t}</a></li>' for h,t in NAV)
    canon = BASE + path
    ldj = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n' if ld else ""
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{ROBOTS}
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; form-action 'self' mailto:; base-uri 'self'; object-src 'none'; upgrade-insecure-requests">
<meta name="nyb-prefix" content="{PREFIX}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#f3f0ea">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nybblex">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<!-- PLACEHOLDER: Google Search Console verification meta tag goes here. -->
<!-- PLACEHOLDER: Google Analytics 4 (gtag.js) snippet goes here. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={V}">
{ldj}</head>
<body>
<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="Nybblex home">{LOGO}</a>
<nav aria-label="Main"><ul>{nav}<li>{btn("/contact/","Start a project")}</li></ul></nav>
<button class="menu" aria-expanded="false">Menu</button>
</div></header>
<main>
{body}
</main>
<a class="wa" data-wa href="/contact/" rel="noopener" aria-label="Chat on WhatsApp">{WA}<span>WhatsApp</span></a>
<footer><div class="wrap">
<div class="ftop">
<div><a class="logo" href="/" style="color:var(--paper)">{LOGO}</a><p style="margin-top:18px;max-width:34ch">Web design and development studio, registered in the United States. Serving clients in the US and UK.</p></div>
<div><h4>Studio</h4><ul><li><a href="/services/">Services</a></li><li><a href="/work/">Work</a></li><li><a href="/about/">About</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="mailto:info@nybblex.com">info@nybblex.com</a></li><li><a data-wa href="/contact/">WhatsApp</a></li><li>Invoices via PayPal or Wise</li></ul></div>
<div><h4>Follow</h4><ul><li><a href="{FB}" rel="noopener" target="_blank">Facebook</a></li><!-- PLACEHOLDER: Instagram, YouTube --></ul></div>
</div>
<p class="wordmark" aria-hidden="true">Nybblex</p>
<div class="fbot"><span>&copy; 2026 Nybblex. All rights reserved.</span><span>nybblex.com</span></div>
</div></footer>
<script src="/assets/site.js?v={V}"></script>
</body>
</html>'''

# projects: key, name, url, host, description, tags, featured
P = [
 ("oxford-axe","Oxford Axe Throwing","https://oxfordaxethrowing.com/","oxfordaxethrowing.com","Booking platform with real-time reservations, digital waivers, member pricing and Square payments. Supported for five years.",["WordPress","WooCommerce Bookings","Square"],1),
 ("guildhawk","Guildhawk","https://www.guildhawk.com/","guildhawk.com","Moved from another CMS to WordPress, with a refreshed design.",["Migration","WordPress"],1),
 ("nobody-told-me","Nobody Told Me","https://nobodytoldme.com/","nobodytoldme.com","Content site with a LearnDash course platform, Shopify sales and Zapier and Mailchimp automation.",["WordPress","LearnDash","Automation"],1),
 ("vintage-dreams","Vintage Dreams","https://www.vintagedreams.co.uk/","vintagedreams.co.uk","Wedding car hire website, designed and built from scratch.",["Design","WordPress"],0),
 ("akkordia","Akkordia","https://akkordia.ai/","akkordia.ai","Product website designed with Claude and published by Nybblex.",["AI-assisted design"],0),
 ("total-ff","Total Foundations & Frames","https://totalff.co.uk/","totalff.co.uk","Construction company website, designed and built from scratch.",["Design","WordPress"],0),
 ("rosemont","Rosemont Residences","https://rosemontresidences.com/","rosemontresidences.com","Residential website with property listings and enquiry forms, delivered on a tight timeline.",["WordPress","Divi"],0),
]
PK = {p[0]:p for p in P}
def frame(p, light=False):
    k,n,u,host = p[0],p[1],p[2],p[3]
    has = os.path.exists(os.path.join(ROOT,"assets","work",k+".jpg"))
    inner = f'<img src="/assets/work/{k}.jpg?v={V}" alt="{n} website" loading="lazy" width="1200" height="750">' if has else f'<div class="ph">{n}</div>'
    return f'<div class="frame{" light-frame" if light else ""}"><div class="bar"><i></i><i></i><i></i><span>{host or n.lower().replace(" ","")}</span></div>{inner}</div>'
GO = '<span class="go">'+ARR+'</span>'
def case(p, cls="", light=False):
    k,n,u,host,d,tags,_ = p
    tg = "".join(f"<span>{t}</span>" for t in tags)
    body = f'{frame(p,light)}<div class="meta"><div><h3>{n}</h3><p>{d}</p><div class="tags">{tg}</div></div>{GO if u else ""}</div>'
    return f'<a class="case {cls}" href="{u}" target="_blank" rel="noopener">{body}</a>' if u else f'<div class="case {cls}">{body}</div>'

def logo_card(p):
    k,n,u,host,d,tags,_ = p
    tg = "".join(f"<span>{t}</span>" for t in tags)
    return f'<a class="lcard" href="{u}" target="_blank" rel="noopener"><div class="lg"><img src="/assets/logos/{k}.png?v={V}" alt="{n} logo" loading="lazy"></div><div class="lm"><h3>{n}</h3><p>{d}</p><div class="tags">{tg}</div></div><span class="go">{ARR}</span></a>'
def cta(title='Let&rsquo;s build something <em>worth</em> clicking.'):
    return f'''<section class="dark big-cta"><div class="wrap">
<span class="label">Start a project</span>
<h2 style="margin-top:26px">{title}</h2>
<div class="row"><p>Tell us what you need. You get a written scope and a fixed price before any work begins.</p><div style="display:flex;gap:14px;flex-wrap:wrap">{btn("/contact/","Get a quote")}<a class="btn line" data-wa href="/contact/">WhatsApp us</a></div></div>
</div></section>'''

# ---------------- HOME
def mlogo(p): return f'<span><img{" class=inv" if p[0]=="nobody-told-me" else ""} src="/assets/logos/{p[0]}.png?v={V}" alt="{p[1]}" height="44" loading="lazy"></span>'
marq = "".join(mlogo(p) for p in P*2)
home = f'''
<section class="hero"><div class="wrap">
<span class="label rise">Web design &amp; development studio</span>
<h1 class="rise d1" style="margin-top:28px">Websites that work<br>as hard <em>as you do.</em></h1>
<div class="sub rise d2"><p>Nybblex designs and builds custom WordPress websites and fully managed Launchpad sites for small businesses and growing companies across the United States and United Kingdom.</p>
<div class="cta">{btn("/contact/","Start a project")}<a class="btn line" href="/work/">View our work</a></div></div>
<div class="show rise d3">{frame(P[0],True)}{frame(PK["vintage-dreams"],True)}</div>
</div>
<div class="wrap"><div class="facts">
<div><b>2013</b><span>Building websites since</span></div>
<div><b>5 yrs</b><span>Longest client partnership</span></div>
<div><b>US &amp; UK</b><span>Where our clients are</span></div>
<div><b>$99/mo</b><span>Managed websites from</span></div>
</div></div>
</section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="label">Services</span><h2 style="margin-top:22px">Four services. <em>One studio.</em></h2></div><p>Start with a website, extend it with custom features, and keep it healthy with ongoing care.</p></div>
<div class="bento">
<a class="bc dark b1" href="/services/#ai"><span class="chip">Managed website</span><h3>Launchpad</h3><p>A professional website we build, host and manage for one monthly fee. Live in days.</p><div class="bp">$99<small>/ month</small></div><span class="go">{ARR}</span></a>
<a class="bc b2" href="/services/#wordpress"><span class="chip">WordPress build</span><h3>Custom WordPress websites</h3><p>Designed in Elementor, built on your hosting and handed over. You own everything.</p>
<ul class="rows"><li><span>Starter</span><span>Up to 5 pages</span><b>$1,000</b></li><li><span>Business</span><span>Up to 10 pages</span><b>$1,800</b></li><li><span>E-commerce</span><span>WooCommerce store</span><b>$3,000+</b></li></ul><span class="go">{ARR}</span></a>
<a class="bc b3" href="/services/#custom"><span class="chip">Custom development</span><h3>Built around your workflow</h3><p>Custom themes, ACF, API integrations and plugins.</p><div class="mini"><span>Custom themes</span><span>ACF</span><span>APIs</span><span>Plugins</span></div><div class="bp sm">Quoted<small>after scoping</small></div><span class="go">{ARR}</span></a>
<a class="bc b4" href="/services/#care"><span class="chip">Care &amp; maintenance</span><h3>Keep it fast and safe</h3><p>Updates, backups and monitoring each month, plus hourly support.</p><div class="bp sm">$49<small>/ month</small></div><span class="go">{ARR}</span></a>
</div>
<p style="margin-top:26px"><a href="/services/" class="ulink">Compare all packages &rarr;</a></p>
</div></section>

<section class="dark sec"><div class="wrap">
<div class="sec-head"><div><span class="label">Selected work</span><h2 style="margin-top:22px">Real sites. <em>Real clients.</em></h2></div><p>Booking platforms, course businesses, migrations and brand sites, live and in use today.</p></div>
<div class="work-grid">{case(P[0],"wide")}{case(P[1])}{case(P[2],"offset")}</div>
<div style="margin-top:80px;text-align:center">{btn("/work/","See all projects","light")}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="label">Process</span><h2 style="margin-top:22px">Clear from <em>day one.</em></h2></div><p>You always know what is being built, what it costs and when it will be ready.</p></div>
<div class="steps">
<div><span class="n">01</span><h3>Understand</h3><p>A short call about your business, your customers and what the site must do.</p></div>
<div><span class="n">02</span><h3>Plan</h3><p>A written scope, timeline and fixed price, before any work begins.</p></div>
<div><span class="n">03</span><h3>Build</h3><p>Design and development with set review rounds, so you approve every step.</p></div>
<div><span class="n">04</span><h3>Launch</h3><p>We go live, test on every device and stay on for support after launch.</p></div>
</div>
</div></section>

<section class="trust"><div class="wrap"><span class="label">Trusted by</span></div><div class="marq" aria-label="Clients"><div class="track">{marq}</div></div></section>
{cta()}
'''
ld_home = {"@context":"https://schema.org","@type":"ProfessionalService","name":"Nybblex","url":BASE+"/","logo":BASE+"/assets/apple-touch-icon.png","image":BASE+"/assets/og-image.png","email":"info@nybblex.com","description":"WordPress design and development and managed websites for small businesses and growing companies.","areaServed":[{"@type":"Country","name":"United States"},{"@type":"Country","name":"United Kingdom"}],"sameAs":[FB],"priceRange":"$99/month - $3,000+","makesOffer":[{"@type":"Offer","name":"Launchpad managed website","price":"99","priceCurrency":"USD","description":"Monthly subscription"},{"@type":"Offer","name":"WordPress Website Starter","price":"1000","priceCurrency":"USD"},{"@type":"Offer","name":"WordPress Website Business","price":"1800","priceCurrency":"USD"}]}

# ---------------- SERVICES
faq = [
 ("What is included in Launchpad?","Up to 5 sections or pages, a contact form, a WhatsApp button, a Google Map, mobile-friendly design, hosting, domain connection and security updates. Two rounds of changes are included before launch. Later changes are billed at the hourly support rate. Delivery is about 2 to 3 business days after we receive your content."),
 ("How does the Launchpad subscription work?","Launchpad is $99 per month, billed monthly in advance. There is no contract and no yearly renewal. To cancel, give us one month of notice. After the notice period the site goes offline, and your content stays available for export for 30 days."),
 ("Who owns the website?","Launchpad: you own your content and domain, and we host the site while your subscription is active. You can request an export of your content at any time. WordPress site: you own the site, and we hand everything over at the end of the project."),
 ("What if I need more pages or changes?","Extra pages and changes beyond the included rounds are quoted before we start. A booking add-on is also available."),
 ("What is your refund policy?","If you cancel before work starts, we refund your payment in full. Once work has started or the site is live, payments are not refundable."),
 ("How do I pay?","By invoice, through PayPal or Wise. WordPress projects are 50 percent to start and 50 percent before handover. Launchpad is billed monthly, with the first month paid before the site goes live."),
 ("Why is custom development priced after a call?","Custom themes, integrations and plugins vary too much to price without a scope. After a scoping call we send a written scope and one fixed quote for you to approve."),
 ("Can I cancel a care plan?","Yes. Care plans are billed monthly and can be cancelled with 30 days notice. Hourly support is billed for the hours used, and we estimate the hours before we start."),
 ("Launchpad or WordPress: which should I choose?","Choose Launchpad if you want a professional site for a low monthly fee that we host and manage. Choose WordPress if you want a custom site on your own hosting that you can manage and grow, including bookings and online stores."),
]
REC = '<span class="tag">Recommended</span>'
def tier(name, amt, sub, desc, rows, rec=False, cta_text="Get a quote"):
    li = "".join(f"<li><span>{a}</span><span>{b}</span></li>" for a,b in rows)
    return f'<div class="tier{" rec" if rec else ""}">{REC if rec else ""}<h3>{name}</h3><div class="amt">{amt}<small> {sub}</small></div><p class="desc">{desc}</p><ul>{li}</ul>{btn("/contact/",cta_text)}</div>'
services = f'''
<section class="page-hero"><div class="wrap">
<span class="label">Services &amp; pricing</span>
<h1 style="margin-top:28px">Clear packages. <em>Honest pricing.</em></h1>
<p>All prices are in US dollars. Packages have fixed prices. Custom work is quoted after scoping. Either way, you approve a written scope before we begin.</p>
</div></section>

<section class="dark" id="ai" style="padding:110px 0 130px"><div class="wrap">
<div class="ai">
<div><span class="label">01 &middot; Launchpad</span><div class="price">$99<small> / month</small></div><p style="font-size:18px;max-width:42ch;color:var(--c-soft)">For small businesses that need a professional website without managing it. We build it, host it and keep it running.</p><div style="margin-top:34px">{btn("/contact/","Get started")}</div></div>
<ul><li>Up to 5 sections or pages</li><li>Contact form, WhatsApp button and Google Map</li><li>Mobile-friendly design</li><li>Hosting, domain connection and security updates</li><li>2 rounds of changes before launch</li><li>Ready in about 2 to 3 business days</li></ul>
</div>
<p class="mut" style="margin-top:20px;font-size:15px">Add-ons: booking, extra pages (quoted). Domain registration at cost.</p>
</div></section>

<section class="sec" id="wordpress"><div class="wrap">
<div class="sec-head"><div><span class="label">02 &middot; WordPress websites</span><h2 style="margin-top:22px">Built on your hosting. <em>Owned by you.</em></h2></div><p>Custom design in Elementor, handed over when it is done. Projects start at $1,000.</p></div>
<div class="tiers">
{tier("Starter","$1,000","one-time","A polished site from a premium template, adapted to your brand.",[("Pages","Up to 5"),("Design","Premium template"),("Includes","Forms, WhatsApp, basic SEO"),("Revisions","2 rounds"),("Support","14 days"),("Delivery","10 to 14 days")])}
{tier("Business","$1,800","one-time","Custom design with booking, blog and performance work built in.",[("Pages","Up to 10"),("Design","Custom, your brand"),("Includes","Booking, blog, speed, Analytics"),("Revisions","3 rounds"),("Support","30 days"),("Delivery","3 to 4 weeks")],True)}
{tier("Custom / E-commerce","$3,000+","quoted","Fully custom builds and WooCommerce stores, scoped after a call.",[("Pages","Scoped"),("Design","Fully custom"),("Includes","WooCommerce, payments, integrations"),("Revisions","Agreed in scope"),("Support","60 days"),("Delivery","4 to 8 weeks")])}
</div>
<div class="terms"><span>50% to start, 50% before handover</span><span>Extra scope quoted in writing</span><a href="#care" style="text-decoration:underline">Care plans from $49 / month</a></div>
</div></section>


<section class="dark sec" id="custom"><div class="wrap">
<div class="sec-head"><div><span class="label">03 &middot; Custom WordPress development</span><h2 style="margin-top:22px">Built around <em>your workflow.</em></h2></div><p>When a template or page builder is not enough. Custom themes, structured content and integrations with the tools your business already uses.</p></div>
<div class="caps">
<div><span class="n">a</span><h3>Custom theme development</h3><p>A theme built for your design and content, lean and fast, without page-builder bloat.</p></div>
<div><span class="n">b</span><h3>ACF content models</h3><p>Advanced Custom Fields and custom post types, so your team edits structured content safely.</p></div>
<div><span class="n">c</span><h3>API integrations</h3><p>Connect your site to CRMs, booking systems, payment gateways, email platforms and third-party APIs.</p></div>
<div><span class="n">d</span><h3>Custom plugins and features</h3><p>Functionality written for your business rules, from calculators to member areas.</p></div>
<div><span class="n">e</span><h3>WooCommerce extensions</h3><p>Custom checkout steps, product logic, subscriptions and integrations for your store.</p></div>
<div><span class="n">f</span><h3>Migrations and performance</h3><p>Move from another CMS to WordPress, and speed up slow sites.</p></div>
</div>
<div class="tbd">
<div><span class="label">Pricing</span><div class="tbd-p">To be discussed</div><p>Custom work is priced after we understand the scope. You get a written scope and a fixed quote before anything is built.</p></div>
<ol><li><b>Scoping call</b><span>We learn what the system must do.</span></li><li><b>Written scope</b><span>Features, timeline and responsibilities.</span></li><li><b>Fixed quote</b><span>One price, approved by you before work starts.</span></li></ol>
{btn("/contact/","Book a scoping call")}
</div>
</div></section>

<section class="sec" id="care"><div class="wrap">
<div class="sec-head"><div><span class="label">04 &middot; Care &amp; maintenance</span><h2 style="margin-top:22px">Keep your site <em>fast and safe.</em></h2></div><p>Monthly plans for updates, backups and monitoring. Hourly support on top for fixes and changes.</p></div>
<div class="tiers">
{tier("Essential","$49","per month","The basics every WordPress site needs.",[("Core, theme and plugin updates","Monthly"),("Backups","Weekly"),("Uptime monitoring","Included"),("Security scan","Monthly"),("Small edits","Not included"),("Report","Quarterly")],cta_text="Choose plan")}
{tier("Growth","$99","per month","For business sites that change often.",[("Core, theme and plugin updates","Weekly"),("Backups","Daily"),("Uptime monitoring","Included"),("Security scan","Weekly"),("Small edits","1 hour / month"),("Report","Monthly")],True,cta_text="Choose plan")}
{tier("Priority","$199","per month","For stores and busy sites that cannot go down.",[("Core, theme and plugin updates","Weekly, tested"),("Backups","Daily, off-site"),("Uptime monitoring","Included"),("Security scan","Weekly"),("Small edits","3 hours / month"),("Support","Priority queue")],cta_text="Choose plan")}
</div>
<div class="hourly">
<div><span class="label">Hourly support</span><h3 style="margin-top:14px">Bug fixes, changes and one-off tasks</h3><p class="mut">Available with or without a care plan. We estimate the hours before we start.</p></div>
<div class="hr-p">$50<small> / hour</small></div>
{btn("/contact/","Request support")}
</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap faq">
<div><span class="label">FAQ</span><h2 style="margin-top:22px">Questions, <em>answered.</em></h2></div>
<div>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)}</div>
</div></section>
{cta('Not sure which <em>fits?</em>')}
'''
ld_faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq if "[" not in a]}

# ---------------- WORK
feat = [p for p in P if p[6]]; more = [p for p in P if not p[6]]
work = f'''
<section class="page-hero"><div class="wrap">
<span class="label">Our work</span>
<h1 style="margin-top:28px">Websites we <em>designed and built.</em></h1>
<p>Booking platforms, course businesses, migrations and brand sites. Each one links to the live site.</p>
</div></section>
<section class="dark sec" style="padding-top:110px"><div class="wrap">
<div class="work-grid">{case(feat[0],"wide")}{case(feat[1])}{case(feat[2],"offset")}</div>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="label">More projects</span><h2 style="margin-top:22px">Also <em>in the portfolio.</em></h2></div><p>More sites designed and built by Nybblex.</p></div>
<div class="work-grid" style="gap:70px 40px">{"".join(case(p,"",True) for p in more)}</div>
</div></section>
{cta('Want a site <em>like these?</em>')}
'''

# ---------------- ABOUT
about = f'''
<section class="page-hero"><div class="wrap">
<span class="label">About</span>
<h1 style="margin-top:28px">Small studio. <em>Senior work.</em></h1>
<p>Nybblex is a web design and development studio registered in the United States, working with clients in the US and UK.</p>
</div></section>
<section class="sec"><div class="wrap prose">
<div><span class="label">Who we are</span></div>
<div class="txt">
<p>Nybblex is a web design and development studio registered in the United States, building websites for businesses in the United States and United Kingdom.</p>
<p>We design and build custom WordPress websites, bespoke functionality such as ACF content models and API integrations, and fully managed Launchpad sites. After launch, we keep sites fast and secure through monthly care plans.</p>
<p>Our work covers booking platforms, course and content businesses, company websites and brand sites. For each one we start from the same question: what does the site need to do for the business? Bring in enquiries, take bookings, sell products or explain a service. Then we build to that goal.</p>
</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="label">What we do</span><h2 style="margin-top:22px">Design, build, <em>look after.</em></h2></div><p>One studio for the whole life of a website, from the first sketch to the monthly updates.</p></div>
<div class="steps" style="grid-template-columns:repeat(3,1fr)">
<div><span class="n">01</span><h3>Design</h3><p>Clear layouts and brand-led design, drawn up before any code is written.</p></div>
<div><span class="n">02</span><h3>Build</h3><p>WordPress builds, custom themes, ACF, API integrations and managed Launchpad sites.</p></div>
<div><span class="n">03</span><h3>Look after</h3><p>Updates, backups, monitoring and hourly support, so the site stays fast and safe.</p></div>
</div>
</div></section>

<section class="dark sec"><div class="wrap">
<div class="sec-head"><div><span class="label">Long-term partners</span><h2 style="margin-top:22px">Clients who <em>stay with us.</em></h2></div><p>Websites are never really finished. These are two of the businesses we keep building with.</p></div>
<div class="work-grid">
<div><a class="case" href="https://oxfordaxethrowing.com/" target="_blank" rel="noopener">{frame(PK["oxford-axe"])}</a><div class="meta" style="display:block;margin-top:24px"><h3 style="font-size:28px">Oxford Axe Throwing</h3><p style="color:var(--c-mut);margin-top:10px;max-width:50ch">Five years of working together. We built their booking platform with real-time reservations, digital waivers, member pricing and Square payments, and have supported it ever since.</p></div></div>
<div><a class="case" href="https://www.vintagedreams.co.uk/" target="_blank" rel="noopener">{frame(PK["vintage-dreams"])}</a><div class="meta" style="display:block;margin-top:24px"><h3 style="font-size:28px">Vintage Dreams</h3><p style="color:var(--c-mut);margin-top:10px;max-width:50ch">A wedding car hire company serving Essex and Suffolk. We designed and built their website from scratch on WordPress.</p></div></div>
</div>
<div style="margin-top:70px">{btn("/work/","See all projects","light")}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="label">How we work</span><h2 style="margin-top:22px">What you can <em>expect.</em></h2></div></div>
<div class="vals">
<div><h3>A written scope</h3><p>Pages, features, timeline and price agreed in writing before work starts.</p></div>
<div><h3>A fixed price</h3><p>No surprises. Extra work is quoted and approved before it is done.</p></div>
<div><h3>Direct access</h3><p>You talk to the people building your site, by email, WhatsApp or video call.</p></div>
<div><h3>Support after launch</h3><p>Every package includes support after go-live, with a care plan available after that.</p></div>
</div>
</div></section>
{cta()}
'''

# ---------------- CONTACT
contact = f'''
<section class="page-hero" style="padding-bottom:130px"><div class="wrap contact">
<div>
<span class="label">Contact</span>
<h1 style="margin-top:28px;font-size:clamp(44px,6vw,84px)">Let&rsquo;s talk about <em>your website.</em></h1>
<p>Send a few details and we will reply with next steps and a fixed quote.</p>
<div class="direct">
<a href="mailto:info@nybblex.com"><span><small>Email</small>info@nybblex.com</span><span class="go">{ARR}</span></a>
<a data-wa href="/contact/"><span><small>WhatsApp</small>Message us directly</span><span class="go">{ARR}</span></a>
</div>
</div>
<form data-quote>
<div class="row2"><label for="f-name">Name<input id="f-name" name="name" required autocomplete="name"></label>
<label for="f-email">Email<input id="f-email" name="email" type="email" required autocomplete="email"></label></div>
<div class="row2"><label for="f-phone">Phone or WhatsApp<input id="f-phone" name="phone" type="tel" autocomplete="tel"></label>
<label for="f-company">Company or current website<input id="f-company" name="company"></label></div>
<label for="f-package">Interested in<select id="f-package" name="package"><option>Launchpad ($99 per month)</option><option>WordPress Starter ($1,000)</option><option>WordPress Business ($1,800)</option><option>Custom / E-commerce ($3,000+)</option><option>Custom development (ACF, API, plugins)</option><option>Care plan (monthly)</option><option>Hourly support / bug fix</option><option>Not sure yet</option></select></label>
<label for="f-msg">Project details<textarea id="f-msg" name="message" rows="4" required></textarea></label>
<button class="btn" type="submit">Send request<span class="arr">{ARR}</span></button>
<p class="note">We only use your details to reply to this request.</p>
</form>
</div></section>
'''

pages = [
 ("/","index.html","Nybblex | Web Design & WordPress Development for US & UK Businesses","Nybblex designs and builds WordPress websites and managed Launchpad sites for small businesses in the United States and United Kingdom. From $99 per month.",home,None,ld_home),
 ("/services/","services/index.html","Website Design Packages & Pricing | Nybblex","Launchpad managed websites at $99 per month and WordPress websites from $1,000. Compare Starter, Business and Custom e-commerce packages.",services,"/services/",ld_faq),
 ("/work/","work/index.html","Our Work: WordPress Websites & Web Projects | Nybblex","WordPress websites designed and built by Nybblex: booking platforms, course sites, migrations and business websites.",work,"/work/",None),
 ("/about/","about/index.html","About Nybblex | Web Design & WordPress Development Studio","Nybblex is a US-registered web design and WordPress development studio. Custom websites, managed Launchpad sites and care plans for clients in the US and UK.",about,"/about/",None),
 ("/contact/","contact/index.html","Contact Nybblex | Request a Website Quote","Request a quote for a WordPress website or a Launchpad managed site. Email info@nybblex.com or message us on WhatsApp.",contact,"/contact/",None),
]
for path,f,t,d,b,c,l in pages:
    out=os.path.join(ROOT,f); os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w").write(fix(page(path,t,d,b,c,l)))
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{p[0]}</loc></url>\n" for p in pages)+"</urlset>\n")
open(os.path.join(ROOT,"404.html"),"w").write(fix(page("/404","Page not found | Nybblex","Page not found.",f'<section class="page-hero"><div class="wrap"><span class="label">404</span><h1 style="margin-top:28px">This page <em>does not exist.</em></h1><p>The link may be old or mistyped.</p><div style="margin-top:36px">{btn("/","Back to home")}</div></div></section>')))
print("built", [p[0] for p in pages])
