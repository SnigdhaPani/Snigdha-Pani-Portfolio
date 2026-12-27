"""Rebuilds index.html and projects/*/index.html.  Run from anywhere:  python3 tools/build.py
To add a project, add an entry to PROJECTS. Kinds: live, teardown, research, build, business. The order here is the order on the site."""
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
e = html.escape
RESUME = "https://drive.google.com/drive/folders/1IQPxMzotmlqUbR0PhG6QdFq1FEn0c4mn?usp=drive_link"
LINKEDIN = "https://www.linkedin.com/in/snigdha-pani-46a0b61a1/"
EMAIL = "snigdhasantosh2000@gmail.com"
PHONE = ("+918074785794", "+91 80747 85794")
canva = lambda i: f"https://www.canva.com/design/{i}/view"

PROJECTS = [
 # Products
 dict(slug="marico-mitra", title="Marico Mitra", kinds="live build", tags=["AI voice agent", "Live demo", "Sales"],
  line="An AI telecaller that phones kirana stores in their own language and takes their reorder.",
  notes=["Built for the Marico AI Telecalling Build Challenge, using the synthetic data supplied with it.",
   "Confirms who it is speaking to, recommends a stock-checked order, reads it back and waits for a clear yes.",
   "Core design choice: the AI owns the conversation, while code owns every price, quantity and rule.",
   "Handles real-call messiness: language switches, out-of-stock items, unclear box sizes, callbacks and do-not-call requests."],
  links=[("Try the live demo","https://marico-mitra.vercel.app"),("Watch the demo","https://youtu.be/0gKRWVW2lgI"),("Watch the explainer","https://youtu.be/spY5VFnThjc"),("Read the slides","https://github.com/SnigdhaPani/marico-mitra/blob/main/docs/Marico_Mitra_Presentation.pdf"),("View the code","https://github.com/SnigdhaPani/marico-mitra")], video="0gKRWVW2lgI"),
 dict(slug="giftsense", title="GiftSense", kinds="live build", tags=["AI product", "Live demo", "Evaluation"],
  line="Describe a person and get gift ideas that fit them and your budget, each with a reason.",
  notes=["Team project for AI for PM at IIIT Hyderabad, with Rahul, Ekansh and Neha.",
   "Accepts typed or spoken descriptions in English, Hindi or Hinglish, and suggests up to eight ideas.",
   "Guardrails cover budget, stated dislikes, relationship fit, minors and sensitive moments.",
   "Evaluated on a golden dataset that grew from 50 to 75 cases, scored by two human raters and an LLM judge.",
   "Between iterations, the human rating for personalisation moved from 3.85 to 4.00 out of 5."],
  links=[("Try the live app","https://giftsense-bzjm.vercel.app"),("Watch the demo","https://youtu.be/Nwp_omgfkkw")], video="Nwp_omgfkkw"),
 dict(slug="kisan-mitra", title="Kisan Mitra", kinds="live research", tags=["UI/UX", "AI", "Agriculture"],
  line="AI crop health diagnosis through a farmer's mobile camera.",
  notes=["Team project with Srividya Vemavarapu and Kusumasri Belide, guided by Prof Raman Saxena.", "Built around low digital literacy: scan first, with icons, voice and regional languages.", "A heuristic review found 14 usability issues, and all 14 were fixed in the final prototype.", "The full design documentation, across 53 slides."], deck="DAHWLGg0VZc/lOl3kU2aY77RXyxXFZADDQ", badge="Prototype", video="drive:1gMf4SG-HRbB2xZw7-Axb84yRPM3takeI",
  links=[("Try the prototype","https://app.visily.ai/projects/dc597def-81a2-4f68-88ca-e8432958f3a2/boards/2589287/presenter?flowId=3c602471-cc54-4958-8900-28d6e7e582da&play-mode=Prototype"),("Watch the demo","https://drive.google.com/file/d/1gMf4SG-HRbB2xZw7-Axb84yRPM3takeI/view"),("See the poster","https://drive.google.com/file/d/1SNlUOx63-4W5kREfApx7iIUdHbGY9QUW/view")]),
 dict(slug="shootdesk", title="ShootDesk", kinds="research", tags=["Product discovery", "User research", "Pitch deck"],
  line="A business assistant for India's independent photographers, from the first enquiry to the final payment.",
  notes=["Team project with Anukriti Gongle, mentored by Dr. Raman Saxena.",
   "Problem: photographers run their business across scattered chats, notebooks and spreadsheets, so they miss follow-ups, chase payments and can't see what they really earn.",
   "Research: about 15 interviews, a 15-response survey and a review of more than 15 products. It supported 9 of the 13 starting assumptions.",
   "Market gap: global tools are costly and heavy, while Indian tools store data but don't say what to do next.",
   "Proposed solution: speak the job details to create quotes, invoices and reminders, approve them before they go out, and start each day with a short to-do list. This is a concept, not a finished product."],
  links=[("Read the pitch deck","../../assets/shootdesk-slides.pdf")],
  slides=["Problem statement: disconnected tools cost photographers bookings and money", "Five research insights covering leads, follow-ups, admin, finances and one connected place", "Competitor table comparing ShootDesk with global and Indian tools, and the market gap", "Proposed solution in five steps, with an illustrative app screen"]),
 # Product teardowns
 dict(slug="google-maps", title="Google Maps: Product-Market Fit", short="Google Maps", kinds="teardown", tags=["Product teardown", "Product-market fit"],
  line="How Google Maps reached product-market fit by redefining navigation.",
  notes=["Team case study with Devansh, Kaushal and Kedar.", "An 11-slide look at Google Maps through the lens of product-market fit."], deck="DAG7Lo4UCCk/XuwMZ7fEOIZcbzCruwLpkw"),
 dict(slug="zostel", title="Zostel: Product Strategy", short="Zostel", kinds="teardown", tags=["Product teardown", "Strategy"],
  line="A product strategy for Zostel: building the future of travel community.",
  notes=["Team case study with Devansh, Kaushal and Kedar.", "A 12-slide product strategy presentation."], deck="DAG7LjMrR-w/e3kE_bzEwB1cFBF4JfQplQ"),
 dict(slug="intellidose", title="IntelliDose: Lean Startup", short="IntelliDose", kinds="teardown", tags=["Lean canvas", "Health"],
  line="A smart medicine dispenser with a personal AI assistant, worked through as a lean startup.",
  notes=["Team project with Devansh, Kaushal and Kedar.", "A 13-slide lean canvas for a product that helps people take their medication on time."], deck="DAGwigQKtd0/S29tuICMHTLOJW0CSPWu3g"),
 # Full-stack builds
 dict(slug="researchnest", title="ResearchNest", kinds="live build", tags=["Full stack", "MERN"], badge="Demo",
  line="One place for faculty and students to manage research progress and collaboration.",
  notes=["Team project, built with React, Node.js, Express and MongoDB.", "Students tick off tasks, and their milestones update as they go.", "Faculty see every student at a glance and can update progress themselves.",
   "The demo is the real interface with sample data that stays in your browser. Pick student or faculty in the bar at the bottom; no sign-up needed."],
  links=[("Try the demo","../../demos/researchnest/"),("View the code","https://github.com/SnigdhaPani/ResearchNest")]),
 dict(slug="influencehub", title="InfluenceHub", kinds="live build", tags=["Full stack", "Marketplace"], badge="Demo",
  line="A platform where brands and influencers find each other and run campaigns together.",
  notes=["Software Engineering team project with Ekansh Patidar, Anjali Yadav, Srividya Vemavarapu and Vinit Jain, built with React, Java Spring Boot and MySQL.",
   "Problem: brands rely on emails or costly agencies to find creators, and creators have no structured way to find sponsors.", "Brands post campaigns, discover creators and send collaboration requests.", "Creators browse campaigns, apply with a proposed rate and answer requests.", "Messaging opens once a request is accepted.",
   "The demo is the real interface with sample data that stays in your browser. Pick brand or creator in the bar at the bottom; no sign-up needed. Best viewed on a computer."],
  links=[("Try the demo","../../demos/influencehub/"),("Read the proposal","../../assets/influencehub-proposal.pdf"),("View the code","https://github.com/SnigdhaPani/influencehub")]),
 # Research and design
 dict(slug="passon", title="PassOn", kinds="research", tags=["Service design", "Sustainability", "Field research"], video="passon.mp4",
  line="A campus service that helps students buy, sell, lend and give away used things instead of throwing them out.",
  notes=["Service design project with Keshav Dubey, guided by Prof. Raman Saxena.",
   "Problem: one WhatsApp group handles everything, so things are hard to find, sold items still look available and lent items don't always come back.",
   "Research: the WhatsApp group, a survey of 25 students and hostel staff. 40% can't find what they need, and 56% leave unsold things in their room at semester end.",
   "Solution: a board inside the campus app, a 24-hour reserve button, a checkout declaration and a hold room that keeps items for new students."],
  links=[("Watch the demo","../../assets/video/passon.mp4"),("See the poster","../../assets/passon-poster.pdf")]),
 dict(slug="connecting-journeys", title="Connecting Journeys", kinds="live research", tags=["Market research", "Live dashboard"],
  line="A survey of 94 people on why train journeys with a connection are so hard to plan in India.",
  notes=["Team study with Neha Susan Manoj and Nagam Chandrakanth Reddy.",
   "Problem: travellers who need two or more trains struggle to compare reliable connections, and one delay puts the whole trip at risk.",
   "13-question survey: 94 responses, 68 in the screened base.",
   "The dashboard runs from the business problem through the data and KPIs to a proposed solution."],
  links=[("Open the live dashboard","https://mrv-tau.vercel.app/")]),
 dict(slug="campus-life", title="Campus Life at IIIT Hyderabad", kinds="live research", tags=["Design thinking", "User research"],
  line="Exploring how students experience campus life, and reimagining it through human-centred design.",
  notes=["Team QuadraMind, with Kedar Dalvi, Rahul Saha and Gaurav Goswami.", "Research: a survey of 45 students and 18 interviews.", "Outcome: a prototype app that helps students find peers with shared interests and goals.", "A 50-slide design thinking presentation."], deck="DAG7LvGUmoQ/c9SNPnJ_i_hth4rp7UE5oA", badge="Prototype",
  links=[("Try the prototype","https://app.visily.ai/projects/9b1b6ba3-71ac-4bbb-b40a-247ec9c4f7f6/boards/2360331/presenter?play-mode=Prototype")]),
 dict(slug="human-vs-llm", title="Human vs LLM", kinds="live research build", tags=["Research", "LLMs", "Live results"],
  line="Who finds more bugs: people or language models? A comparison across 36 functions.",
  notes=["Team 08 project at SERC, IIIT Hyderabad, using functions from the MBPP dataset.",
   "Humans detected bugs in 88.9% of the functions and LLMs in 63.9%.", "Together they covered 100%, which makes the case for using both."],
  links=[("See the live results","https://ssd-project-one.vercel.app")]),
 dict(slug="advertising-influence", title="Advertising Influence on Consumers", kinds="research", tags=["User research", "Consumer behaviour"],
  line="What drives purchase intention among Indian youth, from celebrity endorsement to price perception.",
  notes=["Team study with Prakash Bhabad and Deepti Koranga, guided by Dr. Priyanka Srivastava.", "Looks at celebrity endorsement, ad creativity, brand trust, storytelling and price perception."], deck="DAG7L5Pis-M/T7Z61d9mVuwsi3fwdCakow"),
 # Business
 dict(slug="fluid-ai", title="Fluid AI: Business Analysis", short="Fluid AI", kinds="business", tags=["Business fundamentals", "Porter's Five Forces", "Strategy"],
  line="Where an enterprise AI company stands in its market, and where it could focus next.",
  notes=["Coursework for Business Fundamentals.", "Covers the company's growth, products, target market and industry.",
   "Porter's Five Forces: buyer power and competitive rivalry are high, new entrants and substitutes are medium, and supplier power is low.",
   "Recommends six focus areas, including data privacy and ethical AI, use cases beyond customer service, and modular products that scale with the client."],
  links=[("Read the slides","../../assets/fluid-ai.pdf")],
  slides=["Company overview: founding, products and services, target market and industry", "Porter's Five Forces: new entrants medium, suppliers low, buyers high, substitutes medium, rivalry high", "Six strategic focus areas for Fluid AI"]),
 dict(slug="hul-itc", title="HUL vs ITC: Financial Analysis", short="HUL vs ITC", kinds="business", tags=["Business finance", "Ratio analysis", "DuPont"],
  line="Three years of accounts from two Indian consumer goods giants, compared to see what really drives their returns.",
  notes=["Business Finance team project with Harsh Jaiswal, Amal Agarkar, Pingili Eshwar Prasad and Anukriti Gongle.",
   "Uses annual reports from FY2023 to FY2025 to compare liquidity, debt, efficiency, profitability and capital structure.",
   "ITC earns the higher return on equity in FY2025, 29.6% against HUL's 21.7%. DuPont analysis traces the gap mainly to ITC's 27.1% net margin, against 17.3%.",
   "HUL turns its inventory faster, 7.3 times a year against 2.4. Both companies carry almost no debt.",
   "The report also weighs the risk: much of ITC's advantage comes from cigarettes, which face regulatory pressure."],
  links=[("Read the report","../../assets/hul-itc-report.pdf"),("Read the slides","../../assets/hul-itc-slides.pdf")],
  slides=["Title slide: Financial Statement Analysis, HUL vs ITC, FY2023 to FY2025", "Liquidity ratios: FY2025 current ratio is 1.33 for HUL and 3.03 for ITC", "DuPont analysis: FY2025 return on equity is 21.7% for HUL and 29.6% for ITC"]),
 # Law and governance
 dict(slug="data-guardian", title="Data Guardian: The Compliance Challenge", short="Data Guardian", kinds="live research build", tags=["Law and governance", "Game design", "Data privacy"],
  line="A board game that teaches bank and insurance teams India's data protection law by letting them make the decisions.",
  notes=["Team project for Law, Technology and Digital Governance, with Sukasi Manidhar, Koustubh Jain, Naveen Kumar G and K Surya Aditya Prasanth, guided by Prof. Dr. G.K. Goswami and Prof. Dr. Raman Saxena.",
   "Problem: interviews across business, tech and compliance roles showed that people know the Digital Personal Data Protection Act but struggle to apply it.",
   "Solution: a Monopoly-style game. Players land on a tile and answer a real-world scenario; right answers earn compliance assets and wrong ones cost money.",
   "Play against the computer or invite friends to a room. No sign-up needed."],
  links=[("Play the game","https://dataviz-nine-eta.vercel.app/"),("See the poster","../../assets/data-guardian-poster.pdf")]),
]
EXT = 'target="_blank" rel="noopener"'

