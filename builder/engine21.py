# -*- coding: utf-8 -*-
"""Builder for Future Spark demo sites (batch 2026-12-26)."""
import json, os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_CSS = open(os.path.join(ROOT, 'builder', 'base.css')).read()
DATA = json.load(open(os.path.join(ROOT, 'builder', 'data21.json')))

PALS = [
    ("#FCFBF6", "#FFFFFF", "#1E1C11", "#65614F", "#7B6310", "#5F4C0A", "#0C6A62", "#F5EDD3", "#D3EDE8"),
    ("#F5F8FD", "#FFFFFF", "#0C1A29", "#49596B", "#1B4B7C", "#133B62", "#A66018", "#D9E4F2", "#F6E3D0"),
    ("#FAFBF6", "#FFFFFF", "#192218", "#535F4D", "#3E6417", "#305011", "#861A42", "#E5ECD2", "#F6D9E0"),
    ("#FDFAF8", "#FFFFFF", "#281416", "#694B4F", "#971B38", "#7B142D", "#0C6A61", "#F8DBE1", "#D2ECE6"),
    ("#F8F9F5", "#FFFFFF", "#1B1C15", "#595A4C", "#2A3846", "#1D2831", "#99590F", "#E4E6D6", "#F6E4C9"),
    ("#FFFDF4", "#FFFFFF", "#291B05", "#69583A", "#96680A", "#7B5408", "#184B7C", "#F7ECC9", "#D9E4F2"),
    ("#F5FBFA", "#FFFFFF", "#032A2A", "#3C605E", "#096B65", "#07544F", "#A41C2A", "#D0EFEA", "#F7D8DA"),
    ("#F8F7FE", "#FFFFFF", "#181540", "#53507A", "#3831AB", "#2B248B", "#096B65", "#E1DDF9", "#D1EDEA"),
    ("#FBF7EF", "#FFFFFF", "#281A0C", "#675546", "#8C390F", "#702B0B", "#3A5B17", "#F7E1CE", "#E4ECD2"),
    ("#F7F9F4", "#FFFFFF", "#10251A", "#476252", "#176033", "#114726", "#96680A", "#D9EBDB", "#F6E7C9"),
    ("#FDF8F2", "#FFFFFF", "#281306", "#66513C", "#B2430B", "#8E3506", "#3831AB", "#FAE2D0", "#E1DDF9"),
    ("#F6FAFC", "#FFFFFF", "#092231", "#455D6D", "#085986", "#06466C", "#861A42", "#D6E7F2", "#F6D9E0"),
    ("#FCFAF1", "#FFFFFF", "#282107", "#635A38", "#755607", "#5D4505", "#096B65", "#F3E9C3", "#D0EFEA"),
    ("#FAF8FC", "#FFFFFF", "#181530", "#514D6D", "#501E9F", "#401886", "#96680A", "#E3DCF8", "#F6E7C9"),
    ("#F5FAF9", "#FFFFFF", "#052829", "#3D5D5B", "#085986", "#06466C", "#176033", "#D2EDF1", "#D9EBDB"),
]

FONTS = [
    ("Sentient", "sentient", "General Sans", "general-sans"),
    ("Bespoke Serif", "bespoke-serif", "Satoshi", "satoshi"),
    ("Ranade", "ranade", "Switzer", "switzer"),
    ("Tanker", "tanker", "General Sans", "general-sans"),
    ("Gambetta", "gambetta", "Satoshi", "satoshi"),
    ("Synonym", "synonym", "Switzer", "switzer"),
    ("Melodrama", "melodrama", "General Sans", "general-sans"),
    ("Erode", "erode", "Satoshi", "satoshi"),
    ("Supreme", "supreme", "Switzer", "switzer"),
    ("Boska", "boska", "General Sans", "general-sans"),
    ("Cabinet Grotesk", "cabinet-grotesk", "Satoshi", "satoshi"),
    ("Chillax", "chillax", "Switzer", "switzer"),
    ("Author", "author", "General Sans", "general-sans"),
    ("Zodiak", "zodiak", "Satoshi", "satoshi"),
    ("Clash Display", "clash-display", "Switzer", "switzer"),
]

LAYOUTS = ["center", "rev", "split"]
PALS = PALS[5:] + PALS[:5]
FONTS = FONTS[13:] + FONTS[:13]


