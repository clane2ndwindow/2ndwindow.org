import os, sys
R = sys.argv[1]

def page(path, title, desc, current, body, sub=True, hero=None):
    pre = "../" if sub else ""
    links = [("", "Home"), ("projects-awards/", "Awards"), ("contact/", "Contact &amp; tips")]
    nav = "\n    ".join(
        f'<a href="{pre}{h}"{" aria-current=\"page\"" if label.startswith(current) else ""}>{label}</a>'
        for h, label in links)
    hero = hero or f'<div class="hero-text"><h1>{title}</h1></div>'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{"Charles Lane" if not sub else title + " | Charles Lane"}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{pre}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pre}img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Raleway:wght@300;400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}style.css?v=3">
</head>
<body{' class="sub"' if sub else ''}>
<header class="hero">
  <nav aria-label="Main">
    {nav}
  </nav>
  {hero}
</header>
<main>
{body}
</main>
<footer><div>Charles Lane, New York City. Story ideas and tips: <a href="{pre}contact/">how to reach me safely</a>.</div></footer>
</body>
</html>
"""
    os.makedirs(os.path.dirname(os.path.join(R, path)) or R, exist_ok=True)
    open(os.path.join(R, path), "w").write(html)

stories = [
 ("Data", "https://gothamist.com/news/crime-is-mostly-down-in-nyc-but-the-nypds-audited-stats-often-change-the-picture",
  "Crime is mostly down in NYC, but the NYPD's audited stats often change the picture",
  "When the NYPD audits its own crime numbers, the drops officials announced often shrink or disappear.", "Gothamist, July 2026"),
 ("Investigation", "https://gothamist.com/news/state-pulls-x-rated-east-harlem-clubs-liquor-license-after-gothamist-investigation",
  "State pulls X-rated East Harlem club's liquor license after Gothamist investigation",
  "Bodega Paradise told neighbors it would be a breakfast spot and sports bar. My reporting showed it was running as an adult club, and the state shut it down.", "Gothamist, November 2025"),
 ("Deaths in custody", "https://gothamist.com/news/man-who-died-in-nypd-custody-asked-to-go-to-hospital-hours-before-officials-and-family-say",
  "Man who died in NYPD custody asked to go to hospital hours before, officials and family say",
  "Christopher Nieves was visibly ill and asked for a hospital hours before he died in police custody at a Brooklyn courthouse.", "Gothamist, September 2025, with Brittany Kriegstein"),
 ("Records", "https://gothamist.com/news/reality-show-on-nypd-unit-sparked-private-rift-between-tisch-and-adams-records-and-officials-say",
  "NYPD reality show caused rift between Tisch and Adams allies, records and officials say",
  "Court records and interviews show how a planned police reality show split the commissioner from the mayor's closest NYPD allies.", "Gothamist, February 2026"),
 ("Discipline", "https://gothamist.com/news/nypd-punishes-officer-for-not-helping-arrest-a-14-year-old-fruit-vendor",
  "NYPD punishes officer for not helping arrest a 14-year-old fruit vendor",
  "A department trial decision shows an officer disciplined for holding back as Parks officers struggled with a teenager and her mother, the viral 2024 encounter that helped change the city's vending laws.", "Gothamist, June 2026"),
 ("Policy", "https://gothamist.com/news/after-police-shootings-mamdani-faces-new-pressure-to-overhaul-nycs-mental-health-crisis-response",
  "After police shootings, Mamdani faces new pressure to overhaul NYC's mental health crisis response",
  "Why police encounters with people in crisis turn fatal, and what could change long before officers arrive.", "Gothamist, February 2026"),
 ("On the street", "https://gothamist.com/news/i-just-close-bodega-workers-weigh-protections-after-bronx-brooklyn-killings",
  "“I just close”: Bodega workers weigh protections after Bronx, Brooklyn killings",
  "After two killings days apart, the people behind the counter talk about how they now protect themselves.", "Gothamist, August 2026"),
 ("Podcast", "https://podcasts.apple.com/us/podcast/everytown/id1521857893",
  "Everytown: The Hamptons",
  "An investigative podcast series set in the Hamptons. Honored by Investigative Reporters &amp; Editors and the Third Coast Audio Festival.", "Podcast, 2020"),
]
IMG = {"crime-is-mostly-down": "crimestats", "east-harlem-clubs": "paradise", "died-in-nypd-custody": "nieves",
       "reality-show": "realityshow", "fruit-vendor": "fruitvendor", "mental-health": "mentalhealth",
       "bodega-workers": "bodegaworkers", "everytown": "everytown"}
def img_for(u):
    for k, v in IMG.items():
        if k in u: return f"img/stories/{v}.jpg"
def card(x, pre="", cls=""):
    t,u,h,d,w = x
    im = img_for(u)
    pic = f'<a class="thumb" href="{u}" tabindex="-1" aria-hidden="true"><img src="{pre}{im}" alt="" width="1200" height="800" loading="lazy"></a>' if im else ""
    return f"""    <li class="{cls}">{pic}<div><a href="{u}">{h}</a><p>{d}</p></div></li>"""
def stories_html(layout, pre=""):
    if layout == "featured":
        return (f'<ul class="stories lay-featured">\n' + card(stories[0], pre, "big") + "\n" +
                "\n".join(card(x, pre) for x in stories[1:]) + "\n  </ul>")
    if layout == "twobig":
        return (f'<ul class="stories lay-twobig">\n' + "\n".join(card(x, pre, "big") for x in stories[:2]) + "\n" +
                "\n".join(card(x, pre) for x in stories[2:]) + "\n  </ul>")
    cls = {"small": "lay-small", "list": "lay-list", "pairs": "lay-pairs"}[layout]
    return f'<ul class="stories {cls}">\n' + "\n".join(card(x, pre) for x in stories) + "\n  </ul>"
items = stories_html("twobig")

home_hero = """<div class="hero-text"><div>
    <h1>Charles Lane</h1>
    <p>Relentless skeptic using visceral stories to show the world how it truly is. Very friendly, don&rsquo;t hesitate to contact.</p>
    <a class="button" href="contact/" role="button">Contact</a>
  </div></div>"""
home_body = f"""<section class="card about" aria-label="About">
  <img src="img/headshot.jpg" alt="Charles Lane" width="768" height="768">
  <div>
    <h2>About</h2>
    <p>I cover the New York City Police Department and crime for Gothamist and WNYC, the NPR station in New York. Much of my work starts with records and data: how the department counts crime, how it disciplines its officers, and what happens to people in its custody.</p>
    <p>Before New York City I covered public safety on Long Island, financial regulation and FEMA, often for NPR, and I reported the investigative podcast <a href="https://podcasts.apple.com/us/podcast/everytown/id1521857893">Everytown</a>.</p>
    <p>I freedive, dance mambo and surf.</p>
    <p class="es">Mi español no es perfecto, pero, por favor, escríbeme en español si lo prefieres.</p>
  </div>
