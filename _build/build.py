#!/usr/bin/env python3
"""Builds the Nybblex site with clean URLs (/services/ etc). Run: python3 _build/build.py"""
import os, json, time
V = str(int(time.time()))
PREFIX = os.environ.get("NYBBLEX_PREFIX","").rstrip("/")   # e.g. /nybblex-website for the GitHub Pages preview
PREVIEW = os.environ.get("NYBBLEX_PREVIEW","") == "1"       # preview builds are hidden from Google
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nybblex.com"
FB = "https://www.facebook.com/nybblex/"
NAV = [("/services/","Services"),("/work/","Work"),("/testimonials/","Testimonials"),("/about/","About"),("/contact/","Contact")]
ARR = '<svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M1 13L13 1M13 1H4M13 1v9" stroke="currentColor" stroke-width="1.6"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4.3-.4.7-1.4a.5.5 0 000-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.7 11.8 11.8 0 004.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 001.8-1.2 2.2 2.2 0 00.1-1.2c0-.1-.2-.2-.5-.3z"/></svg>'
MARK = '<svg viewBox="0 0 44 44" aria-hidden="true"><rect class="bit" x="0" y="0" width="20" height="20" rx="4.5"/><rect class="bit" x="24" y="0" width="20" height="20" rx="4.5"/><rect class="bit" x="0" y="24" width="20" height="20" rx="4.5"/><rect class="lit" x="24" y="24" width="20" height="20" rx="10"/></svg>'
LOGO = MARK + 'Nybblex'
CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'
def btn(href, text, cls="", extra=""): return f'<a class="btn {cls}" href="{href}"{extra}>{text}<span class="arr">{ARR}</span></a>'

ROBOTS = '<meta name="robots" content="noindex,nofollow">' if PREVIEW else '<meta name="robots" content="index,follow">'
def fix(html):
    if not PREFIX: return html
    return html.replace('href="/','href="'+PREFIX+'/').replace('src="/','src="'+PREFIX+'/').replace('href="'+PREFIX+'//','href="//')
def page(path, title, desc, body, cur=None, ld=None):
    AC = ' aria-current="page"'
    nav = "".join(f'<li><a href="{h}"{AC if h==cur else ""}>{t}</a></li>' for h,t in NAV)
    canon = BASE + path
    lds = [ld] if ld else []
    if path not in ("/", "/404"):
        trail, so_far = [("Home", "/")], "/"
        for part in path.strip("/").split("/"):
            so_far += part + "/"
            trail.append(({"ai-automation": "AI assistants & automation"}.get(part, part.replace("-", " ").title()), so_far))
        lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i,"name":n,"item":BASE+u} for i,(n,u) in enumerate(trail,1)]})
    ldj = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in lds)
    robots = '<meta name="robots" content="noindex,follow">' if path == "/404" else ROBOTS
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{robots}
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: https://*.google-analytics.com https://*.googletagmanager.com; connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com; form-action 'self' mailto:; base-uri 'self'; object-src 'none'; upgrade-insecure-requests">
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
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-site-verification" content="-wuuyv5HeDWy05u6oCYPn5-8lo3luduQhhK8FMF88K0">
<meta name="business-profile-verification" content="NR-jxBzB0KgP2YHZKXx9R-L-PqRQM9R3VbaJ6ZdQP20">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={V}">
{ldj}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="Nybblex home">{LOGO}</a>
<nav aria-label="Main"><ul>{nav}<li>{btn("/contact/?topic=call","Book a 15-min call")}</li></ul></nav>
<button class="menu" aria-expanded="false">Menu</button>
</div></header>
<main id="main" tabindex="-1">
{body}
</main>
<div class="ck" role="region" aria-label="Cookie choice" hidden><p>We would like to use Google Analytics cookies to see how the site is used. They load only if you accept. <a href="/cookies/">Cookie policy</a></p><div><button type="button" data-ck="no">Decline</button><button type="button" data-ck="yes">Accept</button></div></div>
<a class="wa" data-call href="/contact/?topic=call">{CAL}<span>Book a 15-min call</span></a>
<footer><div class="wrap">
<div class="ftop">
<div><a class="logo" href="/" style="color:var(--paper)">{LOGO}</a><p style="margin-top:18px;max-width:34ch">Web design and development studio, registered in the United States. Serving clients in the US and UK.</p></div>
<div><h4>Studio</h4><ul><li><a href="/services/">Services</a></li><li><a href="/work/">Work</a></li><li><a href="/testimonials/">Testimonials</a></li><li><a href="/about/">About</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="mailto:info@nybblex.com">info@nybblex.com</a></li><li><a data-call href="/contact/?topic=call">Book a 15-min call</a></li><li>Invoices via PayPal or Wise</li></ul></div>
<div><h4>Follow</h4><ul><li><a href="{FB}" rel="noopener" target="_blank">Facebook</a></li><!-- PLACEHOLDER: Instagram, YouTube --></ul></div>
</div>
<p class="wordmark" aria-hidden="true">Nybblex</p>
<div class="fbot"><span>&copy; 2026 Nybblex. All rights reserved.</span><span class="flinks"><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/terms/#refunds">Refund policy</a><a href="/cookies/">Cookies</a><button type="button" class="linkbtn" data-ck-open>Cookie settings</button></span></div>
</div></footer>
<script src="/assets/site.js?v={V}"></script>
</body>
</html>'''

# projects: key, name, url, host, description, tags, featured
P = [
 ("laura-guckian","Laura Guckian","https://lauraguckian.com/","lauraguckian.com","Website for an award-winning motherhood coach and podcaster: her podcast, talks and ways to work with her.",["WordPress","Coaching","Podcast"],1),
 ("healthy-busy-mom","Healthy Busy Mom","https://healthy-busy-mom.com/","healthy-busy-mom.com","Recipe website for a nurse practitioner and mom, with a recipe library and an email guide sign-up.",["WordPress","Recipes","Email sign-up"],1),
 ("moon-mama","Moon Mama Doula","https://moonmamadoulaservices.com/","moonmamadoulaservices.com","Website for a birth and postpartum doula: services, gallery, blog and free consultation requests.",["WordPress","Service business"],1),
 ("oxford-axe","Oxford Axe Throwing","https://oxfordaxethrowing.com/","oxfordaxethrowing.com","Booking platform with real-time reservations, digital waivers, member pricing and Square payments. Supported for five years.",["WordPress","WooCommerce Bookings","Square"],1),
 ("guildhawk","Guildhawk","https://www.guildhawk.com/","guildhawk.com","Moved from another CMS to WordPress, with a refreshed design.",["Migration","WordPress"],1),
 ("nobody-told-me","Nobodytoldme","https://nobodytoldme.com/","nobodytoldme.com","Content site with a LearnDash course platform, Shopify sales and Zapier and Mailchimp automation.",["WordPress","LearnDash","Automation"],1),
 ("vintage-dreams","Vintage Dreams","https://www.vintagedreams.co.uk/","vintagedreams.co.uk","Wedding car hire website, designed and built from scratch.",["Design","WordPress"],0),
 ("akkordia","Akkordia","https://akkordia.ai/","akkordia.ai","Product website designed with Claude and published by Nybblex.",["AI-assisted design"],0),
 ("total-ff","Total Foundations & Frames","https://totalff.co.uk/","totalff.co.uk","Construction company website, designed and built from scratch.",["Design","WordPress"],0),
 ("rosemont","Rosemont Residences","https://rosemontresidences.com/","rosemontresidences.com","Residential website with property listings and enquiry forms, delivered on a tight timeline.",["WordPress","Divi"],0),
]
PK = {p[0]:p for p in P}
TOP = [PK[k] for k in ("oxford-axe","laura-guckian","healthy-busy-mom","moon-mama","guildhawk")]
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
<div class="row"><p>Tell us what you need. You get a written scope and a fixed price before any work begins.</p><div style="display:flex;gap:14px;flex-wrap:wrap">{btn("/contact/?topic=call","Book a 15-min call")}<a class="btn line" href="/contact/">Get a quote</a></div></div>
</div></section>'''