def art_coach(v):
    cols = ["var(--acc)", "var(--acc2)", "var(--ink)"]
    a, b, c = cols[v % 3], cols[(v + 1) % 3], cols[(v + 2) % 3]
    return f'''<svg viewBox="0 0 360 300" fill="none" role="img" aria-label="Books and a graduation cap illustration">
<rect x="20" y="206" width="320" height="14" rx="7" fill="var(--tint)"/>
<g class="float-el" style="animation-delay:0s"><rect x="52" y="164" width="104" height="42" rx="8" fill="{a}"/><rect x="62" y="176" width="72" height="7" rx="3.5" fill="#FFFFFF66"/><rect x="62" y="189" width="50" height="7" rx="3.5" fill="#FFFFFF66"/></g>
<g class="float-el" style="animation-delay:.25s"><rect x="152" y="140" width="112" height="66" rx="9" fill="{b}"/><rect x="164" y="154" width="82" height="7" rx="3.5" fill="#FFFFFF70"/><rect x="164" y="168" width="58" height="7" rx="3.5" fill="#FFFFFF70"/></g>
<g class="float-el" style="animation-delay:.5s"><rect x="258" y="112" width="78" height="94" rx="10" fill="{c}"/><rect x="270" y="128" width="54" height="7" rx="3.5" fill="#FFFFFF40"/><rect x="270" y="143" width="38" height="7" rx="3.5" fill="#FFFFFF40"/></g>
<g class="float-el" style="animation-delay:.8s"><path d="M180 28 L288 68 L180 108 L72 68 Z" fill="{c}"/><path d="M180 108 L180 128" stroke="{c}" stroke-width="5" stroke-linecap="round"/><path d="M244 84 L244 116 C244 128 116 128 116 116 L116 84" stroke="{a}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M288 68 L288 108" stroke="{b}" stroke-width="5" stroke-linecap="round"/><circle cx="288" cy="114" r="7" fill="{b}"/></g>
<g class="float-el" style="animation-delay:1.4s"><circle cx="84" cy="52" r="11" fill="{a}" opacity=".8"/></g>
<g class="float-el" style="animation-delay:1.6s"><circle cx="284" cy="56" r="8" fill="{b}" opacity=".8"/></g>
<g class="float-el" style="animation-delay:1.1s"><path transform="translate(44,88)" d="M0 0 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4 z" fill="{b}"/></g>
</svg>'''


def art_clinic(v):
    a, b, c = ["var(--acc)", "var(--acc2)", "var(--ink)"][v % 3], ["var(--acc2)", "var(--acc)", "var(--acc2)"][v % 3], "var(--ink)"
    return f'''<svg viewBox="0 0 360 300" fill="none" role="img" aria-label="Tooth and care illustration">
<rect x="24" y="212" width="312" height="14" rx="7" fill="var(--tint)"/>
<g class="float-el" style="animation-delay:0s"><path d="M180 44c-30 0-46 18-46 46 0 24 8 40 13 62 4 18 6 34 12 34 8 0 6-30 21-30s13 30 21 30c6 0 8-16 12-34 5-22 13-38 13-62 0-28-16-46-46-46z" fill="{a}"/><path d="M162 92c6-8 16-12 26-10" stroke="#FFFFFF88" stroke-width="6" stroke-linecap="round"/></g>
<g class="float-el" style="animation-delay:.3s"><circle cx="266" cy="112" r="34" fill="{b}"/><path d="M266 98v28M252 112h28" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>
<g class="float-el" style="animation-delay:.6s"><rect x="52" y="132" width="62" height="62" rx="18" fill="var(--tint2)"/><path d="M83 150v26M70 163h26" stroke="{b}" stroke-width="6" stroke-linecap="round"/></g>
<g class="float-el" style="animation-delay:1.2s"><circle cx="86" cy="66" r="10" fill="{a}" opacity=".75"/></g>
<g class="float-el" style="animation-delay:1.4s"><circle cx="300" cy="196" r="7" fill="{a}" opacity=".7"/></g>
<g class="float-el" style="animation-delay:1s"><path transform="translate(296,60)" d="M0 0 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4 z" fill="{b}"/></g>
<g class="float-el" style="animation-delay:.9s"><path transform="translate(40,196)" d="M0 0 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3 z" fill="{c}" opacity=".5"/></g>
</svg>'''