</section>
<section class="card" id="work" aria-label="Selected stories">
  <h2>Selected stories</h2>
  {items}
  <p class="more"><a href="https://gothamist.com/staff/charles-lane">All my Gothamist stories</a> &nbsp;&middot;&nbsp; <a href="https://www.npr.org/search?query=charles+lane">My NPR stories</a></p>
</section>"""
page("index.html", "Charles Lane", "Charles Lane covers the NYPD and crime in New York City for Gothamist and WNYC. He's won a national Murrow award and reported the podcast Everytown.", "Home", home_body, sub=False, hero=home_hero)

awards = """<section class="card">
  <h2>Awards and fellowships</h2>
  <ul class="awards">
    <li>2021: Investigative Reporters &amp; Editors award, <a href="https://podcasts.apple.com/us/podcast/everytown/id1521857893">Everytown: The Hamptons</a></li>
    <li>2021: Third Coast Audio Festival award, Everytown: The Hamptons</li>
    <li>2012: Public Service Award in Radio Journalism, Society of Professional Journalists, &ldquo;State struggled at fire prevention ahead of Manorville blaze&rdquo;</li>
    <li>2011: Public Service Award in Radio Journalism, Society of Professional Journalists, &ldquo;LIPA struggles to provide oversight of storm costs&rdquo;</li>
    <li>2010: National Edward R. Murrow Award for continuing news coverage, &ldquo;A Community Victimized in the Shadows&rdquo;</li>
    <li>2009: Public Service Award in Radio Journalism, Society of Professional Journalists, &ldquo;A Community Victimized in the Shadows&rdquo;</li>
    <li>2009: Finalist, Livingston Award for Young Journalists</li>
    <li>2007: Pulitzer Center fellowship, &ldquo;The Soybean Wars&rdquo;</li>
  </ul>