# ---------------- TESTIMONIALS
# Words are copied from the client videos. Do not edit them. TODO Saeed: confirm name spellings.
T = [
 ("sybonia","In that case, I&rsquo;m free. That is something that even money can&rsquo;t buy.","Rohit Seth","CEO, Sybonia &middot; Toronto"),
 ("mosheq","They were extremely communicative, responsive and detail oriented.","Raj Manian","CEO, Mosheq Business Solutions"),
 ("germany","They helped me build the platform and helped me to be where we are today.","Susanne Liedtke","Founder, Nobodytoldme &middot; Germany"),
 ("myshoperon","In less than two weeks, she implemented everything I wanted for the site.","Catherine Chen","Founder &amp; CEO, MyShoperon"),
]
def voices():
    c = "".join(f'''<figure class="vc">
<div class="vc-video v-{k}" data-spot>
<video controls playsinline preload="none" poster="/assets/video/{k}.jpg?v={V}" aria-label="Video testimonial from {n}"><source src="/assets/video/{k}.mp4" type="video/mp4"></video>
<button type="button" class="spot-cover" aria-label="Play the video testimonial from {n}"><span class="vc-badge">{MARK}<b>Nybblex</b></span><span class="spot-play"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></span></button>
</div>
<div class="vc-body"><blockquote>{q}</blockquote><figcaption><b>{n}</b><span>{r}</span></figcaption></div>
</figure>''' for k,q,n,r in T)
    return f'<section class="sec"><div class="wrap"><div class="vcs">{c}</div></div></section>'

def spotlight():
    k,q,n,r = T[0]
    slides = "".join(f'<figure class="slide"><blockquote>&ldquo;{q}&rdquo;</blockquote><figcaption><img src="/assets/video/{k}.jpg?v={V}" alt="" width="52" height="52" loading="lazy"><span><b>{n}</b>{r}</span></figcaption></figure>' for k,q,n,r in T)
    return f'''<section class="dark sec" id="client-story"><div class="wrap">
<div class="sec-head"><div><span class="label">Client stories</span><h2 style="margin-top:22px">Clients who <em>come back.</em></h2></div><p>&ldquo;I have never seemed to go towards anybody else.&rdquo; Rohit Seth, on working with Rafia, our lead developer, for eight to nine years.</p></div>
<div class="spot">
<div class="spot-video" data-spot>
<video controls playsinline preload="none" poster="/assets/video/{k}.jpg?v={V}" aria-label="Video testimonial from {n}"><source src="/assets/video/{k}.mp4" type="video/mp4"></video>
<button type="button" class="spot-cover" aria-label="Play the video testimonial from {n}">
<span class="spot-logo">{MARK}<b>Nybblex</b></span>
<span class="spot-play"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></span>
<span class="spot-name"><b>{n}</b>{r}</span>
</button>
</div>
<div class="quotes" data-carousel aria-roledescription="carousel" aria-label="What clients say">
<div class="slides">{slides}</div>
<div class="c-nav" hidden><button type="button" data-prev aria-label="Previous quote">&larr;</button><div class="dots"></div><button type="button" data-next aria-label="Next quote">&rarr;</button></div>
<p style="margin-top:34px">{btn("/testimonials/","Watch all testimonials","light")}</p>
</div>
</div>
</div></section>'''