def art_wedding(v):
    a, b = ["var(--acc)", "var(--acc2)", "var(--acc)"][v % 3], ["var(--acc2)", "var(--acc)", "var(--ink)"][v % 3]
    return f'''<svg viewBox="0 0 360 300" fill="none" role="img" aria-label="Wedding arch and rings illustration">
<rect x="24" y="214" width="312" height="14" rx="7" fill="var(--tint)"/>
<g class="float-el" style="animation-delay:0s"><path d="M112 214V120a68 68 0 0 1 136 0v94" stroke="{a}" stroke-width="9" stroke-linecap="round"/><path d="M136 214v-92a44 44 0 0 1 88 0v92" stroke="var(--tint2)" stroke-width="9" stroke-linecap="round"/></g>
<g class="float-el" style="animation-delay:.35s"><circle cx="158" cy="150" r="26" stroke="{b}" stroke-width="8"/><circle cx="196" cy="176" r="26" stroke="{a}" stroke-width="8"/></g>
<g class="float-el" style="animation-delay:.7s"><circle cx="180" cy="52" r="13" fill="{b}"/><circle cx="150" cy="72" r="9" fill="{a}" opacity=".85"/><circle cx="210" cy="72" r="9" fill="{a}" opacity=".85"/></g>
<g class="float-el" style="animation-delay:1.1s"><circle cx="76" cy="108" r="9" fill="{a}" opacity=".7"/><circle cx="292" cy="140" r="7" fill="{b}" opacity=".7"/></g>
<g class="float-el" style="animation-delay:1.3s"><path transform="translate(288,72)" d="M0 0 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4 z" fill="{b}"/></g>
<g class="float-el" style="animation-delay:.9s"><path transform="translate(58,176)" d="M0 0 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3 z" fill="{a}" opacity=".6"/></g>
</svg>'''

ART = {"coaching": art_coach, "clinic": art_clinic, "wedding": art_wedding}

# ---------- content ----------
CARD_OVERRIDES = {
    "aanaisha-dental": [
        ("Paediatric care", "Child consultations and dental care at one clinic, so a family visit covers both."),
        ("Dental check-up", "A check-up first, then the treatment that is actually needed."),
        ("Cleaning & scaling", "Routine cleaning to keep gums and teeth healthy."),
        ("Fillings & restorations", "Small cavities treated before they turn into bigger problems."),
        ("Kids' dental care", "Care planned around a child's comfort and age."),
    ],
    "yagya-caterer": [
        ("Wedding catering", "Full-menu catering for weddings, receptions and family functions."),
        ("Decoration", "Stage, mandap and venue decoration handled along with the food."),
        ("Menu planning", "The menu is planned with the family - dishes and headcount discussed on call."),
        ("Function catering", "Smaller family functions and pujas, not only weddings."),
        ("Serving staff", "Service staff for the function, arranged with the catering."),
    ],
    "kat-events": [
        ("Wedding planning", "Planning and on-ground handling for weddings and receptions."),
        ("Decoration", "Stage, entrance and venue decoration in the theme you pick."),
        ("Birthday & family events", "Birthdays, anniversaries and small functions."),
        ("Vendor coordination", "Decorators, catering and other vendors coordinated by one team."),
        ("Day-of coordination", "Someone from the team on the ground through the function."),
    ],
    "gsr-dream-events": [
        ("Event management", "Weddings, receptions and family functions handled end to end."),
        ("Decoration", "Stage and venue decoration planned with the family."),
        ("Catering coordination", "Food and service arranged with the venue and caterer."),
        ("Birthday & private events", "Smaller celebrations handled with the same team."),
        ("On-site team", "A team present on the day so the family can stay with guests."),
    ],
    "swagatam-banquet": [
        ("Wedding & reception", "Hall bookings for weddings, receptions and engagement ceremonies."),
        ("Family functions", "Birthdays, anniversaries and community functions."),
        ("Seating & stage", "Stage and seating layout planned with you before the date."),
        ("Parking & approach", "On Road Number 4, Basant Vihar, easy to reach in Harmu."),
        ("Catering & decor", "Catering and decoration can be arranged along with the hall."),
    ],
    "the-heritage-banquet": [
        ("Wedding & reception", "Hall bookings for weddings, receptions and sangeet evenings."),
        ("Engagement & family events", "Engagements, anniversaries and family get-togethers."),
        ("Stage & seating", "Layout, stage and seating decided with you in advance."),
        ("Catering & decor", "Catering and decoration can be arranged with the booking."),
        ("Location", "Bellissimo Apartment Road, Pipartoli, Argora - close to the main road."),
    ],
}

