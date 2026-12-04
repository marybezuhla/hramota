#!/usr/bin/env python3
"""Writes the invented demo documents for the store screenshots into app/src/debug/assets/demo/<lang>/,
with a cover picture for each (cover-<file>.png). Every text, name and number here is made up.

    python3 scripts/screenshots/make_demo.py      (needs python-docx, openpyxl, python-pptx, reportlab, Pillow
                                                   and LibreOffice for the covers of the office files)
The files are committed, so the screenshot workflow does not need any of this."""
import io, os, shutil, subprocess, sys, tempfile, zipfile
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OUT = os.path.join(ROOT, "app", "src", "debug", "assets", "demo")
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

T = {
 "uk": dict(
  book_title="Сад над рікою", book_author="Ганна Верес",
  chapters=[
   ("Розділ перший. Весна", [
    "Того року весна прийшла рано, і сад над рікою прокинувся за одну ніч. Зранку Оксана вийшла на ґанок і не впізнала двору: старі яблуні стояли в білому, наче хтось накинув на них легку хустку.",
    "Дід Павло вже порався біля вуликів. Він казав, що бджоли знають про весну раніше за людей, і цього разу вони не помилилися. Над квітами стояв тихий рівний гул.",
    "— Подивись, — сказав він, не обертаючись. — Цього року буде добрий мед. Коли яблуня цвіте так густо, літо не підведе.",
    "Оксана спустилася стежкою до ріки. Вода ще була холодна й каламутна після повені, але на мілині вже грілися перші жаби. Із того берега чути було, як хтось лагодить човен.",
    "Вона сіла на поваленого вербового стовбура й розгорнула зошит. Минулої осені вона пообіцяла собі записувати все, що відбувається в саду: коли зацвітають дерева, коли прилітають шпаки, коли достигають перші вишні.",
    "Перший запис був короткий: «Сьомого квітня. Яблуні в цвіту. Дід каже, що мед буде добрий». Вона подумала й дописала: «Ріка висока. Пахне мокрою землею».",
    "Коли сонце піднялося вище, з села прибігла Марійка, молодша сестра. Вона несла в кошику хліб і глечик молока, а в кишені фартушка ховала жменю насіння соняшника для горобців.",
    "Удвох вони обійшли весь сад, від старої груші біля хвіртки до молодих вишень над урвищем. Марійка рахувала дерева вголос і щоразу збивалася, бо відволікалася на метеликів.",
   ]),
   ("Розділ другий. Літо", [
    "Літо видалося спекотним. Удень сад стояв нерухомо, і лише ввечері з ріки тягло прохолодою. Тоді всі виходили на подвір'я, сідали під грушею й довго говорили про все на світі.",
    "Дід розповідав, як колись, ще хлопцем, садив ці дерева разом із батьком. Тоді тут був пустир, порослий будяками, і сусіди сміялися, що на такій землі нічого не виросте.",
    "— А виросло, — усміхався він. — Земля любить, коли до неї приходять щодня. Не раз на рік, а щодня.",
    "Оксана записувала й це. Зошит уже був наполовину списаний: рецепти варення, назви сортів, малюнки листя, яке вона не могла розпізнати.",
    "У липні достигли вишні. Збирали їх усією родиною, з драбин і просто з землі, нахиляючи гілки. Марійка більше їла, ніж клала в кошик, і ніхто її не сварив.",
    "Увечері на кухні пахло цукром і кісточками. Мама варила варення у великому мідному тазі, а Оксана підписувала банки: «Вишня, липень» і малювала на кожній ягідку.",
   ]),
   ("Розділ третій. Осінь", [
    "Восени сад став золотим. Яблука падали вночі з глухим стуком, і зранку трава під деревами була всіяна ними, наче хтось розсипав намисто.",
    "Оксана перегорнула зошит від початку до кінця й зрозуміла, що в ньому вмістився цілий рік. Не лише сад, а й усе, що було навколо: розмови, запахи, погода, сміх.",
   ]),
  ],
  remont_title="План ремонту кухні", remont_name="План ремонту кухні.docx",
  remont_intro="Ремонт плануємо на кінець травня. Мета: світла кухня, більше місця для зберігання й нова плита. Усі ціни орієнтовні, уточнити в магазині.",
  remont_steps_h="Порядок робіт", remont_steps=["Зняти старі шафки й вимкнути газ", "Вирівняти стіни й пофарбувати стелю", "Покласти плитку над робочою поверхнею", "Встановити нові шафки й плиту", "Прибрати й запросити сусідів на чай"],
  remont_cost_h="Кошторис", remont_cost_cols=["Що", "Кількість", "Ціна, грн"],
  remont_cost=[("Фарба для стелі", "2 банки", "1 400"), ("Плитка", "4 м²", "3 200"), ("Шафки", "5 шт.", "18 500"), ("Плита", "1 шт.", "14 900"), ("Разом", "", "38 000")],
  lease_name="Договір оренди (чернетка).docx", lease_title="Договір оренди квартири",
  lease_author="Олена Коваль",
  lease_body=["Орендодавець передає, а Орендар приймає у тимчасове користування квартиру за адресою, зазначеною в додатку 1.",
              "Строк оренди становить дванадцять місяців з дня підписання цього договору.",
              "Орендна плата сплачується щомісяця до десятого числа на рахунок Орендодавця."],
  lease_inserted=" Комунальні послуги оплачує Орендар окремо.",
  lease_comments=["Уточнити номер квартири в додатку", "Може, до п'ятнадцятого числа?"],
  budget_name="Бюджет на місяць.xlsx", budget_sheet="Листопад", budget_head=["Стаття", "План", "Факт"],
  budget_rows=[("Продукти", 9000, 8650), ("Комунальні", 3200, 3480), ("Транспорт", 1500, 1240), ("Гуртки дітей", 2400, 2400), ("Подарунки", 1000, 650)],
  budget_total="Разом",
  pres_name="Бджоли в нашому саду.pptx", pres_title="Бджоли в нашому саду", pres_sub="Шкільний проєкт, 5-Б клас",
  pres_slides=[("Чому бджоли важливі", ["Запилюють яблуні, вишні й груші", "Без них урожай менший утричі", "Одна бджола відвідує сотні квітів за день"]),
               ("Що ми спостерігали", ["Квітень: перші бджоли на абрикосі", "Травень: найбільше роботи на яблунях", "Червень: збирали перший мед"])],
  pdf_name="Пам'ятка туриста.pdf", pdf_title="Пам'ятка туриста",
  pdf_lines=["Перед походом", "• Перевірте прогноз погоди й повідомте рідним маршрут.", "• Візьміть воду, ліхтарик, аптечку й заряджений телефон.", "• Взуття має бути розношене, а наплічник легким.",
             "У лісі", "• Не сходьте з позначеної стежки.", "• Вогонь розпалюйте лише в дозволених місцях.", "• Сміття забирайте з собою.",
             "Якщо заблукали", "• Зупиніться й не панікуйте.", "• Зателефонуйте 112 і опишіть, що бачите навколо."],
  shelves=["Дім", "Читання"],
 ),
 "en": dict(
  book_title="The Garden above the River", book_author="Hanna Veres",
  chapters=[
   ("Chapter One. Spring", [
    "That year spring came early, and the garden above the river woke up in a single night. In the morning Oksana stepped onto the porch and did not recognise the yard: the old apple trees stood in white, as if someone had thrown a light shawl over them.",
    "Grandpa Pavlo was already busy by the hives. He said bees know about spring before people do, and this time they were right. A quiet, even hum hung over the blossom.",
    "“Look,” he said without turning round. “The honey will be good this year. When the apple trees flower this thickly, summer never lets you down.”",
    "Oksana walked down the path to the river. The water was still cold and muddy after the flood, but the first frogs were already warming themselves in the shallows. From the far bank came the sound of someone mending a boat.",
    "She sat on a fallen willow trunk and opened her notebook. Last autumn she had promised herself to write down everything that happened in the garden: when the trees flowered, when the starlings came back, when the first cherries ripened.",
    "The first entry was short: “Seventh of April. Apple trees in flower. Grandpa says the honey will be good.” She thought for a moment and added: “The river is high. It smells of wet earth.”",
    "When the sun rose higher, Mariika, her younger sister, came running from the village. She carried bread and a jug of milk in a basket, and hid a handful of sunflower seeds for the sparrows in her apron pocket.",
    "Together they walked round the whole garden, from the old pear tree by the gate to the young cherries above the bank. Mariika counted the trees aloud and kept losing count, distracted by the butterflies.",
   ]),
   ("Chapter Two. Summer", [
    "The summer was hot. By day the garden stood still, and only in the evening did a cool breeze come up from the river. Then everyone came out into the yard, sat under the pear tree and talked for a long time about everything.",
    "Grandpa told how, as a boy, he had planted these trees with his father. Back then it was waste ground overgrown with thistles, and the neighbours laughed that nothing would ever grow there.",
    "“But it did,” he smiled. “The land likes you to come to it every day. Not once a year, every day.”",
    "Oksana wrote that down too. The notebook was already half full: jam recipes, names of apple varieties, drawings of leaves she could not identify.",
    "In July the cherries ripened. The whole family picked them, from ladders and from the ground, bending the branches down. Mariika ate more than she put in the basket, and nobody scolded her.",
    "In the evening the kitchen smelt of sugar and cherry stones. Mum made jam in the big copper pan, and Oksana labelled the jars, “Cherry, July”, drawing a little berry on each one.",
   ]),
   ("Chapter Three. Autumn", [
    "In autumn the garden turned golden. Apples fell in the night with a dull thud, and by morning the grass under the trees was strewn with them, as if someone had scattered a necklace.",
    "Oksana leafed through the notebook from beginning to end and understood that a whole year fitted inside it. Not just the garden, but everything around it: conversations, smells, the weather, laughter.",
   ]),
  ],
  remont_title="Kitchen renovation plan", remont_name="Kitchen renovation plan.docx",
  remont_intro="We plan the renovation for the end of May. The aim: a bright kitchen, more storage and a new cooker. All prices are estimates; check them in the shop.",
  remont_steps_h="Order of work", remont_steps=["Take down the old cupboards and turn off the gas", "Level the walls and paint the ceiling", "Tile the wall above the worktop", "Fit the new cupboards and the cooker", "Clean up and invite the neighbours for tea"],
  remont_cost_h="Estimate", remont_cost_cols=["Item", "Quantity", "Price, €"],
  remont_cost=[("Ceiling paint", "2 tins", "35"), ("Tiles", "4 m²", "80"), ("Cupboards", "5", "460"), ("Cooker", "1", "370"), ("Total", "", "945")],
  lease_name="Lease agreement (draft).docx", lease_title="Flat lease agreement",
  lease_author="Olena Koval",
  lease_body=["The Landlord lets and the Tenant takes for temporary use the flat at the address given in Annex 1.",
              "The lease runs for twelve months from the day this agreement is signed.",
              "The rent is paid monthly by the tenth day to the Landlord's account."],
  lease_inserted=" Utilities are paid by the Tenant separately.",
  lease_comments=["Check the flat number in the annex", "Maybe by the fifteenth?"],
  budget_name="Monthly budget.xlsx", budget_sheet="November", budget_head=["Item", "Plan", "Actual"],
  budget_rows=[("Groceries", 450, 432), ("Utilities", 160, 174), ("Transport", 75, 62), ("Children's clubs", 120, 120), ("Gifts", 50, 32)],
  budget_total="Total",
  pres_name="Bees in our garden.pptx", pres_title="Bees in our garden", pres_sub="School project, class 5B",
  pres_slides=[("Why bees matter", ["They pollinate apple, cherry and pear trees", "Without them the harvest is three times smaller", "One bee visits hundreds of flowers a day"]),
               ("What we saw", ["April: the first bees on the apricot", "May: the busiest time on the apple trees", "June: we collected the first honey"])],
  pdf_name="Hiking checklist.pdf", pdf_title="Hiking checklist",
  pdf_lines=["Before you go", "• Check the forecast and tell someone your route.", "• Take water, a torch, a first-aid kit and a charged phone.", "• Wear broken-in shoes and keep your rucksack light.",
             "In the forest", "• Stay on the marked path.", "• Light fires only where it is allowed.", "• Take your rubbish home.",
             "If you are lost", "• Stop and stay calm.", "• Call 112 and describe what you see around you."],
  shelves=["Home", "Reading"],
 ),
}

