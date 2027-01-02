#!/usr/bin/env python3
"""JC Consultancy Services: static site generator. Edit content.json, then run: python3 build_site.py"""
import json, os, re, shutil, html, datetime, urllib.parse
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,'site')
DOMAIN=os.environ.get('JC_DOMAIN','jcconsultancy.co.ke')
URL='https://'+DOMAIN
PHONE='0735 849 506'; TEL='+254727264621'; CALL_PHONE='0727 264 621'; WA='254735849506'; EMAIL=os.environ.get('JC_EMAIL','jconsultantsservices@gmail.com')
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
POSTS=[p for p in C['P'] if p['id']!='cctv-cabling']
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
NAVI=[('/tools/nca-class-checker/','NCA class checker'),('/tools/compare-nca-classes/','Compare NCA classes'),('/services/nca/','NCA services')]
def header():
    sv=''.join(f'<a href="/services/{s}/">{E(n)}</a>' for s,n,k,i,t in CATS)
    nt=''.join(f'<a href="{u}">{E(t)}</a>' for u,t in NAVI)
    return f'''<a class="skip" href="#main">Skip to content</a><header class="hd"><div class="hdin"><a class="brand" href="/"><img src="/assets/logo.png" alt="{NAME}" width="80" height="44"></a>
<nav class="nav" id="nav"><a href="/">Home</a>
<div class="dd"><a href="/services/" class="ddt">Services <small>&#9662;</small></a><div class="menu"><a href="/services/">All services</a>{sv}</div></div>
<div class="dd"><a href="/tools/compare-nca-classes/" class="ddt">NCA tools <small>&#9662;</small></a><div class="menu">{nt}</div></div>
<a href="/guides/">Guides</a>
<div class="dd"><a href="/about/" class="ddt">About <small>&#9662;</small></a><div class="menu"><a href="/about/">Our story</a><a href="/about/founder/">Meet the founder</a></div></div>
<a href="/faq/">FAQs</a><a href="/contact/">Contact</a><a class="btn g mq" href="/contact/">Get a quote</a></nav>
<a class="btn g sm hq" href="/contact/">Get a quote</a><button class="navbtn" aria-label="Open menu" aria-expanded="false">&#9776;</button></div></header><main id="main">'''
POP=[p for p in POSTS if p['id'] in ('register-company','nca-upgrade','agpo-explained','company-registry-documents','nca-license-renewal','kra-pin-etims')]
def footer():
    sv=''.join(f'<li><a href="/services/{s}/">{E(n)}</a></li>' for s,n,k,i,t in CATS)
    nt=''.join(f'<li><a href="{u}">{E(t)}</a></li>' for u,t in NAVI[:2])
    gd=''.join(f'<li><a href="/guides/{p["id"]}/">{E(p["title"].split(":")[0])}</a></li>' for p in POP)
    return f'''</main><footer class="ft"><div class="w"><p class="fn">{NAME} is an independent consultancy and is not affiliated with KRA, NCA, NTSA, BRS or eCitizen; we assist clients with their applications. Fees charged by government bodies are set by them and are separate from our service fee. Guides and tools are general information built from official documents and are not legal advice. Requirements, categories and fees can change, so confirm current details with us or the relevant authority. The class checker gives an estimate only: NCA alone decides your category.</p>
<div class="fdir"><div><b>Services</b><ul>{sv}</ul></div><div><b>NCA tools</b><ul>{nt}<li><a href="/services/nca/">NCA services</a></li></ul></div><div><b>Popular guides</b><ul>{gd}<li><a href="/guides/">All guides</a></li></ul></div><div><b>Company</b><ul><li><a href="/about/">About</a></li><li><a href="/about/founder/">Founder</a></li><li><a href="/faq/">FAQs</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><b>Contact us</b><ul><li><a href="{wa('Hello JC Consultancy, I would like some help.')}" target="_blank" rel="noopener">WhatsApp +{WA}</a></li><li><a href="tel:{TEL}">Call: +{TEL.lstrip('+')}</a></li><li><a href="mailto:{EMAIL}">Email</a>: <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div></div>
<div class="fbot"><span>&copy; 2026 {NAME}. All rights reserved. {TAG}</span><span><a href="/privacy/">Privacy policy</a><a href="/terms/">Terms and disclaimer</a><a href="/sitemap.xml">Site map</a><a href="/">Kenya</a></span></div></div></footer>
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
    return f'<a class="btn g" href="{wa(msg)}" target="_blank" rel="noopener">{label}</a><a class="btn o" href="tel:{TEL}">Call {CALL_PHONE}</a>'
def cband(msg,title='Not sure where to start?',sub='Tell us what you need and we will tell you what to prepare.',email=False):
    actions=cta(msg)+(f'<a class="btn o" href="mailto:{EMAIL}">Send us an email</a>' if email else '')
    return f'<section class="band"><div class="w"><h2>{title}</h2><p>{sub}</p>{actions}</div></section>'
def lst(items):
    out='<ul class="sl">'
    for x in items:
        n,_,h=x.partition('|'); out+='<li>'+(f'<a href="/guides/{h}/">{E(n)} &rarr;</a>' if h else E(n))+'</li>'
    return out+'</ul>'
def guide_card(p):
    return f'<a class="card gc" href="/guides/{p["id"]}/"><span class="tag">{E(p["tag"])}</span><h3>{E(p["title"])}</h3><p>{E(p["ex"])}</p><span class="more">Read the guide &rarr;</span></a>'
# ---------- NCA DATA (from NCA documents) + HOME
M=1000000
CL=[("NCA 8",0,9,"below 10","not stated on NCA’s form",10*M,5*M,20*M,5000,2500),
("NCA 7",10,20,"10 to 20","trade test",20*M,10*M,50*M,10000,5000),
("NCA 6",21,35,"21 to 35","certificate in a construction-related field",50*M,20*M,100*M,15000,10000),
("NCA 5",36,45,"36 to 45","diploma in a construction-related field",100*M,50*M,200*M,20000,12000),
("NCA 4",46,55,"46 to 55","higher diploma in a construction-related field",200*M,100*M,300*M,25000,15000),
("NCA 3",56,65,"56 to 65","higher diploma in a construction-related field",300*M,150*M,500*M,50000,20000),
("NCA 2",66,80,"66 to 80","bachelor’s degree in a construction-related field",500*M,250*M,750*M,75000,25000),
("NCA 1",81,100,"81 to 100","bachelor’s degree in a construction-related field",None,None,None,100000,30000)]
NCAJS={"cl":[{"n":c[0],"lo":c[1],"hi":c[2],"m":c[3],"q":c[4],"lim":{"b":c[5],"s":c[6],"r":c[7]}} for c in CL]}
def kes(v): return 'No limit' if v is None else ('KES %d million'%(v//M))
rungs=''.join(f'<div class="rung" style="height:{70+i*17}px;background:{col}">{c[0]}<small>{"No limit" if c[5] is None else "%dM"%(c[5]//M)}</small></div>' for i,(c,col) in enumerate(zip(CL,['#00a4b5','#00ac96','#3cb46e','#8dc63f','#c8c828','#f7be1e','#f7941d','#eb6428'])))
def panel(h,sub,links,visual='',alt=False,extra=''):
    return f'<section class="pnl{" alt" if alt else ""}"><div class="w"><h2>{h}</h2><p class="ps">{sub}</p><div class="pl">{links}</div>{visual}</div></section>'
def pair(slug,msg,more=None):
    return f'<a class="btn g" href="{wa(msg)}" target="_blank" rel="noopener">Message us</a><a class="lnk" href="{more or "/services/"+slug+"/"}">Learn more &rsaquo;</a>'
chips=lambda xs:'<div class="chs">'+''.join(f'<span>{E(x)}</span>' for x in xs)+'</div>'
hero=f'''<section class="pnl hero"><div class="w"><h1>Tender-ready, step by step.</h1><p class="ps">Register. Comply. Qualify. Bid.</p><div class="pl"><a class="btn g" href="{wa('Hello JC Consultancy, I would like help getting tender-ready.')}" target="_blank" rel="noopener">Message us</a><a class="lnk" href="/services/">Explore services &rsaquo;</a></div>
<div class="path"><a href="/services/company-registry/"><b>1</b>Register</a><a href="/services/tax-compliance/"><b>2</b>Comply</a><a href="/services/nca/"><b>3</b>Qualify</a><a href="/guides/agpo-explained/"><b>4</b>Bid</a></div></div></section>'''
nca_p=panel('Know your NCA class.','Eight categories. One ladder. See where you stand.',f'<a class="btn g" href="/tools/nca-class-checker/">Check your class</a><a class="lnk" href="/tools/compare-nca-classes/">Compare classes &rsaquo;</a>',f'<div class="ladder">{rungs}</div>')
reg_p=panel('Registered. Properly.','Companies, LLPs, business names, returns and conversions.',pair('company-registry','COMPANY: I would like help with Company Registry.'),chips(['Private company','LLP','Business name','CBO','Annual returns','Beneficial ownership','Conversions','Liquidation']),alt=True)
t_tax=panel('Tax &amp; Compliance','KRA PIN, eTIMS and returns, done right.',pair('tax-compliance','TAX: I would like help with Tax and Compliance.'),chips(['KRA PIN','eTIMS','Individual returns','Company returns','VAT returns']))
t_agpo=panel('AGPO. Reserved for you.','Youth, women and persons with disabilities.',f'<a class="lnk" href="/guides/agpo-youth/">Youth &rsaquo;</a><a class="lnk" href="/guides/agpo-women/">Women &rsaquo;</a><a class="lnk" href="/guides/agpo-pwd/">PWD &rsaquo;</a>',chips(['30% of public buying','Original scans','Tax compliant']))
t_dir=panel('Directors &amp; Shareholders','Changes, shares and exits, filed correctly.',pair('directors-shareholders','DIRECTORS: I would like help with Directors and Shareholders.'),chips(['Add a director','Share allocation','Share reallocation','Director exit']))
t_ntsa=panel('NTSA Services','Licences, logbooks and inspections.',pair('ntsa','NTSA: I would like help with NTSA services.'),chips(['Driving licence','eLogbook','Transfers','Duplicate logbook','Inspection']))
gallery=f'<section class="pnl alt"><div class="w"><h2>Guides</h2><p class="ps">Plain-language guides built from official documents.</p><div class="car" id="gcar">{"".join(guide_card(p) for p in POSTS[:10])}</div><div class="cctl" data-for="gcar"><button class="cb" data-d="-1" aria-label="Previous">&lsaquo;</button><button class="cb" data-d="1" aria-label="Next">&rsaquo;</button></div><p style="margin:16px 0 0"><a class="lnk" href="/guides/">See all guides &rsaquo;</a></p></div></section>'
facts='<section class="pnl"><div class="w"><div class="facts"><div><b>Founder-led</b><span>Philip Ndung’u, with over a decade in ICT</span></div><div><b>Since 2019</b><span>Serving clients across Kenya</span></div><div><b>Official sources</b><span>Guides cite BRS and NCA documents</span></div><div><b>Checked before filing</b><span>We review every document first</span></div></div></div></section>'
home=f'<div class="promo">Not sure which NCA class fits your business?<a href="/tools/nca-class-checker/">Try the class checker &rsaquo;</a></div>'+hero+nca_p+reg_p+f'<div class="two-up">{t_tax}{t_agpo}</div><div class="two-up">{t_dir}{t_ntsa}</div>'+gallery+facts+cband('Hello JC Consultancy, I would like to get started.','Ready to start?','Message us and we will tell you what to prepare.',email=True)
page('/',f'{NAME} | Company registry, tax, NCA and NTSA services in Kenya','Company registration, KRA and tax compliance, NCA contractor services, AGPO support and NTSA services across Kenya. Compliance made simple.',home,[ORG])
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
    sub=f'<div class="sub"><div class="subin"><b>{E(name)}</b><nav><a href="#overview">Overview</a><a href="#offer">What we offer</a><a href="#how">How we work</a>'+('<a href="#guides">Guides</a>' if rel else '')+f'</nav><a class="btn g sm" href="{wa(f"{key}: I would like help with {name}.")}" target="_blank" rel="noopener">Message us</a></div></div>'
    relh=relh.replace('<h2>','<h2 id="guides">',1) if rel else ''
    service_email=f'<a class="btn n" href="mailto:{EMAIL}">Email us</a>' if slug=='company-registry' else ''
    body=sub+f'''<section class="pg" id="overview"><div class="w">{crumbs([("Home","/"),("Services","/services/"),(name,None)])}<h1>{E(name)}</h1><p class="lead2">{E(intro)}</p>{cta(f"{key}: I would like help with {name}.")}{service_email}