# ---------------- AI
AI = [
 ("Website AI assistant","Answers common questions from your own content, day and night, and passes the lead to you."),
 ("Booking and reminders","Online booking with automatic confirmations and reminders, so fewer people forget."),
 ("Enquiry follow-up","Every form goes to your CRM or inbox with an automatic reply and a follow-up task."),
 ("Email and review automation","Welcome emails, newsletters and review requests that run on their own."),
]
IND = [('Dental &amp; med spas', 'Appointment requests, reminders and the questions patients ask before they call.'), ('Home services', 'Quote requests answered and followed up while your team is out on the job.'), ('Coaches &amp; consultants', 'Discovery calls booked straight into your calendar, with the prep sent ahead.'), ('Entertainment venues', 'Party and event enquiries handled day and night, with deposits and details collected.'), ('Food &amp; content creators', 'Recipe questions, newsletter sign-ups and brand enquiries, sorted for you.'), ('Wellness &amp; birth services', 'Consultation requests and follow-up in your own words.')]
INDUSTRIES = ["Dental &amp; med spas","Home services","Coaches &amp; consultants","Entertainment venues","Food &amp; content creators","Wellness &amp; birth services"]
LOG = [
 ("Tue 9:41 pm","A visitor asks if Saturday is free. The assistant answers from your own content.","Website AI assistant"),
 ("Tue 9:42 pm","Booking added to your calendar. The customer gets a confirmation.","Booking and reminders"),
 ("Tue 9:42 pm","You get a text: &ldquo;New booking, Saturday 2:30.&rdquo; Details saved to your CRM.","Enquiry follow-up"),
 ("Fri 5:00 pm","A reminder goes out, so fewer people forget.","Booking and reminders"),
 ("Sat 4:15 pm","A thank-you email and a review request, sent automatically.","Email and review automation"),
]
def ai_section(full=False):
    caps = "".join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t,d in AI)
    rows = "".join(f'<div class="lr" style="--i:{i}"><time>{t}</time><p>{x}</p><span class="lt">{g}</span></div>' for i,(t,x,g) in enumerate(LOG))
    cells = "".join(f'<div class="ic"><h4>{n}</h4><p>{d}</p></div>' for n,d in IND)
    more = (btn("/contact/?topic=call","Book a 15-min call")+' <a class="ulink" href="/services/ai-automation/">Read the full page <span class="ar">&rarr;</span></a>') if full else btn("/services/ai-automation/","See AI &amp; automation")
    return f'''<section class="dark sec ai2"{' id="automation"' if full else ""}><div class="wrap">
<div class="sec-head"><div><span class="label">AI &amp; automation</span><h2 style="margin-top:22px">Let your website <em>do the follow-up.</em></h2></div><p>Small, focused assistants connected to the tools you already use. This is one enquiry, handled from first question to review request.</p></div>
<div class="ai-grid">
<dl class="acap">{caps}</dl>
<div class="log"><div class="log-top"><b>One enquiry, start to finish</b><span>Example</span></div>{rows}</div>
</div>
<div class="ai-ind">
<div class="ai-ind-h"><p class="ai-for">Who it is for</p><h3>Built for businesses that live on <em>enquiries and bookings.</em></h3></div>
<div class="igrid">{cells}</div>
</div>
<div class="ai-cta"><div class="ai-price">From <b>$500</b><small>setup, quoted after a short call</small></div>{more}</div>
</div></section>'''

DEMO = '''<div class="demo" data-demo>
<div class="demo-top"><i></i><b>Front desk assistant</b><span>Demo</span></div>
<div class="demo-log" aria-live="off">
<p class="u">Hi, do you have anything on Saturday for a cleaning?</p>
<p class="b">Yes. Saturday has 10:00 and 2:30 open. Which one suits you?</p>
<p class="u">2:30 please.</p>
<p class="b">Done. Can I take your name and mobile number for the reminder?</p>
<p class="s">&#10003; Booking added &middot; reminder scheduled &middot; team notified</p>
</div>
<p class="demo-foot">Scripted example of an assistant we can build for your business.</p>
</div>'''