# ---------- covers ----------
def font(path, size): return ImageFont.truetype(path, size)

def wrap(draw, text, f, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        t = (line + " " + w).strip()
        if draw.textlength(t, font=f) <= width: line = t
        else: lines.append(line); line = w
    if line: lines.append(line)
    return lines

def book_cover(title, author):
    W, H = 600, 900
    im = Image.new("RGB", (W, H), (34, 70, 58))
    d = ImageDraw.Draw(im)
    # a quiet landscape: sky, a hill with an orchard, the river
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(236 - 60 * t), int(226 - 50 * t), int(200 - 40 * t)))
    d.ellipse([-200, 520, 800, 1100], fill=(92, 132, 84))
    d.rectangle([0, 760, W, H], fill=(70, 120, 150))
    for i, x in enumerate(range(60, 560, 90)):
        y = 560 + (i % 2) * 20
        d.rectangle([x + 18, y + 40, x + 26, y + 90], fill=(96, 70, 48))
        d.ellipse([x - 20, y - 20, x + 64, y + 56], fill=(250, 246, 240))
        d.ellipse([x - 4, y - 34, x + 50, y + 24], fill=(244, 228, 232))
    d.ellipse([440, 90, 520, 170], fill=(250, 214, 120))
    tf, af = font(SERIF, 62), font(SERIF, 34)
    y = 180
    for line in wrap(d, title, tf, W - 100):
        d.text(((W - d.textlength(line, font=tf)) / 2, y), line, font=tf, fill=(40, 52, 44)); y += 76
    d.text(((W - d.textlength(author, font=af)) / 2, 90), author, font=af, fill=(70, 80, 70))
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()