def page(title, desc, body, up="", image="assets/covers/marico-mitra.jpg"):
    home = up or "./"
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="author" content="Snigdha Pani">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='16' fill='%23fc4a1a'/%3E%3Ctext x='16' y='23' font-size='20' font-weight='700' text-anchor='middle' font-family='sans-serif'%3ES%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500&family=Syne:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<nav class="nav wrap" aria-label="Main"><ul><li><a href="{home}#home">Home</a></li><li><a href="{home}#about">About</a></li><li><a href="{home}#work">What I do</a></li></ul>
<a class="logo" href="{home}#home"><i>S</i>Snigdha</a><button class="burger" aria-expanded="false">Menu</button>
<ul><li><a href="{home}#projects">Projects</a></li><li><a href="{RESUME}" {EXT}>Resume</a></li><li><a href="{home}#contact">Contact</a></li></ul></nav>
<main id="main">{body}</main>
<footer><div class="wrap"><span>© 2026 Snigdha Pani</span><span><a href="mailto:{EMAIL}">Email</a> &nbsp; <a href="{LINKEDIN}" {EXT}>LinkedIn</a> &nbsp; <a href="https://github.com/SnigdhaPani" {EXT}>GitHub</a></span></div></footer>
<script src="{up}assets/site.js"></script></body></html>'''

def cover(p, up=""):
    if p.get("cover") is False: return f'<div class="type">{e(p["title"])}</div>'
    return f'<img src="{up}assets/covers/{p["slug"]}.jpg" alt="" loading="lazy">'
def card(p):
    live = '<span class="live">' + p.get("badge", "Live") + '</span>' if "live" in p["kinds"] else ""
    tags = "".join(f"<li>{e(t)}</li>" for t in p["tags"])
    return f'<a class="card" data-k="{p["kinds"]}" href="projects/{p["slug"]}/"><div class="cover">{cover(p)}{live}</div><ul class="tags">{tags}</ul><h3>{e(p.get("short", p["title"]))}</h3><p>{e(p["line"])}</p></a>'
def job(org, when, role, pts):
    return f'<li><div><h3>{org}</h3><time>{when}</time></div><i class="dot"></i><div><h3>{role}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in pts)}</ul></div></li>'
def skill(name, xs): return f'<div><h3>{e(name)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>'
def svc(go, t, d, img): return f'<a href="#projects" data-go="{go}"><h3>{t}</h3><p>{d}</p><div class="shot"><img src="assets/covers/{img}.jpg" alt="" loading="lazy"><span class="arr" aria-hidden="true">↗</span></div></a>'
RIB = "".join(f"<span>{e(x)}</span>" for x in ["Product Strategy","User Research","Design Thinking","Product Teardowns","Market Research","UI/UX","AI Products","Full-Stack Development"])

index = f'''
<section class="hero wrap" id="home"><span class="hello">Hello!</span><h1>I'm <b>Snigdha Pani,</b><br>Aspiring Product Manager</h1>
<div class="stage"><div class="side"><p>I build intuitive, insight-led products that bring user needs and business goals together.</p><div class="num">{len(PROJECTS)}</div><p>projects to explore</p></div>
<div class="pic"><img src="assets/snigdha-cutout.webp" width="732" height="740" alt="Snigdha Pani"><div class="cta"><a class="btn p" href="#projects">Projects ↗</a><a class="btn" href="#contact">Contact me</a></div></div>
<div class="side r"><div class="num">4 years</div><p>as a software developer at TCS</p><div class="num">M.Tech</div><p>Product Design and Management, IIIT Hyderabad</p></div></div></section>
<section class="panel" id="work"><div class="wrap"><div class="head"><h2>What I <b>do</b></h2><p>I take products apart, study the people who use them, and build working versions.</p></div><div class="svc">
{svc("teardown","Product teardowns","Case studies on strategy, market fit and growth.","google-maps")}
{svc("live","Live products","Working products and dashboards you can open right now.","giftsense")}
{svc("research","Research and design","User research, design thinking and UI/UX projects.","campus-life")}</div></div></section>
<section id="experience"><div class="wrap"><h2>My work <b>experience</b></h2><ul class="tl">
{job("CoinedOne","2026 – Present","Product Management Intern",["Analyze user workflows and drive improvements across lead management, Daily Sales Reports, alerts and analytics.","Own loan application portal workflows, including document upload, OCR extraction, validation and application journeys.","Explore AI/LLM-based document reasoning to improve document verification and application processing.","Resolved duplicate lead scenarios by defining business rules for lead ownership, reassignment and duplicate prevention.","Collaborate with founders and developers to translate business problems into requirements, features and test cases."])}
{job("Tata Consultancy Services","2021 – 2025 · Hyderabad","Software Developer (Product-Focused)",["Worked with product owners, analysts and end users to turn business needs into scalable enterprise solutions.","Led migration of the Web Application Firewall from Imperva to Azure Application Gateway, reducing operational cost by 20%.","Directed the authentication migration from ADAL to MSAL, improving security, login reliability and cross-device compatibility.","Built and maintained full-stack applications using .NET, Angular and SQL Server.","Embedded Power BI dashboards into internal products, reducing manual reporting effort by 30%.","Collaborated with DevOps, DBA and InfoSec teams to mitigate high-impact risks and reduce audit exceptions."])}</ul></div></section>
<section class="about" id="about"><div class="wrap"><div class="disc"><img src="assets/snigdha-cutout.webp" alt="" loading="lazy"></div><div><h2>An engineer's view of <b>product</b></h2>
<p>I'm an aspiring product manager with 4 years of full-stack development experience at TCS, now pursuing a Master's in Product Design and Management at IIIT Hyderabad.</p>
<p>My work spans enterprise applications, authentication modernization, cloud migration and analytics. Grounded in data, empathy and systems thinking, I bridge the gap between what users need and what is technically possible.</p>
<div class="stats"><div><div class="num">20%</div><span>lower operational cost</span></div><div><div class="num">30%</div><span>less manual reporting</span></div></div><a class="btn" href="{RESUME}" {EXT}>View my resume ↗</a></div></div></section>
<section id="projects"><div class="wrap"><div class="head"><h2>Have a look at<br>my <b>projects</b></h2><p>Every project has its own page, with the slides, demo or live product to open.</p></div>
<div class="filters" role="group" aria-label="Filter projects"><button data-f="all" aria-pressed="true">All</button><button data-f="live" aria-pressed="false">Live and demos</button><button data-f="teardown" aria-pressed="false">Product teardowns</button><button data-f="research" aria-pressed="false">Research and design</button><button data-f="business" aria-pressed="false">Business</button><button data-f="build" aria-pressed="false">Built</button></div>
<div class="grid">{"".join(map(card, PROJECTS))}</div></div></section>
<section class="panel" id="achievements"><div class="wrap"><h2>Results and <b>recognition</b></h2><ul class="res">
<li><div class="num">3 awards</div><h3>Recognised at TCS</h3><p>On-the-Spot Award, Star of the Month and Best Team Award, for high-impact delivery and cross-team collaboration.</p></li>
<li><div class="num">30%</div><h3>Less manual effort</h3><p>Power BI dashboards inside internal platforms gave stakeholders real-time information for decisions.</p></li>
<li><div class="num">Cloud</div><h3>Legacy systems moved</h3><p>Played a key role in migrating critical applications while keeping the business running with minimal disruption.</p></li></ul></div></section>
<section id="skills"><div class="wrap"><h2>Skills and <b>education</b></h2><div class="skills">
{skill("Product and business",["Product thinking and prioritization","User-centric problem solving","Stakeholder communication","Requirement definition and scoping","Business impact analysis","UX collaboration"])}
{skill("Technical",["C#, .NET Core, .NET Framework","Angular, HTML, CSS","REST APIs and system integration","SQL Server, stored procedures","SSIS and data pipelines","MSAL and Azure AD"])}
{skill("Tools and platforms",["Azure DevOps and Git","Microsoft Azure","Power BI and Spotfire","Application Gateway","Agile / Scrum"])}
{skill("Ways of working",["Cross-functional collaboration","Data-driven decision making","Structured communication","Ownership and accountability","Systems thinking"])}</div>
<ul class="edu"><li><h3>M.Tech, Product Design and Management</h3><p>IIIT Hyderabad · 2025 – 2027</p></li><li><h3>B.Tech, Computer Science and Engineering</h3><p>MRCET, Hyderabad · 2017 – 2021 · CGPA 8.99</p></li><li><h3>Intermediate, MPC</h3><p>FIITJEE Junior College, Hyderabad · 2015 – 2017 · 95.1%</p></li><li><h3>SSC</h3><p>Kendriya Vidyalaya AFS Begumpet, Hyderabad · 2015 · CGPA 10</p></li></ul></div></section>
<div class="ribbon" aria-hidden="true"><div><div>{RIB*4}</div></div></div>
<section class="contact" id="contact"><div class="wrap"><h2>Have a product role or idea?<br><b>Let's talk</b></h2><p>I'm interested in product roles, collaborations and conversations about user-centric products.</p>
<div><a class="btn p" href="mailto:{EMAIL}">{EMAIL}</a><a class="btn" href="{LINKEDIN}" {EXT}>LinkedIn ↗</a><a class="btn" href="tel:{PHONE[0]}">{PHONE[1]}</a><a class="btn" href="{RESUME}" {EXT}>Resume ↗</a></div></div></section>'''
(ROOT/"index.html").write_text(page("Snigdha Pani | Aspiring Product Manager", "Product teardowns, live products and research by Snigdha Pani, an aspiring product manager at IIIT Hyderabad with 4 years of software development experience.", index))

for i, p in enumerate(PROJECTS):
    links = list(p.get("links", []))
    if p.get("deck"): links.append(("Open the slides", canva(p["deck"])))
    btns = "".join(f'<a class="btn{" p" if n==0 else ""}" href="{e(u)}" {EXT}>{e(t)} ↗</a>' for n,(t,u) in enumerate(links))
    media = ""
    if p.get("deck"): media = f'<h2 class="sub">Slides</h2><div class="embed"><iframe src="{canva(p["deck"])}?embed" title="{e(p["title"])} slides" loading="lazy" allowfullscreen></iframe></div>'
    elif p.get("slides"):  # images: assets/slides/<slug>-1.jpg, -2.jpg ... each entry is the alt text
        media = '<h2 class="sub">Slides</h2>' + "".join(f'<img class="hero-shot" src="../../assets/slides/{p["slug"]}-{n}.jpg" alt="{e(t)}"{"" if n == 1 else " loading=lazy"}>' for n, t in enumerate(p["slides"], 1))
    elif p.get("cover") is not False: media = f'<a href="{e(links[0][1])}" {EXT}><img class="hero-shot" src="../../assets/covers/{p["slug"]}.jpg" alt="Screenshot of {e(p["title"])}"></a>'
    v = p.get("video", ""); vsrc = f"https://drive.google.com/file/d/{v[6:]}/preview" if v.startswith("drive:") else f"https://www.youtube-nocookie.com/embed/{v}"
    video = f'<h2 class="sub">Demo video</h2><div class="embed"><iframe src="{e(vsrc)}" title="{e(p["title"])} demo video" loading="lazy" allow="encrypted-media; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>' if v else ""
    if v.endswith(".mp4"):  # hosted here: assets/video/<name>.mp4, with <name>.jpg as the preview image
        video = f'<h2 class="sub">Demo video</h2><div class="embed"><video controls playsinline preload="metadata" poster="../../assets/video/{v[:-4]}.jpg" aria-label="{e(p["title"])} demo video"><source src="../../assets/video/{v}" type="video/mp4"></video></div>'
    nx = PROJECTS[(i+1) % len(PROJECTS)]
    body = f'''<article class="case wrap"><a class="back" href="../../#projects">← All projects</a><ul class="tags">{"".join(f"<li>{e(t)}</li>" for t in p["tags"])}</ul><h1>{e(p["title"])}</h1><p class="lead">{e(p["line"])}</p><div class="links">{btns}</div>{media}
<div class="notes"><h2>About this project</h2><ul>{"".join(f"<li>{e(n)}</li>" for n in p["notes"])}</ul></div>{video}
<div class="next" style="margin-top:50px"><span>Next project</span><a class="back" style="padding:0" href="../{nx["slug"]}/">{e(nx["title"])} →</a></div></article>'''
    d = ROOT/"projects"/p["slug"]; d.mkdir(parents=True, exist_ok=True)
    (d/"index.html").write_text(page(f'{p["title"]} | Snigdha Pani', p["line"], body, "../../"))
print("built", 1+len(PROJECTS), "pages")