<h2 id="offer">What we offer</h2>{lst_html}<h2 id="how">How we work</h2><div class="grid">{wsteps}</div>{relh}</div></section>'''+cband(f'{key}: I would like help with {name}.',email=(slug=='company-registry'))
    page(f'/services/{slug}/',f'{name} in Kenya | {NAME}',intro[:155],body,[{"@context":"https://schema.org","@type":"Service","name":name,"provider":{"@type":"ProfessionalService","name":NAME,"url":URL},"areaServed":"Kenya","description":intro}])
# ---------- GUIDES
tags=sorted({p['tag'] for p in POSTS})
chips='<button class="chip on" data-t="All">All</button>'+''.join(f'<button class="chip" data-t="{E(t)}">{E(t)}</button>' for t in tags)
cards=''.join(f'<div class="gcw" data-t="{E(p["tag"])}" data-s="{E((p["title"]+" "+p["ex"]).lower())}">{guide_card(p)}</div>' for p in POSTS)
page('/guides/',f'Guides | {NAME}','Plain-language guides on company registration, NCA, tax and NTSA services in Kenya, built from official documents.',f'<section class="pg"><div class="w">{crumbs([("Home","/"),("Guides",None)])}<h1>Guides</h1><p class="lead2">Plain-language guides built from official BRS and NCA documents.</p><input id="gs" class="inp" placeholder="Search guides..." aria-label="Search guides"><div class="chips" id="gchips">{chips}</div><div class="guide-marquee"><div class="guide-track" id="gl"><div class="guide-group">{cards}</div></div></div><p id="gnone" class="note" hidden>No guides match your search.</p></div></section>')
for p in POSTS:
    rel=[q for q in POSTS if q['tag']==p['tag'] and q['id']!=p['id']][:3]
    relh=f'<h2>Related guides</h2><div class="grid g3">{"".join(guide_card(q) for q in rel)}</div>' if rel else ''
    iso=d(p['date']).strftime('%Y-%m-%d')
    body=f'''<article class="w art">{crumbs([("Home","/"),("Guides","/guides/"),(p["title"],None)])}<span class="tag">{E(p["tag"])}</span><h1>{E(p["title"])}</h1><p class="meta">By Philip Ndung’u &middot; <time datetime="{iso}">{p["date"]}</time></p>{fixlinks(p["body"])}
