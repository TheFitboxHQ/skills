import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image as P

A, OUT = sys.argv[1], sys.argv[2]
FD = "/usr/share/fonts/opentype/inter/"
# Inter OTFs are CFF; reportlab needs TTF -> fall back to DejaVu-free route via fonttools conversion done in build step
for n in ["Regular", "Bold", "Black", "SemiBold"]:
    pdfmetrics.registerFont(TTFont(f"I-{n}", f"{A}/Inter-{n}.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("I-Regular", 0, 0, "I-Regular"); addMapping("I-Regular", 1, 0, "I-Bold")

INK = colors.HexColor("#111111"); Y = colors.HexColor("#FFC400"); GR = colors.HexColor("#6E6E6E"); LG = colors.HexColor("#F2F2F0"); RED = colors.HexColor("#CC2828"); GRN = colors.HexColor("#28A046")
W, H = A4
B = ParagraphStyle("B", fontName="I-Regular", fontSize=10.5, leading=15.5, textColor=INK, spaceAfter=6)
BL = ParagraphStyle("BL", parent=B, leftIndent=14, bulletIndent=2, spaceAfter=3, bulletFontSize=6, bulletFontName="I-Regular")
EY = ParagraphStyle("EY", fontName="I-Bold", fontSize=8.5, leading=11, textColor=GR, spaceAfter=4)
H1 = ParagraphStyle("H1", fontName="I-Black", fontSize=26, leading=29, textColor=INK, spaceAfter=10)
H2 = ParagraphStyle("H2", fontName="I-Bold", fontSize=13.5, leading=17, textColor=INK, spaceBefore=10, spaceAfter=6)
CAP = ParagraphStyle("CAP", parent=B, fontSize=8.5, textColor=GR, leading=11)

def img(n, w):
    im = P.open(f"{A}/{n}"); return Image(f"{A}/{n}", w * mm, w * mm * im.height / im.width)
def bullets(xs): return [Paragraph(x, BL, bulletText="■") for x in xs]
def head(num, eyebrow, title): return [Paragraph(f"SECTION {num}  ·  {eyebrow.upper()}", EY), Paragraph(title, H1)]
def callout(title, items, kind="note"):
    bar = {"note": INK, "warn": Y, "stop": RED}[kind]
    rows = [[Paragraph(f"<font name='I-Black'>{title.upper()}</font>", ParagraphStyle('x', parent=B, fontSize=9))]] + [[p] for p in bullets(items)]
    t = Table(rows, colWidths=[166 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LG), ("LINEBEFORE", (0, 0), (0, -1), 5, bar),
                           ("LEFTPADDING", (0, 0), (-1, -1), 12), ("TOPPADDING", (0, 0), (0, 0), 9), ("BOTTOMPADDING", (0, -1), (-1, -1), 9)]))
    return KeepTogether([Spacer(1, 6), t, Spacer(1, 8)])
def grid(rows, widths, header=True):
    t = Table([[Paragraph(str(c), ParagraphStyle('c', parent=B, spaceAfter=0, fontName="I-Bold" if (header and i == 0) else "I-Regular", textColor=colors.white if (header and i == 0) else INK)) for c in r] for i, r in enumerate(rows)], colWidths=[w * mm for w in widths])
    st = [("LINEBELOW", (0, 0), (-1, -1), .6, colors.HexColor("#D0D0D0")), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]
    if header: st += [("BACKGROUND", (0, 0), (-1, 0), INK)]
    t.setStyle(TableStyle(st)); return t

def stripes(c, x, y, w, h, step=7):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.setFillColor(Y); c.rect(x, y, w, h, fill=1, stroke=0); c.setFillColor(INK)
    i = x - h
    while i < x + w:
        q = c.beginPath(); q.moveTo(i, y); q.lineTo(i + step, y); q.lineTo(i + step + h, y + h); q.lineTo(i + h, y + h); q.close(); c.drawPath(q, fill=1, stroke=0); i += step * 2
    c.restoreState()

