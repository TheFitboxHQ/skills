import sys, os, subprocess, json
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from assets import font, INK, Y, PAPER, GREY, RED

A, OUT = sys.argv[1], sys.argv[2]
W, H = 1920, 1080
GRN = (40, 160, 70)
os.makedirs(f"{A}/v", exist_ok=True)

def stripes(d, y0, y1, w=36):
    d.rectangle([0, y0, W, y1], fill=Y)
    for x in range(-(y1 - y0), W, w * 2):
        d.polygon([(x, y1), (x + w, y1), (x + w + (y1 - y0), y0), (x + (y1 - y0), y0)], fill=INK)

def base(dark=False):
    im = Image.new("RGB", (W, H), INK if dark else PAPER); d = ImageDraw.Draw(im)
    stripes(d, 0, 28); stripes(d, H - 14, H)
    return im, d

def paste(im, path, box):
    x, y, w, h = box; p = Image.open(path); r = min(w / p.width, h / p.height)
    p = p.resize((int(p.width * r), int(p.height * r))); im.paste(p, (x, y))

def eyebrow(d, t, dark=False): d.text((120, 110), t.upper(), font=font("Bold", 30), fill=Y if dark else GREY)
def title(d, lines, y=160, dark=False, size=88):
    for i, l in enumerate(lines): d.text((120, y + i * int(size * 1.1)), l, font=font("Black", size), fill=PAPER if dark else INK)
def body(d, lines, y, x=120, size=40, fill=INK):
    for i, l in enumerate(lines): d.text((x, y + i * int(size * 1.5)), l, font=font("Regular", size), fill=fill)

slides = []
def S(fn, text): slides.append((fn, text))

def s1():
    im, d = base(True); paste(im, f"{A}/diagram_plain.png", (1050, 220, 760, 780))
    eyebrow(d, "Scaffold erector training · Lesson 01", True); title(d, ["Built to hold.", "Built to last."], 200, True, 110)
    body(d, ["Introduction & overview"], 500, size=44, fill=(200, 200, 200)); return im
S(s1, "Welcome to scaffold erector training. This is lesson one: the introduction and overview.")
def s2():
    im, d = base(); paste(im, f"{A}/i_helmet.png", (120, 220, 300, 300))
    eyebrow(d, "Your instructor"); d.text((480, 250), "Sipho", font=font("Black", 110), fill=INK)
    body(d, ["Your site instructor"], 390, x=480, size=44, fill=GREY)
    body(d, ["Put it up. Use it. Take it down.", "The safe way, every shift."], 640, size=56); return im
S(s2, "Hi, I'm Sipho, your site instructor. My team and I will give you the knowledge and skills to put up, use, and take down scaffolding the safe way, so that everyone goes home safe at the end of every shift.")
def s3():
    im, d = base(); eyebrow(d, "Course map"); title(d, ["Five modules. One safe scaffold."], 150, size=76)
    mods = [("01", "Know your scaffold", "parts"), ("02", "Solid foundations", "base"), ("03", "Erecting safely", "erect"), ("04", "Working at height", "harness"), ("05", "Inspect, tag, dismantle", "tag")]
    for i, (n, t, ic) in enumerate(mods):
        x = 120 + i * 345; paste(im, f"{A}/i_{ic}.png", (x, 360, 300, 300))
        d.text((x, 690), n, font=font("Black", 72), fill=INK); d.text((x, 790), t, font=font("Bold", 32), fill=INK)
    return im
S(s3, "The course covers five modules. One: know your scaffold. Two: solid foundations. Three: erecting safely. Four: working at height. And five: inspect, tag, and dismantle. Before we begin, here's a short overview.")
def s4():
    im, d = base(); eyebrow(d, "Section 1 · Responsibility"); title(d, ["Everyone stands", "on your work."])
    for i, (h, t) in enumerate([("Knowledge", "Parts, rules, sequence"), ("Behaviour", "No shortcuts. Stop if unsure."), ("Equipment", "Inspected parts, right PPE")]):
        x = 120 + i * 580; d.rectangle([x, 520, x + 540, 820], fill=(242, 242, 240)); d.rectangle([x, 520, x + 12, 820], fill=Y)
        d.text((x + 50, 570), h, font=font("Black", 52), fill=INK); d.text((x + 50, 670), t, font=font("Regular", 34), fill=INK)
    return im
S(s4, "A scaffold is temporary, but the people who use it trust it completely. Other trades will step onto a platform you built without checking every clip. So the erector is responsible for everyone who uses the scaffold, or walks beneath it. Safe scaffolding comes from knowledge, behaviour, and equipment working together.")
def s5():
    im, d = base(True); eyebrow(d, "Section 2 · The law", True); title(d, ["What the law expects."], dark=True)
    rows = ["OHS Act 85 of 1993", "Construction Regulations, 2014", "SANS 10085 access scaffolding", "Competent person supervises", "Written fall protection plan"]
    for i, r in enumerate(rows):
        y = 380 + i * 120; d.rectangle([120, y + 18, 150, y + 48], fill=Y); d.text((190, y), r, font=font("Bold", 52), fill=PAPER)
    return im