CARD_SETS = {
    "coaching": [
        ("Class-wise coaching", "Batches for school students, taught topic by topic through the session."),
        ("Science & maths", "Concepts explained from the basics before moving to questions."),
        ("Doubt clearing", "Ask in class and get the doubt sorted before the next topic."),
        ("Practice & tests", "Regular practice so you know where you stand before the exam."),
        ("Study material", "Notes and practice sets for the topics covered in your batch."),
    ],
    "clinic": [
        ("Check-up & consultation", "Start with a check-up; the treatment plan follows from what is found."),
        ("Cleaning & scaling", "Routine cleaning to keep teeth and gums in good shape."),
        ("Fillings & restorations", "Cavities treated early, before they need bigger work."),
        ("Crowns & bridges", "Restorative work for damaged or missing teeth."),
        ("Kids' dental care", "Care planned around a child's comfort and age."),
    ],
    "wedding": [
        ("Weddings & receptions", "Bookings for weddings, receptions and engagement ceremonies."),
        ("Family functions", "Birthdays, anniversaries and community gatherings."),
        ("Setup & decor", "Stage and venue setup planned with the family beforehand."),
        ("Catering coordination", "Food and service arranged along with the booking."),
        ("On-the-day team", "A team on the ground so the family can stay with the guests."),
    ],
}

STEPS = {
    "coaching": [("Call or WhatsApp", "Tell us the class or exam you are preparing for."),
                 ("Visit the centre", "Pick a time that suits you and see the place."),
                 ("Sit in a class", "Attend a class and meet the teacher before you decide."),
                 ("Choose your batch", "Batch timings are shared on call - join the one that fits your day.")],
    "clinic": [("Call or WhatsApp", "Tell us what the problem is and when you can come."),
               ("Book a slot", "Pick a time that works for you."),
               ("Get a check-up", "The dentist examines and explains what is needed."),
               ("Plan the treatment", "Cost and the number of visits are explained before you start.")],
    "wedding": [("Call or WhatsApp", "Tell us the date and the kind of function."),
                ("Check the date", "We confirm availability for your date."),
                ("Visit the venue", "See the space or discuss the setup in person."),
                ("Book it", "Advance and the booking terms are discussed on call.")],
}

FAQS = {
    "coaching": [
        ("Where exactly is {name}?", "{name} is at {addr}. The landmark is {landmark}."),
        ("Which classes or exams can I prepare for here?", "The current course list and running batches are shared on call or WhatsApp."),
        ("What are the batch timings?", "Day-wise hours are listed on our Google listing. Specific batch timings are shared on call."),
        ("What are the fees?", "Fees depend on the course and batch. We share the exact fee on call - no surprises later."),
        ("How do I join?", "Call or WhatsApp, visit the centre once, sit in a class, then pick your batch."),
    ],
    "clinic": [
        ("Where exactly is {name}?", "{name} is at {addr}. The landmark is {landmark}."),
        ("Do I need an appointment?", "Calling ahead is easier - you get a slot instead of waiting. Walk-ins are seen when the clinic is free."),
        ("What does a check-up cost?", "Consultation and treatment costs are explained at the clinic before anything is started."),
        ("What are the clinic timings?", "Today's hours are on our Google listing. Day-wise timings are shared on call."),
        ("How do I book?", "Call or WhatsApp us, tell us what the problem is, and fix a time."),
    ],
    "wedding": [
        ("Where exactly is {name}?", "{name} is at {addr}. The landmark is {landmark}."),
        ("How do I check if my date is free?", "Call or WhatsApp with the date and we will confirm availability."),
        ("What is the capacity?", "Capacity and the layout for your function are shared on call or on a visit."),
        ("What does it cost?", "The rate depends on the date, the function and the setup. We share the exact figure on call."),
        ("Can we see the place first?", "Yes. Call us and fix a time to visit."),
    ],
}

ABOUT = {
    "coaching": ("{name} is a coaching centre in {area}, Ranchi, rated {rating} on Google from {reviews} reviews.",
                 "It runs on {landmark}. Students and parents in {area} can walk in during centre hours - call first so someone is free to talk."),
    "clinic": ("{name} is a dental clinic in {area}, Ranchi, rated {rating} on Google from {reviews} reviews.",
               "The clinic is at {landmark}. Call before you come so the team can keep a slot ready for you."),
    "wedding": ("{name} works out of {area}, Ranchi, rated {rating} on Google from {reviews} reviews.",
                "You will find it at {landmark}. Call or WhatsApp with your date and the team will tell you what is possible."),
}