def page(c, d):
    c.saveState(); stripes(c, 0, H - 6 * mm, W, 6 * mm)
    c.setFont("I-Bold", 7.5); c.setFillColor(GR)
    c.drawString(22 * mm, 10 * mm, "SCAFFOLD ERECTOR TRAINING  ·  LESSON 1  ·  INTRODUCTION & OVERVIEW")
    c.setFillColor(INK); c.setFont("I-Black", 9); c.drawRightString(W - 22 * mm, 10 * mm, f"{d.page:02d}"); c.restoreState()

def cover(c, d):
    c.saveState(); c.setFillColor(INK); c.rect(0, 0, W, H, fill=1, stroke=0)
    stripes(c, 0, H - 22 * mm, W, 22 * mm, step=14); stripes(c, 0, 0, W, 10 * mm, step=14)
    c.drawImage(f"{A}/diagram_plain.png", W - 118 * mm, 30 * mm, 112 * mm, 93 * mm, mask=None)
    c.setFillColor(Y); c.setFont("I-Bold", 10); c.drawString(22 * mm, H - 46 * mm, "SCAFFOLD ERECTOR TRAINING  ·  LESSON 01")
    c.setFillColor(colors.white); c.setFont("I-Black", 44)
    for i, t in enumerate(["Built to", "hold. Built", "to last."]): c.drawString(22 * mm, H - 72 * mm - i * 16 * mm, t)
    c.setFont("I-Regular", 13); c.setFillColor(colors.HexColor("#CFCFCF"))
    c.drawString(22 * mm, H - 128 * mm, "Introduction & overview: why scaffold safety matters,")
    c.drawString(22 * mm, H - 134.5 * mm, "the law, the parts and the hazards.")
    c.setFont("I-Bold", 9); c.setFillColor(colors.white)
    for i, (k, v) in enumerate([("FORMAT", "Workbook + video"), ("TIME", "30–40 min"), ("LEVEL", "New erectors")]):
        x = 22 * mm + i * 45 * mm; c.setFillColor(Y); c.drawString(x, H - 152 * mm, k); c.setFillColor(colors.white); c.setFont("I-Regular", 10); c.drawString(x, H - 158 * mm, v); c.setFont("I-Bold", 9)
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=22 * mm, rightMargin=22 * mm, topMargin=20 * mm, bottomMargin=20 * mm, title="Scaffold Erector Training: Lesson 1")
fr = Frame(22 * mm, 18 * mm, W - 44 * mm, H - 40 * mm, id="f")
doc.addPageTemplates([PageTemplate("cover", [fr], onPage=cover), PageTemplate("body", [fr], onPage=page)])

s = [NextPageTemplate("body"), PageBreak()]
# Welcome
s += [Paragraph("WELCOME", EY), Paragraph("Meet your instructor", H1)]
t = Table([[img("i_helmet.png", 34), [Paragraph("<font name='I-Bold'>Sipho, your site instructor.</font> Welcome to the team. Over this course we'll give you the knowledge and skills to put up, use and take down scaffolding the safe way, so that you and everyone around you goes home in one piece at the end of every shift.", B)]]], colWidths=[40 * mm, 126 * mm])
t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0)])); s += [t, Spacer(1, 6)]
s += [callout("How to use this workbook", ["Watch the Lesson 1 video (about 3 minutes).", "Work through the six sections in order. Each ends with a key point.",
      "Complete the <font name='I-Bold'>Check your knowledge</font> quiz. Answers are on the last page.", "Keep this workbook. You'll use the scaffold diagram again in Module 1."])]
s += [Paragraph("By the end of this lesson you will be able to:", H2)]
s += bullets(["Explain why scaffold erectors carry responsibility for everyone on site.", "Name the main laws and standards that apply to scaffolding work.",
              "Identify the ten basic parts of a tube-and-fitting scaffold.", "Describe the main hazards: falls, collapse and falling objects.",
              "Recognise who must be competent before a scaffold is erected or used.", "Explain the scaffold tag system."])