<div class="cbox"><p><b>Need help with this?</b> We will tell you what to prepare and help you file.</p>{cta(f"Hello JC Consultancy, I read your guide: {p['title']}. I need help.")}<a class="btn o" href="mailto:{EMAIL}">Send us an email</a></div>{relh}</article>'''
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
<a id="qwa" class="btn g" href="{wa('Hello JC Consultancy, I need help.')}" target="_blank" rel="noopener">Send on WhatsApp</a><a id="qem" class="btn n" href="mailto:{EMAIL}">Send by email</a><a id="qcall" class="btn o" href="tel:{TEL}">Call Us</a></form>
<aside><div class="card"><h3>Reach us directly</h3><div class="direct-links">
<a class="direct-link whatsapp-link" href="{wa('Hello JC Consultancy, I would like some help.')}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-4.6A8.5 8.5 0 1 1 20.5 11.5Z"/><path d="M8.5 8.2c.5 3 2.3 4.8 5.3 5.8l1.2-1.3 2 1c-.2 1.4-1.1 2.1-2.5 2-3.8-.5-7.3-4-7.8-7.8-.1-1.4.6-2.3 2-2.5l1 2Z"/></svg><span><b>Send on WhatsApp:</b> {PHONE}</span></a>
<a class="direct-link" href="mailto:{EMAIL}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 7 9-7"/></svg><span><b>Send by email:</b> {EMAIL}</span></a>
<a class="direct-link" href="tel:{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3H4a1 1 0 0 0-1 1c0 9.4 7.6 17 17 17a1 1 0 0 0 1-1v-3l-5-2-2 2a14 14 0 0 1-8-8l2-2-2-5Z"/></svg><span><b>Call Us:</b> {CALL_PHONE}</span></a>
</div><p>We serve clients across Kenya, mostly remotely.</p></div></aside></div></div></section>'''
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
# ---------- NCA TOOLS
mk=[("Staff qualifications",34),("Financial status",30),("Firm’s experience",16),("Equipment owned",15),("Office and service facilities",3),("Branch offices",2)]
mkh=''.join(f'<label>{E(n)} (max {m})<input class="inp mk" data-max="{m}" inputmode="numeric" placeholder="0 to {m}"></label>' for n,m in mk)
checker=f'''<section class="pg"><div class="w art">{crumbs([("Home","/"),("NCA tools",None),("Class checker",None)])}<h1>NCA class checker</h1><p class="lead2">Two quick estimates, built from NCA’s published value limits and scoring. They help you plan; NCA alone decides your category.</p>
<div class="tool" id="t1"><h2>What class does my project need?</h2><label>Type of work<select id="wt" class="inp"><option value="b">Building works</option><option value="s">Specialist contractors (electrical, mechanical)</option><option value="r">Roads, water and other civil works</option></select></label><label>Contract value (KES)<input id="pv" class="inp" inputmode="numeric" placeholder="e.g. 45000000"></label><div class="res" id="o1"></div></div>
<div class="tool" id="t2"><h2>What class do my marks point to?</h2><p>NCA scores a firm out of 100 marks across six areas. Enter your own estimate for each area, and see which category the total falls in.</p><div class="row2">{mkh}</div><div class="res" id="o2"></div></div>
<p class="note">These are estimates only. NCA’s detailed marking and its mandatory requirements decide the result, and its criteria can change. We can review your position and tell you where you stand.</p>
<div class="cbox"><p><b>Want a proper assessment?</b> We will check your firm against NCA’s criteria and tell you what to improve.</p>{cta("UPGRADE: I would like an NCA class assessment.")}</div>
<p><a class="lnk" href="/guides/nca-upgrade/">Read the NCA class upgrade guide &rsaquo;</a></p></div></section><script>window.NCA={json.dumps(NCAJS)};</script>'''
page('/tools/nca-class-checker/',f'NCA class checker | {NAME}','Estimate which NCA contractor category a project needs, and which category your marks point to, using NCA’s published value limits and scoring.',checker)
rows=''.join(f"<tr><td>{c[0]}</td><td>{c[3]}</td><td>{E(c[4][0].upper()+c[4][1:])}</td><td>{kes(c[5])}</td><td>{kes(c[6])}</td><td>{kes(c[7])}</td><td>{c[8]:,}</td><td>{c[9]:,}</td></tr>" for c in reversed(CL))
comp=f'''<section class="pg"><div class="w">{crumbs([("Home","/"),("NCA tools",None),("Compare classes",None)])}<h1>Compare NCA classes</h1><p class="lead2">All eight contractor categories side by side: the marks NCA expects, the director qualification, the value limit for each type of work, and NCA’s published fees.</p>
<div class="tw"><table><thead><tr><th>Class</th><th>Marks</th><th>Director qualification</th><th>Building</th><th>Specialist</th><th>Roads and civil</th><th>Registration fee (KES)</th><th>Annual licence (KES)</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Sources: NCA Contractor Application Form, Upgrade/Downgrade page and Schedule of Fees (fees checked 21 December 2026). Value limits are per contract. These are NCA’s fees, not our service fees, and they can change, so confirm with NCA before you pay. The qualification shown is for at least one director.</p>
<div class="cbox"><p><b>Not sure which class fits you?</b> Try the checker, or message us.</p><a class="btn g" href="/tools/nca-class-checker/">Open the class checker</a>{cta("NCA: I would like advice on my NCA class.","Message us")}</div>
<p><a class="lnk" href="/guides/nca-upgrade/">Read the class upgrade guide &rsaquo;</a> &nbsp; <a class="lnk" href="/guides/nca-license-renewal/">NCA licence renewal and fees &rsaquo;</a></p></div></section>'''
page('/tools/compare-nca-classes/',f'Compare NCA classes | {NAME}','Compare all eight NCA contractor categories: marks, director qualification, value limits and published fees.',comp)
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
open(os.path.join(OUT,'_headers'),'w').write('/*\n  Cache-Control: no-cache, must-revalidate\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: SAMEORIGIN\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n')
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
print('pages:',len(urls),'domain:',DOMAIN)