def page_cover(png_path):
    """The first page (rendered by LibreOffice) as the shelf cover, as Hramota makes it: 240 wide."""
    im = Image.open(png_path).convert("RGB")
    w = 240; h = max(1, min(600, int(w * im.height / im.width)))
    b = io.BytesIO(); im.resize((w, h), Image.LANCZOS).save(b, "PNG"); return b.getvalue()

def render_first_page(path, tmp):
    subprocess.run(["soffice", "--headless", "--convert-to", "png", "--outdir", tmp, path], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return os.path.join(tmp, os.path.splitext(os.path.basename(path))[0] + ".png")

# ---------- documents ----------
def make_epub(path, lang, L):
    chapters = L["chapters"]
    cover = book_cover(L["book_title"], L["book_author"])
    def xhtml(title, paras):
        body = "".join(f"<p>{p}</p>" for p in paras)
        return (f'<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" xml:lang="{lang}" lang="{lang}">'
                f"<head><title>{title}</title></head><body><h2>{title}</h2>{body}</body></html>")
    with zipfile.ZipFile(path, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>', compress_type=zipfile.ZIP_DEFLATED)
        items, spine, nav = [], [], []
        for i, (t, ps) in enumerate(chapters, 1):
            z.writestr(f"OEBPS/ch{i}.xhtml", xhtml(t, ps), compress_type=zipfile.ZIP_DEFLATED)
            items.append(f'<item id="ch{i}" href="ch{i}.xhtml" media-type="application/xhtml+xml"/>'); spine.append(f'<itemref idref="ch{i}"/>')
            nav.append(f'<li><a href="ch{i}.xhtml">{t}</a></li>')
        z.writestr("OEBPS/cover.png", cover, compress_type=zipfile.ZIP_STORED)
        z.writestr("OEBPS/nav.xhtml", f'<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops"><head><title>{L["book_title"]}</title></head><body><nav epub:type="toc"><ol>{"".join(nav)}</ol></nav></body></html>', compress_type=zipfile.ZIP_DEFLATED)
        opf = (f'<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id">'
               f'<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">urn:uuid:hramota-demo-{lang}</dc:identifier>'
               f'<dc:title>{L["book_title"]}</dc:title><dc:creator>{L["book_author"]}</dc:creator><dc:language>{lang}</dc:language>'
               f'<meta property="dcterms:modified">2026-01-01T00:00:00Z</meta><meta name="cover" content="cover"/></metadata>'
               f'<manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>'
               f'<item id="cover" href="cover.png" media-type="image/png" properties="cover-image"/>{"".join(items)}</manifest>'
               f'<spine>{"".join(spine)}</spine></package>')
        z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
    return cover

def make_remont(path, L):
    from docx import Document
    from docx.shared import Pt
    d = Document()
    d.core_properties.author = ""; d.core_properties.last_modified_by = ""
    d.add_heading(L["remont_title"], 0)
    d.add_paragraph(L["remont_intro"])
    d.add_heading(L["remont_steps_h"], 1)
    for s in L["remont_steps"]: d.add_paragraph(s, style="List Number")
    d.add_heading(L["remont_cost_h"], 1)
    t = d.add_table(rows=1, cols=3); t.style = "Light Grid Accent 1"
    for i, c in enumerate(L["remont_cost_cols"]): t.rows[0].cells[i].text = c
    for row in L["remont_cost"]:
        cells = t.add_row().cells
        for i, v in enumerate(row): cells[i].text = v
    d.save(path)

def make_lease(path, L):
    from docx import Document
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    d = Document()
    d.core_properties.author = L["lease_author"]; d.core_properties.last_modified_by = L["lease_author"]
    d.add_heading(L["lease_title"], 1)
    paras = []
    for i, text in enumerate(L["lease_body"], 1): paras.append(d.add_paragraph(f"{i}. {text}"))
    # A tracked insertion by the author
    ins = OxmlElement("w:ins"); ins.set(qn("w:id"), "1"); ins.set(qn("w:author"), L["lease_author"]); ins.set(qn("w:date"), "2026-11-02T10:00:00Z")
    r = OxmlElement("w:r"); t = OxmlElement("w:t"); t.set(qn("xml:space"), "preserve"); t.text = L["lease_inserted"]; r.append(t); ins.append(r)
    paras[2]._p.append(ins)
    # Two comments
    d.add_comment(paras[0].runs, text=L["lease_comments"][0], author=L["lease_author"], initials="")
    d.add_comment(paras[2].runs, text=L["lease_comments"][1], author=L["lease_author"], initials="")
    # A template on the internet (never fetched by Hramota): the inspector warns about it
    sp = d.part._settings_part
    rid = sp.relate_to("https://templates.example.org/lease.dotx", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/attachedTemplate", is_external=True)
    at = OxmlElement("w:attachedTemplate"); at.set(qn("r:id"), rid); sp.element.insert(0, at)
    d.save(path)

def make_budget(path, L):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook(); ws = wb.active; ws.title = L["budget_sheet"]
    ws.append(L["budget_head"])
    for c in ws[1]: c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="E8E2D0")
    for row in L["budget_rows"]: ws.append(list(row))
    n = len(L["budget_rows"]) + 1
    ws.append([L["budget_total"], f"=SUM(B2:B{n})", f"=SUM(C2:C{n})"])
    for c in ws[n + 1]: c.font = Font(bold=True)
    ws.column_dimensions["A"].width = 22; ws.column_dimensions["B"].width = 12; ws.column_dimensions["C"].width = 12
    wb.save(path)

def make_pres(path, L):
    from pptx import Presentation
    p = Presentation()
    s = p.slides.add_slide(p.slide_layouts[0]); s.shapes.title.text = L["pres_title"]; s.placeholders[1].text = L["pres_sub"]
    for title, points in L["pres_slides"]:
        s = p.slides.add_slide(p.slide_layouts[1]); s.shapes.title.text = title
        tf = s.placeholders[1].text_frame; tf.text = points[0]
        for pt in points[1:]: tf.add_paragraph().text = pt
    p.save(path)

def make_pdf(path, L):
    from reportlab.lib.pagesizes import A5
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen import canvas
    pdfmetrics.registerFont(TTFont("Sans", SANS))
    c = canvas.Canvas(path, pagesize=A5); c.setTitle(L["pdf_title"]); c.setAuthor(""); c.setCreator(""); c.setProducer("")
    w, h = A5; y = h - 60
    c.setFont("Sans", 20); c.drawString(40, y, L["pdf_title"]); y -= 36
    for line in L["pdf_lines"]:
        if line.startswith("•"): c.setFont("Sans", 11); c.drawString(48, y, line); y -= 20
        else: y -= 8; c.setFont("Sans", 14); c.drawString(40, y, line); y -= 24
    c.save()

def main():
    for lang, L in T.items():
        d = os.path.join(OUT, lang)
        shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        book = os.path.join(d, L["book_title"] + ".epub")
        cover = make_epub(book, lang, L)
        Image.open(io.BytesIO(cover)).convert("RGB").resize((240, 360), Image.LANCZOS).save(os.path.join(d, "cover-" + os.path.basename(book) + ".png"))
        files = [(L["remont_name"], make_remont), (L["lease_name"], make_lease), (L["budget_name"], make_budget), (L["pres_name"], make_pres), (L["pdf_name"], make_pdf)]
        with tempfile.TemporaryDirectory() as tmp:
            for name, fn in files:
                p = os.path.join(d, name); fn(p, L)
                src = os.path.join(tmp, "x" + os.path.splitext(name)[1]); shutil.copy(p, src)
                with open(os.path.join(d, "cover-" + name + ".png"), "wb") as f: f.write(page_cover(render_first_page(src, tmp)))
        with open(os.path.join(d, "shelves.txt"), "w", encoding="utf-8") as f: f.write("\n".join(L["shelves"]) + "\n")
    print("written:", OUT)

if __name__ == "__main__":
    main()