s += [PageBreak()]

# Course map
s += [Paragraph("COURSE MAP", EY), Paragraph("Five modules. One safe scaffold.", H1),
      Paragraph("This course is split into five short modules. Lesson 1 is the overview you need before you start any of them.", B), Spacer(1, 4)]
mods = [("01", "Know your scaffold", "Components, scaffold types and how loads travel to the ground.", "i_parts.png"),
        ("02", "Solid foundations", "Ground conditions, sole boards, base plates and levelling.", "i_base.png"),
        ("03", "Erecting safely", "Sequence of work, bracing, ties and loading the platform.", "i_erect.png"),
        ("04", "Working at height", "Guardrails, harnesses, fall protection plans and rescue.", "i_harness.png"),
        ("05", "Inspect, tag, dismantle", "Handover inspections, the tag system and safe strip-down.", "i_tag.png")]
rows = []
for n, t1, t2, ic in mods:
    rows.append([Paragraph(f"<font name='I-Black' size=30>{n}</font>", ParagraphStyle('n', parent=B, leading=32)), img(ic, 17),
                 [Paragraph(f"<font name='I-Bold' size=12>{t1}</font>", B), Paragraph(t2, ParagraphStyle('d', parent=B, textColor=GR, spaceAfter=0))]])
t = Table(rows, colWidths=[24 * mm, 24 * mm, 118 * mm])
t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LINEBELOW", (0, 0), (-1, -1), .6, colors.HexColor("#D0D0D0")), ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]))
s += [t, Spacer(1, 10), Paragraph("This overview has three parts: <font name='I-Bold'>(1)</font> the impact of scaffold accidents, <font name='I-Bold'>(2)</font> the legal requirements and <font name='I-Bold'>(3)</font> an overview of scaffold hazards.", B), PageBreak()]

# Section 1
s += head(1, "Responsibility", "Everyone stands on your work")
s += [Paragraph("A scaffold is a temporary structure, but the people who use it trust it completely. Bricklayers, painters, electricians and inspectors will all step onto a platform you built without checking every clip. That is why the scaffold erector carries responsibility not only for themselves, but for every person who uses or walks beneath the scaffold.", B),
      Paragraph("Safe scaffolding comes from three things working together:", B)]
s += [grid([["Knowledge", "Behaviour", "Equipment"], ["Knowing the parts, the rules and the correct sequence of work.", "Following the plan, never taking shortcuts, and stopping when something is wrong.", "Using sound, inspected components and the right PPE every time."]], [55.3, 55.3, 55.3])]
s += [callout("Remember", ["Your workmanship is your workmates' safety.", "If you are not sure, stop and ask. A scaffold can always wait; a life cannot be replaced."], "warn"), PageBreak()]

# Section 2 law
s += head(2, "The law", "What the law expects")
s += [Paragraph("In South Africa, scaffolding work falls under the <font name='I-Bold'>Occupational Health and Safety Act (Act 85 of 1993)</font> and the <font name='I-Bold'>Construction Regulations, 2014</font>. Other countries have similar laws; always follow the rules that apply on your site.", B)]
s += [grid([["Requirement", "What it means for you"],
            ["Construction Regulations: scaffolding", "Scaffolds must be erected, altered, inspected and dismantled under the supervision of a competent person."],
            ["Construction Regulations: fall protection", "Work at height needs a written fall protection plan, and workers must be trained in it."],
            ["SANS 10085 (design, erection, use and inspection of access scaffolding)", "The national standard for how scaffolds are designed, put up, used and checked."],
            ["Inspections", "A competent person inspects the scaffold before first use, regularly while in use, and after bad weather or alterations."],
            ["Right to refuse", "Workers may refuse dangerous work and must report unsafe conditions."]], [60, 106])]
s += [callout("Check your site", ["Ask your supervisor for the site's fall protection plan and scaffold register before you start work."]), PageBreak()]