EYEBROWS = {"coaching": ("Classes", "How to join", "Centre hours"), "clinic": ("Treatments", "Your visit", "Clinic hours"), "wedding": ("Services", "How it works", "Hours")}
SERV_HEAD = {"coaching": "What students come here for", "clinic": "What the clinic does", "wedding": "What we handle"}

ICONS = {
    "call": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.13.96.36 1.9.7 2.8a2 2 0 0 1-.45 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.45c.9.34 1.84.57 2.8.7A2 2 0 0 1 22 16.9z"/></svg>',
    "wa": '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.7 14.9L2 22l5.3-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3.1.8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.3-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1-.2.3-.6.8-.8 1-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.4-3c-.3-.4 0-.5.1-.7l.4-.5c.1-.2.1-.3 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1.1 2.7c.1.2 1.9 2.9 4.6 4 .6.3 1.1.4 1.5.6.6.2 1.2.2 1.6.1.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2 0-.1-.2-.2-.5-.3z"/></svg>',
    "check": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--acc)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.1V12a10 10 0 1 1-5.9-9.1"/><path d="M22 4 12 14l-3-3"/></svg>',
    "pin": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>',
}

SIMPLE_ICONS = [
    '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M8 2v4M16 2v4M3 10h18"/>',
    '<path d="M20 6 9 17l-5-5"/>',
]