# ---------------- HOME
def mlogo(p): return f'<span><img{" class=inv" if p[0]=="nobody-told-me" else ""} src="/assets/logos/{p[0]}.{"svg" if p[0]=="laura-guckian" else "png"}?v={V}" alt="{p[1]}" height="44" loading="lazy"></span>'
marq = "".join(mlogo(p) for p in P*2)
home = f'''
<section class="hero"><div class="wrap">
<div class="hero-grid">
<div>
<span class="label rise">US-registered web &amp; automation studio</span>
<h1 class="rise d1" style="margin-top:28px">Websites that work <br>as hard <em>as you do.</em></h1>
<p class="rise d2 lead">We design websites and add AI assistants and automations that answer enquiries, take bookings and follow up, for small and growing businesses in the United States.</p>
<div class="cta rise d3">{btn("/contact/?topic=call","Book a 15-min call")}<a class="btn line" href="/work/">View our work</a></div>
</div>
<div class="rise d3">{DEMO}</div>
</div>
</div>
</section>

<section class="band"><div class="wrap">
<p class="band-t">WordPress since <em>2013.</em> A US-registered studio. <em>Clients who stay</em> for years.</p>
<div class="band-c">
<div><b>Written, fixed quotes</b><span>Scope and price in writing before any work begins.</span></div>
<div><b>Yours to keep</b><span>WordPress builds run on your hosting, in your name.</span></div>
<div><b>Managed from $99/month</b><span>Launchpad: we build, host and look after it.</span></div>
</div>
</div></section>


<section class="sec"><div class="wrap sx-wrap">
<div class="sx-intro"><span class="label">Services</span><h2 style="margin-top:22px">One studio, <em>from first page to follow-up.</em></h2><p>Start with a website, add an assistant that answers and books, and let us keep it all healthy.</p><p style="margin-top:26px"><a href="/services/" class="ulink">Compare all packages <span class="ar">&rarr;</span></a></p></div>
<div class="sx">
<a href="/services/#launchpad"><span class="n">01</span><div><h3>Launchpad</h3><p>A professional website we build, host and manage for one monthly fee. Live in days.</p></div><div class="pr">$99<small>per month</small></div><span class="go">{ARR}</span></a>
<a href="/services/#wordpress"><span class="n">02</span><div><h3>Custom WordPress websites</h3><p>Designed around your business, built on your hosting and handed over to you.</p><div class="mini"><span>Starter $1,000</span><span>Business $1,800</span><span>E-commerce $3,000+</span></div></div><div class="pr">$1,000<small>and up</small></div><span class="go">{ARR}</span></a>
<a href="/services/ai-automation/" class="new"><span class="n">03</span><div><h3>AI assistants &amp; automation <span class="tag-new">New</span></h3><p>An assistant that answers questions, takes bookings and follows up on every enquiry.</p></div><div class="pr">$500<small>setup, from</small></div><span class="go">{ARR}</span></a>
<a href="/services/#custom"><span class="n">04</span><div><h3>Custom development</h3><p>Custom themes, ACF, API integrations and plugins, built around your workflow.</p></div><div class="pr sm">Quoted<small>after scoping</small></div><span class="go">{ARR}</span></a>
<a href="/services/#care"><span class="n">05</span><div><h3>Care &amp; maintenance</h3><p>Updates, backups and monitoring each month, plus hourly support at $50.</p></div><div class="pr">$49<small>per month</small></div><span class="go">{ARR}</span></a>
</div>
</div></section>

{ai_section()}

<section class="sec paper-work"><div class="wrap">
<div class="sec-head"><div><span class="label">Selected work</span><h2 style="margin-top:22px">Real sites. <em>Real clients.</em></h2></div><p>Coaches, food creators, service businesses and booking platforms, live and in use today.</p></div>
<div class="work-grid stag">{"".join(case(p) for p in TOP[1:4])}{case(PK["oxford-axe"])}</div>
<div style="margin-top:clamp(48px,6vw,80px);text-align:center">{btn("/work/","See all projects")}</div>
</div></section>

<section class="sec tint"><div class="wrap">
<div class="sec-head"><div><span class="label">Process</span><h2 style="margin-top:22px">Clear from <em>day one.</em></h2></div><p>You always know what is being built, what it costs and when it will be ready.</p></div>
<div class="flow">
<div class="fs" style="--i:0"><div class="bar"><i></i></div><div class="fs-top"><span class="n">01</span><span class="pill">15-minute call</span></div><h3>Understand</h3><p>A short call about your business, your customers and what the site must do.</p><div class="get"><small>You get</small><span>A clear brief of what you need</span></div></div><div class="fs" style="--i:1"><div class="bar"><i></i></div><div class="fs-top"><span class="n">02</span><span class="pill">Fixed price</span></div><h3>Plan</h3><p>A written scope, timeline and fixed price, before any work begins.</p><div class="get"><small>You get</small><span>Scope, timeline and price in writing</span></div></div><div class="fs" style="--i:2"><div class="bar"><i></i></div><div class="fs-top"><span class="n">03</span><span class="pill">You approve</span></div><h3>Build</h3><p>Design and development with set review rounds, so you approve every step.</p><div class="get"><small>You get</small><span>Preview links at every review round</span></div></div><div class="fs last" style="--i:3"><div class="bar"><i></i></div><div class="fs-top"><span class="n">04</span><span class="pill">Support after</span></div><h3>Launch</h3><p>We go live, test on every device and stay on for support after launch.</p><div class="get"><small>You get</small><span>A live, tested site and a person to call</span></div></div>
</div>
</div></section>

{spotlight()}

<section class="sec trust2"><div class="wrap">
<div class="sec-head"><div><span class="label">Trusted by</span><h2 style="margin-top:22px">Ten businesses, <em>one standard.</em></h2></div><p>Creators, coaches, venues and platforms, from one-page sites to booking systems.</p></div>
<div class="tgrid">{"".join(mlogo(p) for p in P)}</div>
</div></section>
{cta()}
'''
ld_home = {"@context":"https://schema.org","@type":"ProfessionalService","@id":BASE+"/#org","name":"Nybblex","url":BASE+"/","logo":BASE+"/assets/apple-touch-icon.png","image":BASE+"/assets/og-image.png","email":"info@nybblex.com","description":"Website design, WordPress development, AI assistants and automation, and managed websites for small businesses and growing companies.","areaServed":[{"@type":"Country","name":"United States"},{"@type":"Country","name":"United Kingdom"}],"sameAs":[FB],"priceRange":"$99/month - $3,000+","makesOffer":[{"@type":"Offer","name":"Launchpad managed website","price":"99","priceCurrency":"USD","description":"Monthly subscription"},{"@type":"Offer","name":"WordPress Website Starter","price":"1000","priceCurrency":"USD"},{"@type":"Offer","name":"WordPress Website Business","price":"1800","priceCurrency":"USD"}]}