# Section 3 parts
s += head(3, "Components", "Know the parts")
s += [Paragraph("Every tube-and-fitting scaffold is built from the same basic parts. Learn their names now; you'll use them every day.", B), img("diagram.png", 128), Spacer(1, 4)]
s += [grid([["Part", "Job"], ["Sole board &amp; base plate", "Spread the load into the ground and stop the standards sinking."], ["Standard", "Vertical tube that carries the load down to the base."],
            ["Ledger", "Horizontal tube along the length, joining the standards."], ["Bracing", "Diagonal tube that stops the scaffold swaying or collapsing sideways."],
            ["Tie", "Fixes the scaffold to the building so it cannot fall away."], ["Platform boards", "The working surface. Must be fully boarded and secured."],
            ["Guardrail, mid rail &amp; toe board", "Edge protection that stops people and materials falling."]], [52, 114])]
s += [PageBreak()]

# Section 4 hazards
s += head(4, "Hazards", "The three big dangers")
hz = [("FALLS FROM HEIGHT", "Missing guardrails, gaps in boards, climbing the frame instead of a ladder, or working without fall protection.", RED),
      ("SCAFFOLD COLLAPSE", "Soft or uneven ground, missing ties or bracing, overloading the platform, or removing parts without permission.", Y),
      ("FALLING OBJECTS", "Tools, fittings and materials dropped from the platform onto people below, often because toe boards or nets are missing.", INK)]