def card_icon(i, color="var(--acc)"):
    return ('<div class="ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="' + color +
            '" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + SIMPLE_ICONS[i % len(SIMPLE_ICONS)] + '</svg></div>')


def esc(s):
    return html.escape(s, quote=True)


def build(s, idx):
    slug, cat = s["slug"], s["cat"]
    name = s.get("display") or s["name"]
    bg, card, ink, mut, acc, accd, acc2, tint, tint2 = PALS[idx % 15]
    fh, fhs, fb, fbs = FONTS[idx % 15]
    layout = DATA[idx].get("layout") or LAYOUTS[idx % 3]
    tel, phone = s["tel"], s["phone"]
    wa = ("https://wa.me/" + tel.replace("+", "") +
          "?text=" + esc("Hi! I found your website and would like to know more about " + name + ".").replace(" ", "%20").replace("'", "%27").replace("!", "%21").replace(".", "."))
    maps = "https://www.google.com/maps/search/?api=1&query=" + name.replace(" ", "+").replace("&", "%26") + "+Ranchi"
    url = "https://futuresparklearningsolutions-cmyk.github.io/demo-sites/" + slug + "/"
    cards = CARD_OVERRIDES.get(slug) or CARD_SETS[cat]
    eyebrow_serv, eyebrow_steps, eyebrow_hours = EYEBROWS[cat]
    about1, about2 = [x.format(name=name, area=s["area"], rating=s["rating"], reviews=s["reviews"], landmark=s["landmark"]) for x in ABOUT[cat]]
    faqs = [(q.format(name=name, addr=s["addr"], landmark=s["landmark"]), a.format(name=name, addr=s["addr"], landmark=s["landmark"])) for q, a in FAQS[cat]]
    steps = STEPS[cat]
    artsvg = ART[cat](idx)
    grad = "linear-gradient(100deg,var(--acc) 18%,var(--acc2) 88%)"
    hw = s["tag"].split()
    hours_txt = s["hours"]
    for pre in ("Open now \u00b7 ", "Open \u00b7 ", "Closes soon \u00b7 ", "Closed \u00b7 "):
        if hours_txt.startswith(pre):
            hours_txt = hours_txt[len(pre):]
    if not hours_txt.strip():
        hours_txt = "timings shared on call"
        hours_phrase = "Timings are shared on call"
    else:
        hours_phrase = hours_txt + " on Google"
    hours_txt = hours_txt[:1].upper() + hours_txt[1:]
    s = dict(s, hours_txt=hours_txt)

    def btncls(kind):
        return {"acc": "btn btn-acc", "wa": "btn btn-wa", "ghost": "btn btn-ghost", "light": "btn btn-light"}[kind]

    hero_ctas = (f'<div class="hero-ctas enter enter-d3"><a class="{btncls("acc")}" href="tel:{tel}">{ICONS["call"]} Call Now</a>'
                 f'<a class="{btncls("wa")}" href="{wa}" target="_blank" rel="noopener">{ICONS["wa"]} WhatsApp</a></div>')

    art = (f'<div class="hero-art enter enter-d2">'
           f'<div class="art-badge badge-1"><span class="star" style="color:var(--acc2)">&#9733;</span><div>{s["rating"]} / 5<small>Google rating</small></div></div>'
           f'<div class="art-badge badge-2"><div>{s["reviews"]} reviews<small>from Google</small></div></div>'
           f'<div class="art-card">{artsvg}</div></div>')

    txt = (f'<div class="hero-txt"><span class="chip enter"><span class="star">&#9733;</span> {s["rating"]} rated &middot; {s["reviews"]} Google reviews</span>'
           f'<h1 class="enter enter-d1">{esc(" ".join(hw[:-2]))} <span class="grad">{esc(" ".join(hw[-2:]))}</span></h1>'
           f'<p class="sub enter enter-d2">{esc(name)} in {esc(s["area"])}, Ranchi. {esc(hours_phrase)}. Call or WhatsApp before you visit.</p>'
           f'{hero_ctas}'
           f'<div class="hero-mini enter enter-d4"><div><span class="dot"></span><b>{esc(cat.capitalize())}</b>&nbsp;- {esc(s["area"])}, Ranchi</div></div></div>')

    if layout == "center":
        hero_inner = f'<div class="wrap hero-center">{txt}{art}</div>'
    elif layout == "rev":
        hero_inner = f'<div class="wrap hero-grid rev">{art}{txt}</div>'
    else:
        hero_inner = f'<div class="wrap hero-grid">{txt}{art}</div>'

    blobs = ('<div class="blob blob-1" style="width:480px;height:480px;background:radial-gradient(circle,var(--tint),transparent 70%);top:-140px;right:-80px;animation:float1 11s ease-in-out infinite"></div>'
             '<div class="blob blob-2" style="width:380px;height:380px;background:radial-gradient(circle,var(--tint2),transparent 70%);bottom:-140px;left:-100px;animation:float2 13s ease-in-out infinite"></div>')

    serv_cards = ""
    classes = ["b1", "b2", "b3", "b4", "b5"]
    for i, (t, d) in enumerate(cards):
        serv_cards += (f'<div class="bcard {classes[i]}" data-reveal>{card_icon(i)}<h3>{esc(t)}</h3><p>{esc(d)}</p></div>')
    serv_cards += (f'<div class="bcard b-wide" data-reveal><div class="ic" style="margin:0;background:var(--tint2)">{card_icon(1, "var(--acc2)").replace(chr(34)+"ic"+chr(34), chr(34)+"ic2"+chr(34))}</div>'
                   f'<p><b>{esc("Timings, availability and the full list are shared on call.")}</b><br>{esc("Tell us what you need and we will tell you what is possible.")}</p>'
                   f'<a class="btn btn-acc btn-sm" href="tel:{tel}">Ask on Call</a></div>')

    stat3 = (s["area"], "Locality, Ranchi")
    steps_html = "".join(f'<div class="step" data-reveal><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in steps)
    faq_html = "".join(
        ('<details open>' if i == 0 else '<details>') + f'<summary>{esc(q)}<span class="pl">+</span></summary><div class="ans">{esc(a)}</div></details>'
        for i, (q, a) in enumerate(faqs))
    serv_head = SERV_HEAD[cat]
    sub_line = {"coaching": "As listed on Google. For the current course list and batch seats, call or WhatsApp.",
                "clinic": "As listed on Google. For a specific treatment or cost, call or WhatsApp.",
                "wedding": "As listed on Google. For dates, capacity and rates, call or WhatsApp."}[cat]

    nav = (f'<a href="#services">{esc(eyebrow_serv)}</a><a href="#process">{esc(eyebrow_steps)}</a>'
           f'<a href="#timings">Timings</a><a href="#faq">FAQ</a><a href="#visit">Visit Us</a>')

    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(name)} | {esc(s["tag"])}</title>
<meta name="description" content="{esc(name)}, {esc(s["area"])}, Ranchi. Rated {s["rating"]} by {s["reviews"]} Google reviews. Call or WhatsApp for details.">
<meta property="og:title" content="{esc(name)} - {esc(s["area"])}, Ranchi">
<meta property="og:description" content="Rated {s["rating"]} by {s["reviews"]} Google reviews. Call or WhatsApp for details.">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link href="https://api.fontshare.com/v2/css?f[]={fhs}@500,600,700&f[]={fbs}@400,500,700&display=swap" rel="stylesheet">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"LocalBusiness","name":"{esc(name)}","telephone":"{tel}","address":{{"@type":"PostalAddress","streetAddress":"{esc(s["addr"])}","addressLocality":"Ranchi","addressRegion":"Jharkhand","addressCountry":"IN"}},"url":"{url}","aggregateRating":{{"@type":"AggregateRating","ratingValue":"{s["rating"]}","reviewCount":{s["reviews"]}}}}}
</script>
<style>
{BASE_CSS}
:root{{
  --bg:{bg}; --card:{card}; --ink:{ink}; --mut:{mut};
  --acc:{acc}; --acc-deep:{accd}; --acc2:{acc2}; --tint:{tint}; --tint2:{tint2};
  --line:rgba(0,0,0,.08);
  --sh-sm:0 1px 2px rgba(0,0,0,.04),0 10px 24px -12px rgba(0,0,0,.14);
  --sh-lg:0 2px 4px rgba(0,0,0,.05),0 32px 56px -16px rgba(0,0,0,.20);
  --r:20px; --ff-head:'{fh}',system-ui,sans-serif; --ff-body:'{fb}',system-ui,sans-serif;
}}
h1,h2,h3,.disp,.stat b,.timing-card th{{font-family:var(--ff-head)}}
body{{font-family:var(--ff-body);background:var(--bg);color:var(--ink)}}
.hero h1 .grad{{background:{grad};-webkit-background-clip:text;background-clip:text;color:transparent}}
.hero-center{{display:grid;grid-template-columns:1fr;gap:56px;text-align:center;justify-items:center}}
.hero-center .hero-ctas,.hero-center .hero-mini{{justify-content:center}}
.hero-center .hero-art{{max-width:520px;width:100%}}
.cta-band{{background:{grad}}}
</style>
</head>
<body>
<div class="grain" aria-hidden="true"></div>
<header id="hdr">
  <div class="wrap nav">
    <a class="brand" href="#top"><span class="mark">{esc("".join(w[0] for w in name.replace("&", "").split()[:2]).upper())}</span>{esc(name)}</a>
    <nav class="nav-links" aria-label="Sections">{nav}</nav>
    <a class="btn btn-acc btn-sm" style="margin-left:auto" href="tel:{tel}" aria-label="Call {esc(name)}">{ICONS["call"]} Call Now</a>
  </div>
