"""Build with python3 build.py [--production]."""
from pathlib import Path
from urllib.parse import urlsplit
import sys, json
base=sys.argv[1].rstrip('/') if len(sys.argv)>1 else ''
if base=='--production': base='https://ahmmedmohammed.ca'
if base and (urlsplit(base).scheme!='https' or not urlsplit(base).hostname or urlsplit(base).path or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-.:/' for c in base)):
    raise SystemExit('Expected a lowercase HTTPS origin')
out=Path(__file__).parent/'public'
out.mkdir(exist_ok=True)
name='Ahmmed Mohammed'
github='https://github.com/A7mmed1'
role='Senior Cloud Infrastructure Engineer'
projects=[
('aws-disaster-recovery','Multi-region disaster recovery','AWS · Route 53 · GitHub Actions','I built a recovery process from scratch for moving MQTT traffic and replaying data across AWS regions.',
'Moving traffic and recovering data are two separate decisions. A DNS change determines where new connections go. It says nothing about which historical records the destination still needs.',
'I built separate GitHub Actions workflows for DNS switching and S3 data synchronization. I used environment-specific AWS roles with OIDC and added a manual confirmation before switching traffic.',
'Separating the workflows lets an operator repeat a data transfer without changing the destination for live traffic. It also makes each decision visible in the workflow history.'),
('eks-upgrades','Kubernetes upgrades on Amazon EKS','Kubernetes · Terraform · EKS','I staged cluster upgrades around live workloads, including databases with storage tied to a single availability zone.',
'A replacement node can be healthy and still be unusable for a database if its volume lives in a different availability zone. Cluster-wide capacity alone was a poor readiness check.',
'I mapped volume placement to node groups and split add-on changes into batches. After each batch, I checked the storage drivers, pod identity agent, metrics, DNS updates and application health before moving on.',
'In one development rollout, all five updated add-ons reached active status. I also verified that a workload retained its volume and that critical APIs and ingress gateways were healthy.'),
('platform-load-testing','Platform load testing','Performance · Kubernetes · MongoDB','I increased tenant load in controlled steps to study how the platform behaved as demand grew.',
'When traffic and replica counts both change during a test, it is hard to tell which change explains a difference in response time.',
'I increased the test environment from 9 to 12, then 15 and 18 tenants. I held the service replica count fixed and disabled event-driven scaling for that test.',
'The final stage doubled the starting tenant count. That describes the test size. To claim a throughput gain, I would also need comparable latency, error rate and throughput measurements at each stage.')]
css="""
*{box-sizing:border-box}html{color-scheme:dark;background:#090f1b;color:#f1f5ff;font:17px Arial,sans-serif}body{margin:auto;width:min(1160px,89%)}a{color:inherit;text-decoration:none}header,nav,footer,.buttons,.row,.label{display:flex;align-items:center;gap:26px}header,footer,.row{justify-content:space-between}header{height:88px;border-bottom:1px solid #26354d}nav{font-size:15px;font-weight:600;gap:36px}.brand{font:bold 27px Arial;letter-spacing:-2px}b,.label,a:hover,.row:hover h3{color:#7baaff}main>section{padding:62px 0;border-top:1px solid #26354d}.hero{display:grid;grid-template-columns:55% 45%;align-items:center;padding:74px 0 82px}.label,small{font:600 12px monospace;letter-spacing:1.4px;text-transform:uppercase}.label{gap:10px}.label:before{content:'';width:25px;height:2px;background:currentColor}h1,h2,h3{margin:0;letter-spacing:-.05em}h1{font-size:clamp(54px,7.55vw,100px);line-height:.96;margin:23px 0 24px;letter-spacing:-.072em}h2{font-size:42px;margin:12px 0 30px}h3{font-size:25px;letter-spacing:-.035em}.role{font-size:clamp(20px,2.1vw,29px)}p{color:#b1c0d7;line-height:1.65;max-width:53ch}.buttons{margin-top:30px;gap:14px}.buttons a,nav a:last-child{padding:15px 21px;border:1px solid #486184;border-radius:8px;font:bold 15px Arial}.buttons a:first-child{background:#2356db;color:white;border-color:#497ffe}.buttons a:hover{box-shadow:0 4px 16px #368cff50}nav a:last-child{padding:10px 16px}.art{background:radial-gradient(ellipse,#19499256,transparent 70%);width:108%;margin-left:-4%}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.card{padding:25px;background:#101b2d;border:1px solid #273953;border-radius:14px}.card:hover{border-color:#7baaff}.icon{width:48px;background:#172f54;padding:10px;border-radius:10px;color:#7baaff}.card h3{margin:24px 0 12px}.card p{font-size:16px}.row{font-size:25px}small{color:#92baff;letter-spacing:.3px;font-size:11px}.job{display:grid;grid-template-columns:30% auto;border-top:1px solid #273953;padding:26px 0}article{max-width:730px;margin:70px auto}article h1{font-size:clamp(40px,6vw,74px)}article h3{margin-top:36px}article p{font-size:19px;max-width:none}footer{padding:32px 0;border-top:1px solid #273953;font-size:14px}
@media(max-width:850px){.hero{grid-template-columns:1fr;padding:50px 0 20px}.art{width:90%;max-width:440px;margin:20px auto 0}.cards,.job{grid-template-columns:1fr}.job{gap:14px}nav{gap:14px;font-size:13px}nav a:last-child{padding:8px;font-size:13px}header{height:70px;gap:8px}h1{font-size:14.7vw}h2{font-size:34px}.buttons a{padding:14px}.brand{font-size:22px}.label{font-size:11px}}
"""
# Isometric rack, with sockets, link lights and circuit traces.
art="""<svg class="art" viewBox="0 0 560 490" aria-hidden="true" fill="none" stroke="#74b6ff" stroke-width="1.8" stroke-linejoin="round">
<defs><pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="1" fill="#304469" stroke="none"/></pattern>
<linearGradient id="lid" x2="1" y2="1"><stop stop-color="#11223e"/><stop offset="1" stop-color="#1b4386"/></linearGradient></defs>
<rect width="560" height="490" fill="url(#dots)" stroke="none"/>
<path fill="#0c1c37" stroke="none" d="M90 365l190-97 190 97-190 101z"/>
<path d="M150 287L32 348v40m380-120 107 55v62M157 190 53 137V85m349 90 99-51V70M280 420v51M97 262l-65-33m420 5 81-42" stroke-dasharray="5 5"/>
"""
for x,y in [(32,388),(519,385),(53,85),(501,70),(280,471),(32,229),(533,192)]:
    art+=f'<circle cx="{x}" cy="{y}" r="6" fill="white"/><circle cx="{x}" cy="{y}" r="2" fill="#7baaff"/>'
for y in (314,222,130):
    art+=f'<g transform="translate(280 {y})"><path fill="#173768" d="M-182 0v42L0 136V94Z"/><path fill="#1b58d7" d="M182 0v42L0 136V94Z"/><path fill="url(#lid)" d="M-182 0 0-94 182 0 0 94Z"/><path d="M-160 0 0-82 160 0 0 82Z" stroke="#4984d4"/>'
    art+='<g transform="matrix(1 .516 0 1 -165 21)"><rect width="100" height="9" rx="4" fill="#081830"/>'
    for x in (120,135,150): art+=f'<circle cx="{x}" cy="5" r="4" fill="white"/>'
    art+='</g><g transform="matrix(1 -.516 0 1 25 94)" stroke="#95d8ff" stroke-width="3">'
    for x in range(0,140,7):art+=f'<path d="M{x} 0v18"/>'
    art+='</g></g>'
art+='''<g transform="translate(280 130) scale(1 .65) rotate(30)" fill="#1b58d7" stroke="white" stroke-width="3"><path d="M-66 28a30 30 0 0 1-3-58 47 47 0 0 1 90-7 34 34 0 0 1 32 65Z"/><path d="M-25 13v-40m-16 16 16-16 16 16" stroke-width="5" fill="none"/></g></svg>'''
icons=['M3 12a9 9 0 1 1 3 7M3 5v7h7M12 7v5l4 2','M12 2 2 7l10 5 10-5zM2 12l10 5 10-5M2 17l10 5 10-5','M1 12h5l4-9 4 18 4-9h5']
person=dict(name=name,url=base+'/',jobTitle=role,sameAs=[github],worksFor={'@type':'Organization','name':'Ambyint'},knowsAbout=['AWS','Kubernetes','Terraform','Disaster recovery','DevOps'])
person['@type']='Person'
def page(path,title,desc,content):
    url=base+path
    data={'@context':'https://schema.org','@type':'ProfilePage' if path=='/' else 'TechArticle','url':url,'headline':title,'description':desc,('mainEntity' if path=='/' else 'author'):person}
    meta=f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">' if base else '<meta name="robots" content="noindex">'
    folder=out/path.strip('/')
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'index.html').write_text(f'''<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="theme-color" content="#090f1b"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{meta}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<script type="application/ld+json">{json.dumps(data)}</script><style>{css}</style></head>
<body><header><a href="/" class="brand" aria-label="Ahmmed Mohammed home">AM<b>.</b></a><nav><a href="/#projects">Projects</a><a href="/#experience">Experience</a><a href="{github}">GitHub <svg width=".85em" height=".85em" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 14 14 2M3 2h11v11"/></svg></a></nav></header><main>{content}</main><footer>© Ahmmed Mohammed<a href="#">Back to top ↑</a></footer></body></html>''')
cards=''
paths=['/']
for i,(slug,title,stack,desc,problem,action,result) in enumerate(projects):
    path='/projects/'+slug+'/'
    paths.append(path)
    cards+=f'''<a class="card" href="{path}"><div class="row"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="{icons[i]}"/></svg><svg width=".85em" height=".85em" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 14 14 2M3 2h11v11"/></svg></div><h3>{title}</h3><small>{stack}</small><p>{desc}</p></a>'''
    page(path,title+' | '+name,desc,f'''<article><a href="/#projects">← All projects</a><h1>{title}</h1><small>{stack}</small><p>{desc}</p><h3>The challenge</h3><p>{problem}</p><h3>What I changed</h3><p>{action}</p><h3>What that meant</h3><p>{result}</p><a href="/"><b>Ahmmed Mohammed</b></a> · Ambyint</article>''')