</section>
<section class="card">
  <h2>Beats over the years</h2>
  <ul class="awards">
    <li>2023 to now: the NYPD and crime in New York City, <a href="https://gothamist.com/staff/charles-lane">Gothamist and WNYC</a></li>
    <li>2021: public safety on Long Island</li>
    <li>2020: Everytown: The Hamptons</li>
    <li>2017 to 2019: financial regulation, <a href="https://www.npr.org/search?query=charles+lane">NPR</a></li>
    <li>2015 to 2017: FEMA, <a href="https://www.npr.org/search?query=charles+lane+fema">NPR</a></li>
    <li>Before 2015: general assignment</li>
  </ul>
</section>"""
page("projects-awards/index.html", "Awards", "Awards and fellowships for reporter Charles Lane.", "Awards", awards)

contact = """<section class="card contact-grid">
  <div>
    <h2>Reach me safely</h2>
    <p>If you&rsquo;d like to contact me privately, I recommend the app <a href="https://signal.org/">Signal</a>, which <a href="https://www.securityweek.com/signal-provides-only-two-timestamps-response-grand-jury-subpoena">collects almost no information</a> about its users. WhatsApp <a href="https://www.rollingstone.com/politics/politics-features/whatsapp-imessage-facebook-apple-fbi-privacy-1261816/">collects more</a>, but it&rsquo;s still more secure than email or text. You can also send me a PGP-encrypted message and I&rsquo;ll reply the same way.</p>
    <p class="es">Si quieren contactarme de forma privada y segura, les recomiendo la app Signal, que <a href="https://www.securityweek.com/signal-provides-only-two-timestamps-response-grand-jury-subpoena">recoge casi ningún dato</a> sobre sus usuarios. WhatsApp <a href="https://www.rollingstone.com/politics/politics-features/whatsapp-imessage-facebook-apple-fbi-privacy-1261816/">recoge más información</a> que Signal, pero es más seguro que el correo o los mensajes de texto. También pueden enviarme un mensaje cifrado con PGP y les responderé de la misma manera.</p>
  </div>
  <dl>
    <dt>Signal, WhatsApp, phone</dt><dd>631.295.6715</dd>
    <dt>Email</dt><dd><a href="mailto:charles@wnyc.org">charles@wnyc.org</a></dd>
    <dt>X (Twitter)</dt><dd><a href="https://x.com/_charleslane">@_charleslane</a></dd>
    <dt>PGP key fingerprint</dt><dd class="fingerprint">9390 919B 94A6 8266 C153 858A E1E3 0320 4F38 D011</dd>
    <dt>Mail</dt><dd>WNYC<br>160 Varick Street, 8th floor<br>New York, NY 10013</dd>
  </dl>
</section>"""
page("contact/index.html", "Contact &amp; tips", "How to reach reporter Charles Lane safely: Signal, WhatsApp, PGP and email.", "Contact", contact)

os.makedirs(os.path.join(R, "selected-police-reform"), exist_ok=True)
open(os.path.join(R, "selected-police-reform/index.html"), "w").write("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Selected stories | Charles Lane</title>
<meta http-equiv="refresh" content="0; url=../#work"><link rel="canonical" href="../#work"></head>
<body><p>This page has moved: <a href="../#work">selected stories</a>.</p></body></html>
""")