# ---------------- SERVICES
faq = [
 ("What is included in Launchpad?","Up to 5 sections or pages, a contact form, a click-to-call button, a Google Map, mobile-friendly design, hosting, domain connection and security updates. Two rounds of changes are included before launch. Later changes are billed at the hourly support rate. Delivery is about 2 to 3 business days after we receive your content."),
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

<div class="tabs-bar"><div class="wrap"><div class="tabs" role="tablist" aria-label="Services"><button role="tab" data-tab="websites">Websites</button><button role="tab" data-tab="ai">AI &amp; automation</button><button role="tab" data-tab="care">Care &amp; support</button></div></div></div>

<div data-panel="websites">
<section class="dark" id="launchpad" style="padding:110px 0 130px"><div class="wrap">
<div class="ai">
<div><span class="label">01 &middot; Launchpad</span><div class="price">$99<small> / month</small></div><p style="font-size:18px;max-width:42ch;color:var(--c-soft)">For small businesses that need a professional website without managing it. We build it, host it and keep it running.</p><div style="margin-top:34px">{btn("/contact/","Get started")}</div></div>
<ul><li>Up to 5 sections or pages</li><li>Contact form, click-to-call button and Google Map</li><li>Mobile-friendly design</li><li>Hosting, domain connection and security updates</li><li>2 rounds of changes before launch</li><li>Ready in about 2 to 3 business days</li></ul>
</div>
<p class="mut" style="margin-top:20px;font-size:15px">Add-ons: booking, extra pages (quoted). Domain registration at cost.</p>
</div></section>

<section class="sec" id="wordpress"><div class="wrap">
<div class="sec-head"><div><span class="label">02 &middot; WordPress websites</span><h2 style="margin-top:22px">Built on your hosting. <em>Owned by you.</em></h2></div><p>Custom design, handed over when it is done. Projects start at $1,000.</p></div>
<div class="tiers">
{tier("Starter","$1,000","one-time","A polished site from a premium template, adapted to your brand.",[("Pages","Up to 5"),("Design","Premium template"),("Includes","Forms, call button, basic SEO"),("Revisions","2 rounds"),("Support","14 days"),("Delivery","10 to 14 days")])}
{tier("Business","$1,800","one-time","Custom design with booking, blog and performance work built in.",[("Pages","Up to 10"),("Design","Custom, your brand"),("Includes","Booking, blog, speed, Analytics"),("Revisions","3 rounds"),("Support","30 days"),("Delivery","3 to 4 weeks")],True)}
{tier("Custom / E-commerce","$3,000+","quoted","Fully custom builds and WooCommerce stores, scoped after a call.",[("Pages","Scoped"),("Design","Fully custom"),("Includes","WooCommerce, payments, integrations"),("Revisions","Agreed in scope"),("Support","60 days"),("Delivery","4 to 8 weeks")])}
</div>
<div class="terms"><span>50% to start, 50% before handover</span><span>Extra scope quoted in writing</span><a href="#care" style="text-decoration:underline">Care plans from $49 / month</a></div>
</div></section>


<section class="dark sec" id="custom"><div class="wrap">
<div class="sec-head"><div><span class="label">03 &middot; Custom development</span><h2 style="margin-top:22px">Built around <em>your workflow.</em></h2></div><p>When a template or page builder is not enough. Custom themes, structured content and integrations with the tools your business already uses.</p></div>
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

</div>

<div data-panel="ai">{ai_section(True)}</div>

<div data-panel="care">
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

</div>

<section class="sec"><div class="wrap faq">
<div><span class="label">FAQ</span><h2 style="margin-top:22px">Questions, <em>answered.</em></h2></div>
<div>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)}</div>
</div></section>
{cta('Not sure which <em>fits?</em>')}
'''
ld_faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq if "[" not in a]}

# ---------------- WORK
feat = TOP; more = [p for p in P if p not in TOP]
work = f'''
<section class="page-hero"><div class="wrap">
<span class="label">Our work</span>
<h1 style="margin-top:28px">Websites we <em>designed and built.</em></h1>
<p>Booking platforms, coaching and creator sites, service businesses and migrations. Each one links to the live site.</p>
</div></section>
<section class="dark sec" style="padding-top:110px"><div class="wrap">
<div class="work-grid">{case(feat[0],"wide")}{"".join(case(p) for p in feat[1:])}</div>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="label">More projects</span><h2 style="margin-top:22px">Also <em>in the portfolio.</em></h2></div><p>More sites designed and built by Nybblex.</p></div>
<div class="work-grid" style="gap:70px 40px">{"".join(case(p,"",True) for p in more)}</div>
</div></section>
{cta('Want a site <em>like these?</em>')}
'''

# ---------------- TESTIMONIALS PAGE
testimonials = f'''
<section class="page-hero t-hero"><div class="wrap">
<div><span class="label">Testimonials</span>
<h1 style="margin-top:28px">In their <em>own words.</em></h1></div>
<p>Four clients on camera: a brand advisory in Toronto, a business solutions company, a health platform in Germany and an online shop founder. Press play to hear them.</p>
</div></section>
{voices()}
{cta()}
'''

# ---------------- ABOUT
about = f'''
<section class="page-hero"><div class="wrap">
<span class="label">About</span>
<h1 style="margin-top:28px">Small studio. <em>Senior work.</em></h1>
<p>Nybblex is a web design and development studio registered in the United States, working with businesses in the US and UK.</p>
</div></section>
<section class="sec"><div class="wrap prose">
<div><span class="label">Who we are</span></div>
<div class="txt">
<p>We build websites and the automations behind them, and we stay on to look after them.</p>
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
<div style="margin-top:70px">{btn("/work/","See all projects")}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="label">How we work</span><h2 style="margin-top:22px">What you can <em>expect.</em></h2></div></div>
<div class="vals">
<div><h3>A written scope</h3><p>Pages, features, timeline and price agreed in writing before work starts.</p></div>
<div><h3>A fixed price</h3><p>No surprises. Extra work is quoted and approved before it is done.</p></div>
<div><h3>Direct access</h3><p>You talk to the people building your site, by email, phone or video call.</p></div>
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
<a data-call href="/contact/?topic=call"><span><small>15-minute call</small>Ask for a time</span><span class="go">{ARR}</span></a>
</div>
</div>
<form data-quote action="/contact.php" method="post">
<div class="row2"><label for="f-name">Name<input id="f-name" name="name" required autocomplete="name"></label>
<label for="f-email">Email<input id="f-email" name="email" type="email" required autocomplete="email"></label></div>
<div class="row2"><label for="f-phone">Phone<input id="f-phone" name="phone" type="tel" autocomplete="tel"></label>
<label for="f-company">Company or current website<input id="f-company" name="company"></label></div>
<label for="f-package">Interested in<select id="f-package" name="package"><option>Launchpad ($99 per month)</option><option>15-minute call</option><option>AI assistant / automation</option><option>WordPress Starter ($1,000)</option><option>WordPress Business ($1,800)</option><option>Custom / E-commerce ($3,000+)</option><option>Custom development (ACF, API, plugins)</option><option>Care plan (monthly)</option><option>Hourly support / bug fix</option><option>Not sure yet</option></select></label>
<label for="f-msg">Project details<textarea id="f-msg" name="message" rows="4" required></textarea></label>
<button class="btn" type="submit">Send request<span class="arr">{ARR}</span></button>
<input class="hp" type="text" name="website2" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="note">By sending this form you agree that we use your details to reply, as described in our <a href="/privacy/">Privacy Policy</a>.</p>
<p class="status" role="status" hidden></p>
</form>
</div></section>
'''


# ---------------- AI & AUTOMATION PAGE
aiq = [
 ("Will it sound like a robot to my customers?","It answers from content you approve, in your wording. It says when it passes a question to you. Customers can still call you or use the contact form."),
 ("What happens when it does not know the answer?","It does not guess. It tells the visitor that you will reply, and it sends you the question by email or text."),
 ("Can it book appointments on my calendar?","Yes. We connect it to your calendar or booking tool. Tell us which one you use on the call. It shows open times, books the slot and sends a confirmation and a reminder."),
 ("How much does it cost?","Setup starts at $500. The price depends on the number of automations, the tools we connect and any custom connections. You get the price in writing before we start. Subscriptions to the tools you use, such as booking or email software, are billed to you by those tools."),
 ("Do I need a new website for this?","No. We add it to your current website. We check your site on the call and tell you if anything has to change first."),
 ("Who sees my customers' details?","The details go to the tools you choose: your inbox, your calendar or your CRM. We do not use your customers' details for anything else."),
 ("How long does it take?","We put a date in the written scope before work starts. The date depends on how many automations you ask for and how fast you send us your content."),
 ("What if I want to change it or stop later?","There is no contract for the setup. Changes after launch cost $50 per hour, quoted before we start. We open tool accounts in your name where the tool allows it, so you keep them if you stop."),
]
ld_ai = {"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":BASE+"/#org","name":"Nybblex","url":BASE+"/","logo":BASE+"/assets/apple-touch-icon.png","email":"info@nybblex.com","sameAs":[FB]},
 {"@type":"Service","@id":BASE+"/services/ai-automation/#service","name":"AI assistants and automation for business websites","serviceType":"AI assistant and workflow automation","provider":{"@id":BASE+"/#org"},"areaServed":{"@type":"Country","name":"United States"},"description":"A website assistant that answers questions, online booking with reminders, enquiry follow-up and email and review automation, connected to the tools a business already uses.","offers":{"@type":"Offer","priceCurrency":"USD","priceSpecification":{"@type":"PriceSpecification","minPrice":500,"priceCurrency":"USD"},"description":"Setup from $500. Price agreed in writing before work starts."}},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in aiq]},
]}
_ic = "".join(f'<div class="ic"><h4>{n}</h4><p>{d}</p></div>' for n,d in IND)
_wg = [("Website AI assistant","A chat box on your site. It answers questions from content you approve: prices, hours, services and locations. It passes the visitor to you when it cannot answer."),
 ("Booking and reminders","Visitors pick a time on your calendar. They get a confirmation and a reminder. You get a notice for each booking."),
 ("Enquiry follow-up","Every form goes to your inbox or CRM. The sender gets a reply at once. You get a task to follow up."),
 ("Email and review automation","A welcome email after sign-up. A review request after a visit. A mailing list that updates itself.")]
_wgh = "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t,d in _wg)
_steps = [("Book a 15-minute call","Tell us what customers ask and which tools you use."),("Get a written scope","Scope, price and date, in writing."),("We build and test","You test it with us before it goes live."),("Go live","We switch it on and hand over a short guide.")]
_sh = "".join(f'<div class="fs{" last" if i==3 else ""}" style="--i:{i}"><div class="bar"><i></i></div><div class="fs-top"><span class="n">0{i+1}</span></div><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(_steps))
aipage = f'''
<section class="page-hero t-hero ai-hero"><div class="wrap">
<div><span class="label">AI &amp; automation</span>
<h1 style="margin-top:28px">Assistants that answer, book and <em>follow up.</em></h1></div>
<div><p>We build assistants and automations for business websites. They answer questions, book appointments and follow up on every enquiry.</p>
<div class="cta" style="display:flex;gap:14px;flex-wrap:wrap;margin-top:30px">{btn("/contact/?topic=call","Book a 15-min call")}<a class="btn line" href="#price">See the price</a></div></div>
</div></section>