S(s5, "In South Africa, scaffolding falls under the Occupational Health and Safety Act, and the Construction Regulations of 2014, with SANS ten-oh-eight-five as the national standard. Scaffolds must be erected, altered, and dismantled under the supervision of a competent person, and work at height needs a written fall protection plan.")
def s6():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im); stripes(d, 0, 28)
    paste(im, f"{A}/diagram.png", (500, 60, 1300, 1000)); d.text((120, 110), "SECTION 3 · COMPONENTS", font=font("Bold", 30), fill=GREY)
    d.text((120, 160), "Know", font=font("Black", 96), fill=INK); d.text((120, 265), "the parts.", font=font("Black", 96), fill=INK); return im
S(s6, "Every tube and fitting scaffold uses the same basic parts. Sole boards and base plates spread the load. Standards carry it down. Ledgers join the standards. Bracing stops the sway. Ties fix the scaffold to the building. And guardrails, mid rails, and toe boards stop people and materials from falling.")
def s7():
    im, d = base(); eyebrow(d, "Section 4 · Hazards"); title(d, ["The three big dangers."])
    for i, (h, t, c) in enumerate([("Falls from height", "Missing rails, gaps, no harness", RED), ("Scaffold collapse", "Soft ground, missing ties, overload", Y), ("Falling objects", "Dropped tools and fittings", INK)]):
        y = 400 + i * 190; d.rectangle([120, y, 150, y + 140], fill=c)
        d.text((200, y + 5), h, font=font("Black", 60), fill=INK); d.text((200, y + 85), t, font=font("Regular", 38), fill=GREY)
    return im
S(s7, "There are three big dangers on a scaffold: falls from height, scaffold collapse, and falling objects. Falls from height are one of the leading causes of death in construction worldwide, and almost every one of them is preventable.")
def s8():
    im, d = base(); eyebrow(d, "Section 5 · People and PPE"); title(d, ["Competent people.", "Proper PPE."])
    for i, t in enumerate(["Hard hat", "Full-body harness", "Safety boots", "Gloves", "Hi-vis vest", "Tool lanyards"]):
        x = 120 + (i % 3) * 580; y = 520 + (i // 3) * 170
        d.rectangle([x, y, x + 540, y + 130], outline=INK, width=4); d.text((x + 40, y + 38), t, font=font("Bold", 46), fill=INK)
    return im
S(s8, "Only trained people may erect, alter, or dismantle a scaffold, under a competent person appointed in writing. Always wear your hard hat, full body harness, safety boots, gloves, high visibility vest, and use tool lanyards at height.")
def s9():
    im, d = base(True); eyebrow(d, "Section 6 · Inspection", True); title(d, ["No tag, no climb."], dark=True)
    for i, (c, t, tc) in enumerate([(GRN, "GREEN", PAPER), (Y, "YELLOW", INK), (RED, "RED", PAPER)]):
        x = 120 + i * 580; d.rectangle([x, 420, x + 540, 760], fill=c); d.text((x + 50, 470), t, font=font("Black", 80), fill=tc)
        d.text((x + 50, 620), ["Safe to use", "Use with caution", "Do not use"][i], font=font("Bold", 44), fill=tc)
    body(d, ["No tag? Treat it as red."], 840, size=48, fill=Y); return im
S(s9, "Read the scaffold tag every time you climb. Green means safe to use. Yellow means use with caution, under special conditions. Red means do not use. And if there's no tag at all, treat it as red.")
def s10():
    im, d = base(True); eyebrow(d, "Lesson 01 complete", True); title(d, ["Well done."], 200, True, 130)
    body(d, ["Next: Module 01 · Know your scaffold", "Complete the quiz in your workbook."], 470, size=48, fill=(210, 210, 210)); return im
S(s10, "That brings us to the end of lesson one. Well done. Complete the quiz in your workbook, and I'll see you in module one: know your scaffold.")

segs = []
for i, (fn, text) in enumerate(slides):
    png = f"{A}/v/s{i:02d}.png"; mp3 = f"{A}/v/s{i:02d}.mp3"; mp4 = f"{A}/v/s{i:02d}.mp4"
    fn().save(png)
    subprocess.run(["edge-tts", "--voice", "en-ZA-LukeNeural", "--rate=-5%", "--text", text, "--write-media", mp3], check=True, capture_output=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True).stdout) + 0.9
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-i", mp3, "-filter_complex",
                    f"[0:v]scale=2112:1188,zoompan=z='1+0.04*on/({dur}*30)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,fade=t=in:st=0:d=0.4,fade=t=out:st={dur-0.4}:d=0.4[v];[1:a]apad,atrim=0:{dur}[a]",
                    "-map", "[v]", "-map", "[a]", "-t", str(dur), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", mp4], check=True)
    segs.append(mp4)
open(f"{A}/v/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{A}/v/list.txt", "-c", "copy", OUT], check=True)