page('/',name+' | '+role+' in Calgary','Explore Ahmmed Mohammed’s work in AWS disaster recovery, Kubernetes upgrades, Terraform automation and platform reliability in Calgary, Canada.',f'''
<div class="hero"><div><div class="label">Calgary, Alberta, Canada</div><h1>Ahmmed<br>Mohammed<b>.</b></h1>
<h3 class="role">{role}</h3><p>I build and operate cloud platforms at Ambyint. I use AWS, Kubernetes and Terraform to automate releases and help teams recover from outages.</p>
<div class="buttons"><a href="#projects">View projects ↓</a><a href="#experience">Experience</a></div></div>{art}</div>
<section id="projects"><div class="label">Case studies</div><h2>Selected projects</h2><div class="cards">{cards}</div></section>
<section id="experience"><div class="label">Career</div><h2>Experience</h2>
<div class="job"><h3>Ambyint</h3><div><h3>Cloud infrastructure</h3><p>Since April 2025, I’ve worked on EKS operations, disaster recovery and release automation. I coordinate incident response across teams and turn recurring manual tasks into Terraform and GitHub Actions workflows.</p></div></div>
<div class="job"><h3>Symend</h3><div><h3>Platform operations</h3><p>I spent three years working with Azure and OpenShift, supporting applications that relied on RabbitMQ and SQL databases.</p></div></div></section>''')
(out/'robots.txt').write_text('User-agent: *\n'+('Allow: /\nSitemap: '+base+'/sitemap.xml\n' if base else 'Disallow: /\n'))
sitemap=out/'sitemap.xml'
if base:
    sitemap.write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+p+'</loc></url>' for p in paths)+'</urlset>')
else: sitemap.unlink(missing_ok=True)