<section class="dark sec"><div class="wrap">
<div class="sec-head"><div><span class="label">Who it is for</span><h2 style="margin-top:22px">Businesses that live on <em>enquiries and bookings.</em></h2></div><p>If customers ask the same questions every week and book by phone or form, this fits.</p></div>
<div class="igrid reveal">{_ic}</div>
<p class="mut" style="margin-top:34px;max-width:60ch">If you get a few enquiries a month, a contact form is enough. Start with the website first.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="label">What you get</span><h2 style="margin-top:22px">What we <em>set up.</em></h2></div><p>Each part works alone. Most clients start with one or two.</p></div>
<div class="vals">{_wgh}</div>
<div class="terms" style="margin-top:40px"><span>A written scope and fixed price before work starts</span><span>Connections to the tools you already use</span><span>A test run with you before launch</span><span>A short guide on how to change answers</span></div>
</div></section>

<section class="sec tint" id="price"><div class="wrap">
<div class="sec-head"><div><span class="label">Price</span><h2 style="margin-top:22px">Setup from <em>$500.</em></h2></div><p>One setup fee, agreed in writing before work starts.</p></div>
<div class="vals">
<div><h3>What sets the price</h3><p>The number of automations. The tools we connect. Custom connections between tools. The amount of content the assistant needs.</p></div>
<div><h3>What is billed separately</h3><p>Subscriptions to the tools you use, such as booking or email software, are billed to you by those tools. Changes after launch cost $50 per hour, quoted before we start.</p></div>
</div>
</div></section>