</header>
<main id="top">
<section class="hero">{blobs}{hero_inner}</section>
<div class="wrap"><div class="stats"><div class="stat" data-reveal><b>{s["rating"]}&#9733;</b><span>Google rating</span></div><div class="stat" data-reveal><b>{s["reviews"]}+</b><span>Google reviews</span></div><div class="stat" data-reveal><b style="font-size:clamp(20px,2.6vw,28px)">{esc(stat3[0])}</b><span>{esc(stat3[1])}</span></div></div></div>
<div class="marquee" aria-hidden="true" style="margin-top:56px"><div class="marq-track"><span>{esc(name)} <i>&#10022;</i> {esc(s["area"])}, Ranchi <i>&#10022;</i> {s["rating"]} on Google <i>&#10022;</i> Call or WhatsApp <i>&#10022;</i>&nbsp;</span><span>{esc(name)} <i>&#10022;</i> {esc(s["area"])}, Ranchi <i>&#10022;</i> {s["rating"]} on Google <i>&#10022;</i> Call or WhatsApp <i>&#10022;</i>&nbsp;</span></div></div>
<section class="sec" id="services" style="padding-top:0"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">{esc(eyebrow_serv)}</span><h2>{esc(serv_head)}</h2><p>{esc(sub_line)}</p></div><div class="bento">{serv_cards}</div></div></section>
<section class="sec" id="about"><div class="wrap about-grid"><div class="about-txt" data-reveal><span class="eyebrow">About us</span><h2 style="font-size:clamp(28px,4vw,40px);font-weight:600;margin:14px 0 18px">{esc(s["tag"])}.</h2><p>{esc(about1)}</p><p>{esc(about2)}</p></div><div class="about-card" data-reveal><ul><li>{ICONS["check"]}Rated {s["rating"]} on Google ({s["reviews"]} reviews)</li><li>{ICONS["check"]}At {esc(s["landmark"])}</li><li>{ICONS["check"]}{esc(s["hours_txt"])}</li><li>{ICONS["check"]}Call or WhatsApp before visiting</li></ul></div></div></section>
<section class="sec" id="process" style="background:#fff;border-block:1px solid var(--line)"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">{esc(eyebrow_steps)}</span><h2>{esc("Four steps, start to finish")}</h2></div><div class="steps">{steps_html}</div></div></section>
<section class="sec" id="timings"><div class="wrap"><div class="sec-head" data-reveal style="text-align:center;margin-inline:auto"><span class="eyebrow" style="justify-content:center">{esc(eyebrow_hours)}</span><h2>When we are open</h2></div><div class="timing-card" data-reveal><table><tr><th>Today</th><th style="text-align:right">{esc(s["hours_txt"])}</th></tr><tr><td>Day-wise hours</td><td style="text-align:right">Shared on call or WhatsApp</td></tr><tr><td>Best time to call</td><td style="text-align:right">During opening hours</td></tr></table></div><p class="note" style="text-align:center" data-reveal>Hours above are from our Google listing. Day-wise timings and holiday closures are shared on call.</p></div></section>
<section class="sec" id="faq" style="padding-top:0"><div class="wrap"><div class="sec-head" data-reveal style="text-align:center;margin-inline:auto"><span class="eyebrow" style="justify-content:center">Questions</span><h2>Before you call, quick answers</h2></div><div class="faq" data-reveal>{faq_html}</div></div></section>
<section class="sec" id="visit" style="background:#fff;border-top:1px solid var(--line)"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">Visit us</span><h2>Find us in {esc(s["area"])}</h2></div><div class="loc-grid"><div class="loc-card" data-reveal><h3>{esc(name)}</h3><p>{esc(s["addr"])}</p><p><b>Phone:</b> {esc(phone)}<br><b>Today:</b> {esc(s["hours_txt"])}</p><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-acc btn-sm" href="{maps}" target="_blank" rel="noopener">Open in Google Maps {ICONS["pin"]}</a><a class="btn btn-ghost btn-sm" href="tel:{tel}">Call Now</a></div></div><div class="loc-map" data-reveal><div class="pin"><svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="var(--acc)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg><p style="font-weight:700;margin-top:10px">{esc(s["landmark"])}</p><p style="font-size:13px;color:var(--mut)">Tap "Open in Google Maps" for directions</p></div></div></div></div></section>
<section class="sec"><div class="wrap"><div class="cta-band" data-reveal><h2>{esc("One call is all it takes.")}</h2><p>{esc(name)} - {esc(s["area"])}, Ranchi. Rated {s["rating"]} by {s["reviews"]} people on Google.</p><div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn btn-light" href="tel:{tel}">Call {esc(phone)}</a><a class="btn btn-ghost" href="{wa}" target="_blank" rel="noopener">WhatsApp Us</a></div></div></div></section>
</main>
<footer>
  <div class="wrap">
    <div class="f-brand">{esc(name)}</div>
    <p>{esc(s["addr"])} &middot; {esc(phone)}</p>
    <p class="demo">Demo by Future Spark App Studio</p>
  </div>
