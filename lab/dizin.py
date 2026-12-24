#!/usr/bin/env python3
"""lab/arama.json dosyasını üretir: lab'daki aramanın okuduğu dizin.

Menüdeki (lab/menu.json) her ders, not ve video sayfası bölümlerine ayrılır; "questions" altındaki
soru dosyalarının her sorusu bir satır olur. Satır: [sayfa başlığı, bölüm başlığı, lab adresi, metin].
İçerik değişince çalıştır: python3 lab/dizin.py
"""
import html
import json
import pathlib
import re
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent


def text(source):
    """HTML'den ekranda okunan metin."""
    source = re.sub(r"<!--.*?-->|<(script|style|svg)\b.*?</\1>", " ", source, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", source)).split())


def anchor(title):
    """Not başlığının lab'daki id'si; lab/assets/reader.js aynı kuralla üretir."""
    plain = unicodedata.normalize("NFD", title.replace("I", "ı").replace("İ", "i").lower())
    plain = "".join(c for c in plain if not unicodedata.combining(c)).replace("ı", "i")
    return re.sub(r"[^a-z0-9]+", "-", plain).strip("-")


def html_sections(source):
    source = re.sub(r"<script\b.*?</script>", " ", source, flags=re.S)
    for n, part in enumerate(re.findall(r"<section\b.*?</section>", source, re.S), 1):
        found = re.match(r'<section\b[^>]*\bid="([^"]+)"', part)
        title = re.search(r"<h2\b.*?</h2>", part, re.S)
        yield found[1] if found else f"s{n}", text(title[0]) if title else "", text(part.replace(title[0], "", 1) if title else part)


def note_sections(source):
    source = re.sub(r"<!--.*?-->", " ", source, flags=re.S)
    for part in re.split(r"^(?=## )", source, flags=re.M)[1:]:
        title, _, body = part.partition("\n")
        if not re.sub(r"^#.*$", "", body, flags=re.M).strip():
            continue  # doldurulmamış not şablonu; lab da göstermez
        title = re.sub(r"[*`]|^\W+", "", title.split(" · ")[0].replace("## ", "", 1))
        body = re.sub(r"\]\([^)]*\)", " ", body)
        yield anchor(title), title.strip(), " ".join(re.sub(r"[*`|#>\[\]]|-{3,}", " ", body).split())


def rows(menu):
    for part in menu["parts"]:
        for item in part["items"]:
            file = f"lab/{item['slug']}.html" if "slug" in item else item.get("file", "")
            if not file.endswith((".md", ".html")):
                continue
            page = item.get("page") or (f"?konu={item['slug']}" if "slug" in item else f"?not={file}")
            source = (ROOT / file).read_text(encoding="utf-8")
            for id_, title, body in (note_sections if file.endswith(".md") else html_sections)(source):
                yield [item["title"], title, f"{page}#{id_}", body]
    for file in menu.get("questions", []):
        for q in json.loads((ROOT / file).read_text(encoding="utf-8"))["questions"]:
            yield ["Soru", q["stem"], f"quiz-havuzu.html#{q['id']}", " · ".join(q["options"])]


found = list(rows(json.loads((HERE / "menu.json").read_text(encoding="utf-8"))))
(HERE / "arama.json").write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in found) + "\n]\n", encoding="utf-8")
print(f"arama dizini: {len(found)} bölüm ve soru")