<section class="dark sec"><div class="wrap">
<div class="sec-head"><div><span class="label">How to start</span><h2 style="margin-top:22px">Four steps, <em>one call.</em></h2></div><p>The first step is a 15-minute call. There is no charge for it.</p></div>
<div class="flow">{_sh}</div>
<div style="margin-top:var(--H)">{btn("/contact/?topic=call","Book a 15-min call")}</div>
</div></section>

<section class="sec"><div class="wrap faq">
<div><span class="label">FAQ</span><h2 style="margin-top:22px">Questions, <em>answered.</em></h2></div>
<div>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in aiq)}</div>
</div></section>
{cta('Want an assistant for <em>your business?</em>')}
'''

# ---------------- LEGAL (drafts: have a lawyer check before relying on them)
UPDATED = "December 20, 2026"
MAIL = '<a href="mailto:info@nybblex.com">info@nybblex.com</a>'
def legal(title, intro, parts):
    body = "".join(f'<h2 id="{i}">{h}</h2>{t}' for i,h,t in parts)
    return f'<section class="page-hero legal"><div class="wrap"><div class="doc"><span class="label">Legal</span><h1>{title}</h1><p class="upd">Last updated: {UPDATED}</p><p>{intro}</p>{body}</div></div></section>'

privacy = legal("Privacy Policy", "This policy explains what Nybblex collects through nybblex.com, why, and what you can ask us to do. Nybblex is a web design and development studio registered in the United States.", [
 ("collect","What we collect",'<ul><li><b>Contact form:</b> your name, email address and project details, and your phone number and company or website if you add them.</li><li><b>Email and calls:</b> what you send us, and the details you enter when you book a call.</li><li><b>Spam protection:</b> a scrambled (hashed) form of your IP address, used to limit repeated form messages.</li><li><b>Server logs:</b> our hosting provider may record technical details such as IP address, browser and pages requested.</li></ul>'),
 ("use","How we use it",'<p>We use your details to reply to you, prepare quotes, deliver the work you ask for, send invoices and protect the site from abuse. We do not sell your personal information and we do not share it for advertising.</p><p>Form messages are emailed to us. The website does not keep a database of them.</p>'),
 ("consent","Contact form consent",'<p>When you send the contact form, you agree that we may use the details in it to reply to your request. You can withdraw that agreement at any time by emailing us.</p>'),
 ("others","Services that receive data",'<ul><li><b>Calendly:</b> opens when you book a call, under its own privacy policy.</li><li><b>Google Analytics:</b> measures visits, only if you accept cookies.</li><li><b>Google Fonts:</b> loads the fonts on this site, so Google receives your IP address and browser details.</li><li><b>Our hosting and email providers:</b> store and deliver the site and our messages.</li><li><b>PayPal and Wise:</b> process payments if you become a client.</li></ul><p>Some of these providers may process data outside your country.</p>'),
 ("cookies","Cookies and analytics",'<p>See our <a href="/cookies/">Cookie Policy</a>.</p>'),
 ("keep","How long we keep it",'<p>We keep enquiries and client records for as long as we need them to reply, deliver work and meet legal or accounting duties. You can ask us to delete them sooner.</p>'),
 ("rights","Your choices and rights",'<p>Email ' + MAIL + ' to see, correct or delete the personal information we hold about you, or to object to how we use it.</p>'),
 ("laws","Local laws",'<p><b>California and other US states:</b> you may have rights to know, correct and delete your information. We do not sell personal information and do not track visitors across other websites, so the site does not respond differently to Do Not Track signals.</p><p><b>United Kingdom and European Union:</b> we use your details to take steps you ask for before a contract, to perform a contract, and for our legitimate interest in running and protecting the business. You may complain to your data protection authority, which in the UK is the Information Commissioner\u2019s Office.</p>'),
 ("images","Images on this site",'<p>Some graphics on this site may be created with AI tools. Project screenshots, client logos and testimonial videos show real clients and their work, and belong to their owners.</p>'),
 ("children","Children",'<p>This site is for businesses. It is not meant for children under 16 and we do not knowingly collect their information.</p>'),
 ("contact","Contact and changes",'<p>Questions: ' + MAIL + '. If this policy changes, we update the date at the top of this page.</p>'),
])

terms = legal("Terms and Conditions", "These terms apply to your use of nybblex.com and to services you buy from Nybblex. A written scope or quote that you approve takes priority where it says something different.", [
 ("services","Services and quotes",'<p>Prices on this site are in US dollars. Before custom work starts, you get a written scope and price to approve. Extra work is quoted before it is done. Third-party subscriptions, such as booking or email software, are billed to you by those providers.</p>'),
 ("payment","Payment",'<p>We invoice through PayPal or Wise. WordPress projects are 50 percent to start and 50 percent before handover. Launchpad is $99 per month, billed in advance, with the first month paid before the site goes live.</p>'),
 ("cancel","Cancelling a monthly plan",'<p>Launchpad and care plans have no long contract. To cancel, give us one month of notice (30 days for care plans). After the notice period a Launchpad site goes offline, and your content stays available for export for 30 days.</p>'),
 ("refunds","Refund policy",'<p>If you cancel before work starts, we refund your payment in full. Once work has started or the site is live, payments are not refundable.</p>'),
 ("own","Ownership",'<p><b>Launchpad:</b> you own your content and domain, and we host the site while your subscription is active. <b>WordPress projects:</b> you own the site, and we hand everything over at the end of the project. Third-party themes, plugins and fonts stay under their own licenses.</p>'),
 ("yours","Your content",'<p>You confirm that you have the right to use the text, photos, logos and other material you give us.</p>'),
 ("site","Using this website",'<p>Do not misuse the site, attempt to break its security, or copy its design and content without permission. The assistant examples and demos are illustrations and use made-up businesses or scripted replies.</p>'),
 ("liability","Liability",'<p>We work with care, but we cannot promise that a website will never have errors or downtime, or that it will produce a particular amount of traffic or sales. To the extent the law allows, we are not liable for indirect loss, and our total liability for a service is limited to what you paid for it.</p>'),
 ("contact","Contact",'<p>Questions about these terms: ' + MAIL + '.</p>'),
])

cookies = legal("Cookie Policy", "Cookies and similar storage are small pieces of information a website saves in your browser.", [
 ("now","What this site stores today",'<p>The site saves your answer to the cookie banner in your browser, so we do not ask again. It does not use advertising cookies. Unless you accept, no analytics cookies are set.</p>'),
 ("analytics","Analytics",'<p>If you choose Accept, we use Google Analytics to count visits and see which pages and buttons are used. It sets cookies named <code>_ga</code> and <code>_ga_*</code>, which can last up to two years, and sends Google details such as the pages viewed, device, browser and approximate location. If you choose Decline, it does not load.</p>'),
 ("other","Other services",'<p>Booking a call opens Calendly, which sets its own cookies under its own policy. Fonts load from Google Fonts.</p>'),
 ("change","Change your choice",'<p><button type="button" class="linkbtn" data-ck-open>Open cookie settings</button>. You can also delete stored data in your browser settings.</p>'),
])

pages = [
 ("/","index.html","Website Design, WordPress & AI Automation | Nybblex","Nybblex designs small business websites and builds AI assistants and automations in the US. WordPress since 2013. Managed websites from $99 per month.",home,None,ld_home),
 ("/services/","services/index.html","Small Business Website Design Pricing | Nybblex","Launchpad managed websites at $99 per month and WordPress websites from $1,000. Compare Starter, Business and Custom e-commerce packages.",services,"/services/",ld_faq),
 ("/services/ai-automation/","services/ai-automation/index.html","AI Assistants & Automation for Business Websites | Nybblex","AI assistants, online booking, enquiry follow-up and email automation for business websites. Setup from $500, price agreed in writing before work starts.",aipage,"/services/",ld_ai),
 ("/work/","work/index.html","WordPress Website Design Portfolio | Nybblex","WordPress websites designed and built by Nybblex: booking platforms, course sites, migrations and business websites.",work,"/work/",None),
 ("/testimonials/","testimonials/index.html","Web Design Client Testimonials | Nybblex","Watch Nybblex clients talk about their websites and web projects in their own words, in short video testimonials from founders and business owners.",testimonials,"/testimonials/",None),
 ("/about/","about/index.html","About Nybblex | Web Design & WordPress Development Studio","A US-registered web design and WordPress studio: custom websites, managed Launchpad sites and care plans for clients in the US and UK.",about,"/about/",None),
 ("/privacy/","privacy/index.html","Privacy Policy | Nybblex","What Nybblex collects through this website, why, and what you can ask us to do.",privacy,None,None),
 ("/terms/","terms/index.html","Terms, Payments and Refund Policy | Nybblex","Terms for Nybblex website and automation services, including payment, cancellation and refunds.",terms,None,None),
 ("/cookies/","cookies/index.html","Cookie Policy | Nybblex","What this website stores in your browser and how to change your choice.",cookies,None,None),
 ("/contact/","contact/index.html","Get a Website Design Quote | Contact Nybblex","Tell us about your website or automation project and get a written scope and fixed quote. Email info@nybblex.com or book a 15-minute call.",contact,"/contact/",None),
]
for path,f,t,d,b,c,l in pages:
    out=os.path.join(ROOT,f); os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w").write(fix(page(path,t,d,b,c,l)))
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{p[0]}</loc></url>\n" for p in pages)+"</urlset>\n")
open(os.path.join(ROOT,"404.html"),"w").write(fix(page("/404","Page not found | Nybblex","Page not found.",f'<section class="page-hero"><div class="wrap"><span class="label">404</span><h1 style="margin-top:28px">This page <em>does not exist.</em></h1><p>The link may be old or mistyped.</p><div style="margin-top:36px">{btn("/","Back to home")}</div></div></section>')))
open(os.path.join(ROOT,"llms.txt"),"w").write(f"""# Nybblex

> US-registered web design and development studio. WordPress since 2013. Serves small and growing businesses in the US and UK.

## Services and prices (US dollars)
- Launchpad managed website: $99 per month
- Custom WordPress website: Starter $1,000, Business $1,800, Custom or e-commerce from $3,000
- AI assistants and automation: setup from $500, price agreed in writing
- Care plans: $49, $99 or $199 per month. Hourly support: $50

## Pages
""" + "".join(f"- [{p[2].split(' | ')[0]}]({BASE}{p[0]}): {p[3]}\n" for p in pages) + """
## Contact
- Email: info@nybblex.com
- Book a 15-minute call: https://calendly.com/saeed-nwz/15min
""")
print("built", [p[0] for p in pages])