</footer>
<nav class="mbar" aria-label="Quick actions">
  <a class="btn btn-acc" href="tel:{tel}">{ICONS["call"]} Call Now</a>
  <a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ICONS["wa"]} WhatsApp</a>
</nav>
<script>
(function(){{
  var hdr=document.getElementById('hdr');
  addEventListener('scroll',function(){{hdr.classList.toggle('scrolled',scrollY>10)}},{{passive:true}});
  var io=new IntersectionObserver(function(es){{
    es.forEach(function(e){{if(e.isIntersecting){{var t=e.target;t.classList.remove('rvl-hide');t.classList.add('in');io.unobserve(t);}}}});
  }},{{threshold:.12,rootMargin:'0px 0px -6% 0px'}});
  var els=document.querySelectorAll('[data-reveal]'),vh=innerHeight;
  els.forEach(function(el,i){{
    var r=el.getBoundingClientRect();
    if(r.top<vh*.94){{el.classList.add('in');}}
    else{{el.style.transitionDelay=(i%4)*70+'ms';el.classList.add('rvl-hide');io.observe(el);}}
  }});
}})();
</script>
</body>
</html>'''
    return head


def main():
    for i, s in enumerate(DATA):
        out = os.path.join(ROOT, s["slug"])
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w").write(build(s, i))
        print("built", s["slug"])


if __name__ == "__main__":
    main()
