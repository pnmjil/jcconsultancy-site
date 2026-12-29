#!/usr/bin/env python3
"""JC Consultancy Services: static site generator. Edit content.json, then run: python3 build_site.py"""
import json, os, re, shutil, html, datetime, urllib.parse
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,'site')
DOMAIN=os.environ.get('JC_DOMAIN','jcconsultancy.co.ke')
URL='https://'+DOMAIN
PHONE='0735 849 506'; TEL='+254735849506'; WA='254735849506'; EMAIL=os.environ.get('JC_EMAIL','jconsultantsservices@gmail.com')
NAME='JC Consultancy Services'; TAG='Compliance made simple.'
shutil.rmtree(OUT,ignore_errors=True)
C=json.load(open(os.path.join(HERE,'content.json'),encoding='utf-8'))
E=html.escape
CATS=[('company-registry','Company Registry','COMPANY','Registration of companies, LLPs and business names, changes to company records, conversions, dissolution, returns and beneficial ownership, handled through the Business Registration Service systems.',['Company registration','Company Registry','Company conversion']),
('directors-shareholders','Directors & Shareholders','DIRECTORS','Adding directors, allocating and reallocating shares, and handling the exit of a director or shareholder, with the filings that go with each change.',[]),
('tax-compliance','Tax & Compliance','TAX','KRA PIN and tax compliance, eTIMS registration, AGPO certificates, and individual, company and monthly VAT returns.',['Tax & compliance','AGPO']),
('nca','NCA Services','NCA','Contractor registration for local and foreign firms, class upgrades, annual licence renewals, project registration, and accreditation of site supervisors and skilled workers.',['NCA Services']),
('ntsa','NTSA Services','NTSA','Driving licence applications and renewals, eLogbook and transfers, new and duplicate logbooks, force transfers and vehicle inspection booking.',['NTSA'])]
SMAP={s[0]:s[1] for s in C['S']}
def wa(msg): return 'https://wa.me/%s?text=%s'%(WA,urllib.parse.quote(msg))
def d(s): return datetime.datetime.strptime(s,'%d %b %Y')
POSTS=C['P']
POSTS.sort(key=lambda p:d(p['date']),reverse=True)
def fixlinks(b): return re.sub(r"href=\\?['\"]#([a-z0-9-]+)\\?['\"]",r'href="/guides/\1/"',b)
CSS=open(os.path.join(HERE,'assets_src','style.css'),encoding='utf-8').read()
JS=open(os.path.join(HERE,'assets_src','site.js'),encoding='utf-8').read().replace('__WA__',WA).replace('__EMAIL__',EMAIL)
def head(title,desc,path,jsonld=None,og='/assets/og.png'):
    can=URL+path
    j=''.join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False) for x in (jsonld or []))
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{can}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{can}"><meta property="og:image" content="{URL}{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><meta name="theme-color" content="#2b2668">
<link rel="stylesheet" href="/assets/style.css">{j}</head><body>'''
def header():
    sv=''.join(f'<a href="/services/{s}/">{E(n)}</a>' for s,n,k,i,t in CATS)
    return f'''<a class="skip" href="#main">Skip to content</a><header class="hd"><div class="w hdin"><a class="brand" href="/"><img src="/assets/logo.png" alt="{NAME}" width="109" height="60"></a>
<button class="navbtn" aria-label="Open menu" aria-expanded="false">&#9776;</button>
<nav class="nav" id="nav"><a href="/">Home</a>
<div class="dd"><a href="/services/" class="ddt">Services <small>&#9662;</small></a><div class="menu"><a href="/services/">All services</a>{sv}</div></div>
<a href="/guides/">Guides</a>
<div class="dd"><a href="/about/" class="ddt">About <small>&#9662;</small></a><div class="menu"><a href="/about/">Our story</a><a href="/about/founder/">Meet the founder</a><a href="/faq/">FAQs</a></div></div>
<a href="/contact/">Contact</a><a class="btn g sm" href="/contact/">Get a quote</a></nav></div></header><main id="main">'''
def footer():
    sv=''.join(f'<li><a href="/services/{s}/">{E(n)}</a></li>' for s,n,k,i,t in CATS)
    return f'''</main><footer class="ft"><div class="w fgrid"><div><b>{NAME}</b><p>{TAG}<br>Serving clients across Kenya since 2019.</p><p><a href="{wa('Hello JC Consultancy, I would like some help.')}" target="_blank" rel="noopener">WhatsApp {PHONE}</a><br><a href="tel:{TEL}">Call {PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><b>Services</b><ul>{sv}</ul></div><div><b>Company</b><ul><li><a href="/about/">About</a></li><li><a href="/about/founder/">Founder</a></li><li><a href="/guides/">Guides</a></li><li><a href="/faq/">FAQs</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><b>Legal</b><ul><li><a href="/privacy/">Privacy policy</a></li><li><a href="/terms/">Terms and disclaimer</a></li></ul></div></div>
<div class="w disc">Independent consultancy. Not affiliated with KRA, NCA, NTSA, BRS or eCitizen; we assist clients with their applications. Fees charged by government bodies are separate from our fees. Requirements and fees can change, so confirm current details with us or the relevant authority.<br>&copy; 2026 {NAME}. All rights reserved.</div></footer>
<a class="fab" href="{wa('Hello JC Consultancy, I would like some help.')}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">&#128172;</a><button class="top" aria-label="Back to top" hidden>&#8593;</button><script src="/assets/site.js" defer></script></body></html>'''
def write(path,content):
    fp=os.path.join(OUT,path.strip('/'),'index.html') if not path.endswith('.html') else os.path.join(OUT,path.strip('/'))
    os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'w',encoding='utf-8').write(content)
ORG={"@context":"https://schema.org","@type":"ProfessionalService","name":NAME,"url":URL,"telephone":TEL,"email":EMAIL,"areaServed":"Kenya","foundingDate":"2019-07","founder":{"@type":"Person","name":"Philip Ndung’u"},"slogan":TAG,"image":URL+"/assets/og.png"}
def crumbs(items):
    return '<nav class="bc" aria-label="Breadcrumb">'+' &rsaquo; '.join(f'<a href="{u}">{E(t)}</a>' if u else E(t) for t,u in items)+'</nav>'
def page(path,title,desc,body,jsonld=None):
    write(path,head(title,desc,path,jsonld)+header()+body+footer())
def cta(msg,label='Message us on WhatsApp'):
    return f'<a class="btn g" href="{wa(msg)}" target="_blank" rel="noopener">{label}</a><a class="btn o" href="tel:{TEL}">Call {PHONE}</a>'
def cband(msg,title='Not sure where to start?',sub='Tell us what you need and we will tell you what to prepare.'):
    return f'<section class="band"><div class="w"><h2>{title}</h2><p>{sub}</p>{cta(msg)}</div></section>'
def lst(items):
    out='<ul class="sl">'
    for x in items:
        n,_,h=x.partition('|'); out+='<li>'+(f'<a href="/guides/{h}/">{E(n)} &rarr;</a>' if h else E(n))+'</li>'
    return out+'</ul>'
def guide_card(p):
    return f'<a class="card gc" href="/guides/{p["id"]}/"><span class="tag">{E(p["tag"])}</span><h3>{E(p["title"])}</h3><p>{E(p["ex"])}</p><span class="more">Read the guide &rarr;</span></a>'
# ---------- HOME
service_home = [
    ("company-registry", "Company Registry", "Start with the right legal structure.", "Business names, companies and LLPs, plus changes to company records and official filings.", "01", "registry"),
    ("directors-shareholders", "Directors & Shareholders", "Keep your company records current.", "Director appointments, shareholder changes, share allocations and related filings.", "02", "people"),
    ("tax-compliance", "Tax & Compliance", "Stay on top of your obligations.", "Selected KRA services, tax compliance and AGPO application support.", "03", "tax"),
    ("nca", "NCA Services", "Move your construction business forward.", "Contractor registration, class upgrades, licence renewals and accreditation.", "04", "nca"),
    ("ntsa", "NTSA Services", "Get help with your motoring paperwork.", "Driving licences, logbooks, transfers and vehicle inspection bookings.", "05", "ntsa"),
]
service_panels = ''.join(
    f'''<a class="home-service hs-{kind}" href="/services/{slug}/">
      <span class="hs-index">{num} / 05</span>
      <div class="hs-copy"><h3>{E(name)}</h3><p class="hs-kicker">{E(kicker)}</p><p>{E(desc)}</p><span class="hs-link">Explore service <span aria-hidden="true">&rarr;</span></span></div>
      <div class="hs-art" aria-hidden="true"><span class="hs-art-orbit"></span><span class="hs-art-mark">{num}</span><span class="hs-art-caption">{E(name.upper())}</span></div>
    </a>'''
    for slug, name, kicker, desc, num, kind in service_home
)
home=f'''<section class="home-hero"><div class="w home-hero-grid">
  <div class="home-hero-copy"><p class="eyebrow">{TAG}</p><h1>Make your next business move <span>with confidence.</span></h1>
  <p class="home-lead">From registration to regulatory compliance, get clear guidance and practical support for doing business in Kenya.</p>
  <div class="home-actions">{cta('Hello JC Consultancy, I would like to discuss my business requirements.','Talk to our team')}<a class="home-text-link" href="/services/">Explore our services <span aria-hidden="true">&rarr;</span></a></div>
  <p class="home-trust">Practical guidance. Careful document checks. Support through the process.</p></div>
  <div class="hero-showcase" aria-label="Our approach to business compliance">
    <div class="showcase-top"><span class="showcase-dot"></span><span>YOUR BUSINESS CHECKLIST</span><span class="showcase-count">01—04</span></div>
    <div class="showcase-title">A clearer path<br>to getting it done.</div>
    <div class="showcase-list">
      <div><span class="showcase-no">01</span><span><b>Register</b><small>Choose and establish your business structure</small></span><span class="showcase-tick">&#10003;</span></div>
      <div><span class="showcase-no">02</span><span><b>Stay compliant</b><small>Understand your tax and filing obligations</small></span><span class="showcase-tick">&#10003;</span></div>
      <div><span class="showcase-no">03</span><span><b>Meet requirements</b><small>Navigate licences and regulatory processes</small></span><span class="showcase-tick">&#10003;</span></div>
      <div><span class="showcase-no">04</span><span><b>Move forward</b><small>Focus on running and growing your business</small></span><span class="showcase-tick">&#10003;</span></div>
    </div>
    <div class="showcase-foot"><span>JC CONSULTANCY SERVICES</span><span>COMPLIANCE MADE SIMPLE.</span></div>
  </div>
</div></section>
<section class="home-intro"><div class="w intro-grid"><p class="section-label">HOW WE HELP</p><div><h2>Less confusion.<br><span>More room to grow.</span></h2><p class="home-intro-text">Business requirements can feel complicated. We help you understand what is needed, prepare the right documents and navigate the process with greater confidence.</p></div></div></section>
<section class="home-services"><div class="w"><div class="section-heading"><div><p class="section-label">OUR SERVICES</p><h2>Support for the steps<br>that matter.</h2></div><p>Explore our service areas and find the support that fits your business or personal requirements.</p></div><div class="home-service-list">{service_panels}</div></div></section>
<section class="home-process"><div class="w"><div class="section-heading"><div><p class="section-label">A SIMPLE PROCESS</p><h2>Know what happens next.</h2></div><p>We keep the process straightforward, from your first enquiry to the next update.</p></div><div class="process-grid">
  <div class="process-item"><span>01</span><h3>Tell us what you need</h3><p>Share your requirements with us by WhatsApp, phone or email.</p></div>
  <div class="process-item"><span>02</span><h3>We review and guide you</h3><p>We explain the applicable requirements and what documents to prepare.</p></div>
  <div class="process-item"><span>03</span><h3>We help you move forward</h3><p>We assist with preparation and filing, and keep you informed.</p></div>
</div></div></section>
<section class="home-guides"><div class="w"><div class="section-heading"><div><p class="section-label">KNOWLEDGE & RESOURCES</p><h2>Clear answers.<br>Useful guidance.</h2></div><p>Explore practical guides to Kenyan business registration, licensing and compliance.</p></div><div class="grid g3 home-guide-grid">{''.join(guide_card(p) for p in POSTS[:3])}</div><a class="home-text-link guide-all" href="/guides/">Browse all guides <span aria-hidden="true">&rarr;</span></a></div></section>
<section class="home-cta"><div class="w home-cta-inner"><p class="section-label">LET'S GET STARTED</p><h2>What would you like<br>to get done?</h2><p>Tell us what you need. We'll help you understand the next steps.</p>{cta('Hello JC Consultancy, I would like help with my business requirements.','Start a conversation')}</div></section>'''
page('/',f'{NAME} | Business registration and compliance services in Kenya','Business and company registration, selected KRA services, NCA contractor registration and NTSA support in Kenya. JC Consultancy Services makes compliance simple.',home,[ORG])
# ---------- SERVICES
hub=''.join(f'<a class="card tile" href="/services/{s}/"><h3>{E(n)}</h3><p>{E(i)}</p><span class="more">{len([x for x in SMAP[n] if x[0]!="#"])} services &rarr;</span></a>' for s,n,k,i,t in CATS)
page('/services/',f'Services | {NAME}','Company registry, directors and shareholders, tax and compliance, NCA and NTSA services in Kenya.',f'<section class="pg"><div class="w">{crumbs([("Home","/"),("Services",None)])}<h1>Our services</h1><p class="lead2">Five service areas, one team. Choose a category to see everything we handle.</p><div class="grid g3">{hub}</div><p class="note">More services are on the way, so keep checking.</p></div></section>'+cband('Hello JC Consultancy, I would like to ask about your services.'))
work=[('Tell us','Share what you need on WhatsApp or by phone.'),('We review','We check your situation and tell you what to prepare.'),('We file','We prepare the forms and file for you.'),('You are updated','We keep you informed until it is done.')]
for slug,name,key,intro,tags in CATS:
    items=SMAP[name]
    if items[0].startswith('## '):
        groups=[];[groups.append([x[3:],[]]) if x.startswith('## ') else groups[-1][1].append(x) for x in items]
        lst_html=''.join(f'<details class="grp"{" open" if i==0 else ""}><summary>{E(g)} <span>{len(l)}</span></summary>{lst(l)}</details>' for i,(g,l) in enumerate(groups))
    else: lst_html=lst(items)
    rel=[p for p in POSTS if p['tag'] in tags]
    relh=f'<h2>Related guides</h2><div class="grid g3">{"".join(guide_card(p) for p in rel[:6])}</div>' if rel else ''
    wsteps=''.join(f'<div class="card"><span class="num sm">{i+1}</span><h3>{t}</h3><p>{x}</p></div>' for i,(t,x) in enumerate(work))
    body=f'''<section class="pg"><div class="w">{crumbs([("Home","/"),("Services","/services/"),(name,None)])}<h1>{E(name)}</h1><p class="lead2">{E(intro)}</p>{cta(f"{key}: I would like help with {name}.")}
<h2>What we offer</h2>{lst_html}<h2>How we work</h2><div class="grid">{wsteps}</div>{relh}</div></section>'''+cband(f'{key}: I would like help with {name}.')
    page(f'/services/{slug}/',f'{name} in Kenya | {NAME}',intro[:155],body,[{"@context":"https://schema.org","@type":"Service","name":name,"provider":{"@type":"ProfessionalService","name":NAME,"url":URL},"areaServed":"Kenya","description":intro}])
# ---------- GUIDES
tags=sorted({p['tag'] for p in POSTS})
chips='<button class="chip on" data-t="All">All</button>'+''.join(f'<button class="chip" data-t="{E(t)}">{E(t)}</button>' for t in tags)
cards=''.join(f'<div class="gcw" data-t="{E(p["tag"])}" data-s="{E((p["title"]+" "+p["ex"]).lower())}">{guide_card(p)}</div>' for p in POSTS)
page('/guides/',f'Guides | {NAME}','Plain-language guides on company registration, NCA, tax and NTSA services in Kenya, built from official documents.',f'<section class="pg"><div class="w">{crumbs([("Home","/"),("Guides",None)])}<h1>Guides</h1><p class="lead2">Plain-language guides built from official BRS and NCA documents.</p><input id="gs" class="inp" placeholder="Search guides..." aria-label="Search guides"><div class="chips" id="gchips">{chips}</div><div class="grid g3" id="gl">{cards}</div><p id="gnone" class="note" hidden>No guides match your search.</p></div></section>')
for p in POSTS:
    rel=[q for q in POSTS if q['tag']==p['tag'] and q['id']!=p['id']][:3]
    relh=f'<h2>Related guides</h2><div class="grid g3">{"".join(guide_card(q) for q in rel)}</div>' if rel else ''
    iso=d(p['date']).strftime('%Y-%m-%d')
    body=f'''<article class="w art">{crumbs([("Home","/"),("Guides","/guides/"),(p["title"],None)])}<span class="tag">{E(p["tag"])}</span><h1>{E(p["title"])}</h1><p class="meta">By Philip Ndung’u &middot; <time datetime="{iso}">{p["date"]}</time></p>{fixlinks(p["body"])}
<div class="cbox"><p><b>Need help with this?</b> We will tell you what to prepare and help you file.</p>{cta(f"Hello JC Consultancy, I read your guide: {p['title']}. I need help.")}</div>{relh}</article>'''
    page(f'/guides/{p["id"]}/',f'{p["title"]} | {NAME}',p['ex'][:158],body,[{"@context":"https://schema.org","@type":"Article","headline":p['title'],"datePublished":iso,"author":{"@type":"Person","name":"Philip Ndung’u"},"publisher":{"@type":"Organization","name":NAME},"description":p['ex']}])
# ---------- ABOUT, FOUNDER, FAQ, CONTACT, LEGAL
about=f'''<section class="pg"><div class="w">{crumbs([("Home","/"),("About",None)])}<h1>About {NAME}</h1><p class="lead2">Technology-minded professionals who make business compliance simple.</p><div class="two"><div>
<p>{NAME} was launched in July 2019 to help individuals and businesses in Kenya get their registrations, licences and compliance done properly, without the queues and confusion.</p>
<p>The firm is led by its founder, <a href="/about/founder/">Philip Ndung’u</a>, a Computer Science graduate of Makerere University, Kampala, with more than a decade of professional ICT experience across banking, SMEs, hospitality and health. That background shapes how we work: structured, detail-oriented and careful with your information.</p>
<p>Since 2019 we have served many clients, most often with company registry, NCA and NTSA services, as well as tax compliance and filings.</p>
<h2>How we work</h2><ul class="sl"><li>Clear guidance on exactly what to prepare</li><li>Applications checked against the requirements before they are filed</li><li>Your documents handled with care and confidentiality</li><li>Regular updates until the work is done</li></ul></div>
<aside><div class="card"><b class="big">2019</b><p>Launched in July, serving clients since.</p></div><div class="card"><b class="big">10+</b><p>Years of professional ICT experience in the founder’s career.</p></div><div class="card"><b class="big">3</b><p>Most requested services: company registry, NCA and NTSA.</p></div></aside></div></div></section>'''+cband('Hello JC Consultancy, I would like to work with you.','Work with us','Tell us what you need and we will tell you what to prepare.')
page('/about/',f'About us | {NAME}','The story behind JC Consultancy Services: launched in 2019 to make registrations, licences and compliance simple for Kenyan businesses.',about,[ORG])
founder=f'''<section class="pg"><div class="w art">{crumbs([("Home","/"),("About","/about/"),("Founder",None)])}<span class="tag">Meet the founder</span><h1>Philip Ndung’u</h1><p class="meta">Founder, {NAME}</p>
<p>Philip founded {NAME} in July 2019 to help individuals and businesses in Kenya get their registrations, licences and compliance done properly, without the queues and confusion.</p>
<p>He is a Computer Science graduate of Makerere University, Kampala, with more than a decade of professional experience in ICT, spanning banking, small and medium enterprises, hospitality and the health sector.</p>
<h2>Background</h2><ul class="sl"><li>Computer Science graduate, Makerere University, Kampala</li><li>More than ten years of professional ICT experience</li><li>Launched {NAME} in July 2019</li><li>Most requested work: company registry, NCA services and NTSA services</li></ul>
<div class="cbox"><p><b>Work with us.</b> Tell us what you need and we will guide you.</p>{cta('Hello Philip, I would like help with: ')}</div></div></section>'''
page('/about/founder/',f'Philip Ndung’u, Founder | {NAME}',f'Meet Philip Ndung’u, founder of {NAME}, a Computer Science graduate with more than a decade of professional ICT experience.',founder,[ORG])
FAQ=[('How do I get started?','Call, WhatsApp or email us with the service you need. We will tell you which documents to prepare.'),('Do you serve clients across Kenya?','Yes. We serve clients across Kenya, and most services can be handled remotely.'),('How long does a service take?','It depends on the service and the relevant authority. We give you an estimate when you contact us.'),('Are you part of the government?','No. We are an independent consultancy and assist clients with their own applications. We are not affiliated with KRA, NCA, NTSA, BRS or eCitizen.'),('Do I pay government fees to you?','Government fees are set by the relevant authority and are separate from our service fee. We send a clear quote before we start.'),('Is it safe to share my documents?','Share them only through direct channels such as a call, WhatsApp or email, never in public comments or posts.'),('Are your guides legal advice?','No. The guides are general information built from official documents, and requirements can change. Contact us to discuss your own case.')]
fq=''.join(f'<details class="grp"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in FAQ)
page('/faq/',f'FAQs | {NAME}','Answers to common questions about working with JC Consultancy Services.',f'<section class="pg"><div class="w art">{crumbs([("Home","/"),("FAQs",None)])}<h1>Frequently asked questions</h1>{fq}</div></section>'+cband('Hello JC Consultancy, I have a question.','Still have a question?','Message us and we will reply.'),[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}])
opts=''.join(f'<option value="{E(k.lower())}">{E(n)}</option>' for s,n,k,i,t in CATS)+'<option value="other">Other / not sure</option>'
contact=f'''<section class="pg"><div class="w">{crumbs([("Home","/"),("Contact",None)])}<h1>Contact us</h1><p class="lead2">Tell us what you need. It opens a WhatsApp chat with your details ready to send, or you can send the same message by email.</p>
<div class="two"><form id="qf" class="qf" onsubmit="return false"><label>Your name<input id="qn" class="inp" autocomplete="name"></label><label>Service needed<select id="qs" class="inp">{opts}</select></label><label>County or town<input id="qc" class="inp"></label><label>Is your business already registered?<select id="qr" class="inp"><option>Yes</option><option>No</option><option>Not sure</option></select></label><label>Anything else we should know?<textarea id="qm" class="inp" rows="3"></textarea></label>
<a id="qwa" class="btn g" href="{wa('Hello JC Consultancy, I need help.')}" target="_blank" rel="noopener">Send on WhatsApp</a><a id="qem" class="btn n" href="mailto:{EMAIL}">Send by email</a></form>
<aside><div class="card"><h3>Reach us directly</h3><p><a href="tel:{TEL}">Call {PHONE}</a><br><a href="{wa('Hello JC Consultancy, I would like some help.')}" target="_blank" rel="noopener">WhatsApp {PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>We serve clients across Kenya, mostly remotely.</p></div></aside></div></div></section>'''
page('/contact/',f'Contact and quotes | {NAME}','Request a quote or ask a question: WhatsApp, call or email JC Consultancy Services.',contact,[ORG])
priv=f'''<section class="pg"><div class="w art">{crumbs([("Home","/"),("Privacy policy",None)])}<h1>Privacy policy</h1><p class="meta">Last updated: 27 December 2026</p>
<p>{NAME} respects your privacy. This policy explains what information we handle and why. It is a general statement and should be reviewed by a qualified professional before you rely on it.</p>
<h2>Information we receive</h2><p>We only receive the information you choose to send us by WhatsApp, phone, email or the contact form on this site, such as your name, contact details and the documents needed for your service. This website's form does not store your details: it prepares a message that you send yourself.</p>
<h2>How we use it</h2><p>We use your information to respond to your enquiry, prepare and file the applications you ask us to handle, and keep you updated. We do not sell your information.</p>
<h2>Sharing</h2><p>We share your information only with the authorities or systems needed to complete the service you requested, or where the law requires.</p>
<h2>Keeping it safe</h2><p>Please share documents only through direct channels such as WhatsApp, email or a call, never in public comments. We keep client documents only for as long as needed to deliver the service and meet our obligations.</p>
<h2>Your rights</h2><p>Under Kenya’s Data Protection Act, 2019, you may ask to see, correct or delete the personal data we hold about you, or object to its use for marketing. Contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>'''
page('/privacy/',f'Privacy policy | {NAME}','How JC Consultancy Services handles your information.',priv)
terms=f'''<section class="pg"><div class="w art">{crumbs([("Home","/"),("Terms and disclaimer",None)])}<h1>Terms and disclaimer</h1><p class="meta">Last updated: 27 December 2026</p>
<p>This is a general statement and should be reviewed by a qualified professional before you rely on it.</p>
<h2>Who we are</h2><p>{NAME} is an independent consultancy. We are not affiliated with, endorsed by, or acting for KRA, NCA, NTSA, BRS, eCitizen or any other government body. We assist clients with their own applications.</p>
<h2>Information on this site</h2><p>The guides and service descriptions are general information built from official documents. They are not legal, tax or professional advice. Requirements, forms and fees change, so confirm current details with us or the relevant authority.</p>
<h2>Fees</h2><p>Fees charged by government bodies are set by them and are separate from our service fee. We give you a clear quote before we start work. Fees shown on this site are quoted from the source named on the page and may have changed.</p>
<h2>No guarantee of outcome</h2><p>Approvals, registrations, licences, certificates and upgrades are decided by the relevant authority. We do not guarantee any outcome or processing time.</p></div></section>'''
page('/terms/',f'Terms and disclaimer | {NAME}','Terms and disclaimer for JC Consultancy Services.',terms)
write('/404.html',head('Page not found | '+NAME,'Page not found','/404.html')+header()+'<section class="pg"><div class="w"><h1>Page not found</h1><p class="lead2">That page does not exist or has moved.</p><a class="btn g" href="/">Go to the home page</a> <a class="btn n" href="/services/">See our services</a></div></section>'+footer())
# ---------- ASSETS
A=os.path.join(OUT,'assets'); os.makedirs(A,exist_ok=True)
open(os.path.join(A,'style.css'),'w').write(CSS); open(os.path.join(A,'site.js'),'w').write(JS)
logo=Image.open(os.path.join(HERE,'assets_src','JC-logo.jpeg')).convert('RGB')
lg=logo.crop((90,40,960,520)); lg.resize((300,int(lg.height*300/lg.width)),Image.LANCZOS).save(os.path.join(A,'logo.png'))
mono=logo.crop((100,50,430,520)); sq=Image.new('RGB',(512,512),'white'); m=mono.resize((int(mono.width*420/mono.height),420),Image.LANCZOS); sq.paste(m,((512-m.width)//2,46)); 
sq.resize((192,192),Image.LANCZOS).save(os.path.join(A,'favicon.png')); sq.resize((180,180),Image.LANCZOS).save(os.path.join(A,'apple-touch-icon.png')); sq.resize((48,48),Image.LANCZOS).save(os.path.join(OUT,'favicon.ico'),sizes=[(48,48),(32,32),(16,16)])
og=Image.new('RGB',(1200,630),(255,255,255)); L=lg.resize((760,int(lg.height*760/lg.width)),Image.LANCZOS); og.paste(L,(220,90))
from PIL import ImageDraw, ImageFont
dr=ImageDraw.Draw(og); F=ImageFont.truetype(os.path.join(HERE,'assets_src','Poppins-Bold.ttf'),46); dr.rectangle([0,540,1200,630],fill=(43,38,104)); dr.text((600,585),TAG,font=F,fill=(255,255,255),anchor='mm'); og.save(os.path.join(A,'og.png'))
# sitemap/robots
urls=[]
for root,_,fs in os.walk(OUT):
    for f in fs:
        if f=='index.html':
            rel=os.path.relpath(root,OUT); urls.append('/' if rel=='.' else '/'+rel+'/')
sm='<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}{u}</loc><lastmod>2026-12-27</lastmod></url>' for u in sorted(urls))+'</urlset>'
open(os.path.join(OUT,'sitemap.xml'),'w').write(sm)
open(os.path.join(OUT,'_headers'),'w').write('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: SAMEORIGIN\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n\n/assets/*\n  Cache-Control: public, max-age=2592000\n')
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
print('pages:',len(urls),'domain:',DOMAIN)