rows = [[Table([[""]], colWidths=[5 * mm], rowHeights=[24 * mm], style=[("BACKGROUND", (0, 0), (-1, -1), c)]), [Paragraph(f"<font name='I-Black'>{a}</font>", B), Paragraph(b, B)]] for a, b, c in hz]
t = Table(rows, colWidths=[9 * mm, 157 * mm]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOTTOMPADDING", (0, 0), (-1, -1), 10), ("LEFTPADDING", (0, 0), (0, -1), 0)]))
s += [t, Paragraph("Who is at risk?", H2)]
s += bullets(["Erectors, especially while the scaffold is incomplete.", "Other trades working on the platform.", "Workers and members of the public walking below or next to the scaffold.", "New and young workers who have not yet learned to spot the danger."])
s += [callout("Key point", ["Falls from height are one of the leading causes of death in construction worldwide. Almost every one of them is preventable."], "stop"), PageBreak()]

# Section 5 competence & PPE
s += head(5, "People & PPE", "Competence and protective equipment")
s += [Paragraph("Only trained people may erect, alter or dismantle a scaffold. A <font name='I-Bold'>competent person</font> is someone with the knowledge, training, experience and qualifications for the specific work, appointed in writing.", B), Paragraph("Minimum PPE for scaffold work", H2)]
s += [grid([["Item", "Why"], ["Hard hat (with chin strap at height)", "Protects against falling objects and bumps."], ["Full-body harness &amp; lanyard", "Arrests a fall when edge protection is not yet in place."],
            ["Safety boots", "Grip on boards, protection from dropped fittings."], ["Gloves", "Protect hands from sharp tube ends and pinch points."], ["High-visibility vest", "Makes you visible to plant and vehicles."], ["Tool lanyards", "Stop spanners and levels falling on people below."]], [62, 104])]
s += [PageBreak()]

# Section 6 tags
s += head(6, "Inspection", "Read the tag before you climb")
s += [Paragraph("Every scaffold access point carries a tag that tells you whether it is safe to use. Read it every time. Colours can differ by company, but this is the common system:", B)]
tags = [("GREEN", "Safe to use. Inspected and signed by a competent person, with date.", GRN), ("YELLOW", "Use with caution. Modified or with special conditions (e.g. harness required).", Y), ("RED", "Do not use. Incomplete, unsafe or being erected/dismantled.", RED)]
rows = [[Table([[Paragraph(f"<font name='I-Black' color='{'#111111' if c == Y else '#FFFFFF'}'>{a}</font>", B)]], colWidths=[30 * mm], rowHeights=[16 * mm], style=[("BACKGROUND", (0, 0), (-1, -1), c), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]), Paragraph(b, B)] for a, b, c in tags]
t = Table(rows, colWidths=[36 * mm, 130 * mm]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BOTTOMPADDING", (0, 0), (-1, -1), 8), ("LEFTPADDING", (0, 0), (0, -1), 0)]))
s += [t, callout("No tag, no climb", ["A missing tag means the scaffold has not been cleared. Treat it as RED.", "Never remove or change a tag unless you are the appointed competent person."], "stop")]
s += [callout("Lesson summary", ["Erectors are responsible for everyone who uses or passes the scaffold.", "The OHS Act, the Construction Regulations and SANS 10085 set the rules.",
      "Know the ten basic parts and what each one does.", "The three big dangers: falls, collapse and falling objects.", "Only competent, trained people erect scaffolds, and always with the right PPE.", "Green = safe, yellow = caution, red or no tag = do not use."]), PageBreak()]

# Quiz
s += [Paragraph("ASSESSMENT", EY), Paragraph("Check your knowledge", H1), Paragraph("Circle the correct answer.", B)]
Q = [("Which part fixes the scaffold to the building?", ["Ledger", "Tie", "Sole board", "Toe board"]),
     ("What is the job of the sole board and base plate?", ["Hold tools", "Spread the load into the ground", "Stop people falling", "Join two standards"]),
     ("What are the three big scaffold dangers?", ["Noise, dust, heat", "Falls, collapse, falling objects", "Rain, wind, sun", "Fatigue, stress, boredom"]),
     ("Who may erect, alter or dismantle a scaffold?", ["Anyone on site", "Only the client", "Trained workers under a competent person", "Only the architect"]),
     ("The toe board mainly prevents…", ["Materials falling off the platform", "The scaffold sinking", "Rust", "Sideways sway"]),
     ("A scaffold has no tag. What do you do?", ["Use it carefully", "Treat it as RED and do not use it", "Add your own tag", "Climb the outside"]),
     ("Which document sets out how falls at height will be prevented on site?", ["Delivery note", "Fall protection plan", "Timesheet", "Material list"]),
     ("True or false: you may remove a guardrail to pass materials up, as long as you are quick.", ["True", "False"])]
for i, (q, o) in enumerate(Q, 1):
    s.append(KeepTogether([Paragraph(f"<font name='I-Bold'>{i}. {q}</font>", B)] + [Paragraph(f"{'abcd'[j]})  {x}", BL) for j, x in enumerate(o)] + [Spacer(1, 4)]))
s += [Paragraph("Reflect", H2), Paragraph("Walk past a scaffold on your site. Write down two things you noticed that are safe, and one thing you would report:", B)]
for _ in range(3): s += [Spacer(1, 13), Table([[""]], colWidths=[166 * mm], style=[("LINEBELOW", (0, 0), (-1, -1), .6, GR)])]
s += [PageBreak(), Paragraph("ANSWERS", EY), Paragraph("Answer key", H1)]
ans = ["b: Tie", "b: Spread the load into the ground", "b: Falls, collapse, falling objects", "c: Trained workers under a competent person", "a: Materials falling off the platform",
       "b: Treat it as RED and do not use it", "b: Fall protection plan", "False: only a competent person may alter a scaffold, and edge protection must be replaced at once."]
s += [grid([[str(i), a] for i, a in enumerate(ans, 1)], [12, 154], header=False)]
s += [Spacer(1, 12), callout("Lesson 1 complete", ["Next: <font name='I-Bold'>Module 01: Know your scaffold</font>. Bring this workbook and your PPE."], "warn"),
      Paragraph("This workbook is a training aid. It does not replace site-specific induction, the scaffold design or the advice of your appointed competent person.", CAP)]
doc.build(s)
