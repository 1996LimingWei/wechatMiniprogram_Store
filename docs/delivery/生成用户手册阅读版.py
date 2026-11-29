"""把交付手册 Markdown 转成客户可直接打开的 HTML / PDF / Word。

用法（在 docs/delivery 目录下）：
    python3 生成用户手册阅读版.py [文件名.md]

不传文件名时默认处理「陕铺商城管理后台用户手册.md」。
依赖：markdown-it-py、python-docx、pandoc、本机 Google Chrome（仅生成 PDF 用）。
"""

from html import escape
from pathlib import Path
import shutil
import subprocess
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from markdown_it import MarkdownIt

BASE_DIR = Path(__file__).resolve().parent
SOURCE = BASE_DIR / (sys.argv[1] if len(sys.argv) > 1 else "陕铺商城管理后台用户手册.md")
STEM = SOURCE.stem
HTML_PATH = BASE_DIR / f"{STEM}.html"
PDF_PATH = BASE_DIR / f"{STEM}.pdf"
DOCX_PATH = BASE_DIR / f"{STEM}.docx"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

CN_FONT = "微软雅黑"
EN_FONT = "Calibri"
CODE_FONT = "Consolas"

CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:24px}
body{margin:0;background:#f5f6f4;color:#242a26;font:16px/1.85 "PingFang SC","Microsoft YaHei",sans-serif}
a{color:#306849;text-underline-offset:3px}
a:hover{color:#174d2b}
.layout{max-width:1400px;margin:auto;display:grid;grid-template-columns:300px minmax(0,1fr);gap:32px;padding:32px 28px}
aside{position:sticky;top:24px;align-self:start;max-height:calc(100vh - 48px);overflow:auto;padding-right:8px}
.brand{font-size:26px;font-weight:700;color:#12281a;letter-spacing:.08em;margin:0}
.aside-label{margin:2px 0 18px;font-size:13px;color:#5d6b60}
nav ol{list-style:none;padding:0;margin:0}
nav ol ol{padding-left:12px}
nav li{border-bottom:1px solid #e6eae5}
nav a{display:block;padding:6px 4px;font-size:13.5px;line-height:1.6;text-decoration:none}
nav .sub a{font-size:13px;color:#4b5c50}
.tools{display:flex;gap:8px;margin-top:16px}
button{border:1px solid #b6c5b9;border-radius:5px;padding:7px 12px;background:#fff;color:#2b563b;font:inherit;font-size:13px;cursor:pointer}
main{min-width:0;background:#fff;padding:40px 52px 64px;border:1px solid #e0e6df;border-radius:8px}
h1,h2,h3,h4{color:#12281a;line-height:1.5}
h1{font-size:30px;margin:0 0 14px;padding-bottom:12px;border-bottom:2px solid #dbe6da}
h2{font-size:22px;margin:46px 0 16px;padding-top:18px;border-top:1px solid #e6ece4}
h3{font-size:17px;margin:26px 0 10px}
h4{font-size:15px;margin:20px 0 8px}
p{margin:12px 0}
li{margin:6px 0}
strong{color:#172c1d}
code{font:14px/1.6 Consolas,monospace;background:#edf3ed;padding:2px 5px;border-radius:3px;overflow-wrap:anywhere}
pre{background:#f6f8f5;border:1px solid #e2e8df;border-radius:6px;padding:14px 16px;overflow:auto}
pre code{background:none;padding:0;font-size:13px;white-space:pre}
blockquote{margin:16px 0;padding:10px 16px;background:#f3f7f2;border-left:3px solid #8db79a;color:#3e4b41}
blockquote p{margin:6px 0}
hr{border:0;border-top:1px solid #e2e8df;margin:32px 0}
table{border-collapse:collapse;width:100%;margin:18px 0 24px;font-size:14px;line-height:1.7}
th,td{border:1px solid #d5ded3;padding:9px 12px;text-align:left;vertical-align:top;overflow-wrap:anywhere}
th{background:#edf3ec;color:#192e20;font-weight:700}
tbody tr:nth-child(even){background:#fafcf9}
footer{margin-top:40px;border-top:1px solid #dce5d9;padding-top:14px;color:#607164;font-size:13px}
@media(max-width:1000px){
  .layout{display:block;padding:16px}
  aside{position:static;max-height:none;margin-bottom:18px}
  nav ol ol{columns:2;column-gap:18px}
  main{padding:26px 22px}
}
@media print{
  @page{size:A4;margin:16mm 15mm}
  body{background:#fff;font-size:10.5pt;line-height:1.7}
  .layout{display:block;padding:0;max-width:none}
  aside,footer,.tools{display:none}
  main{padding:0;border:0;border-radius:0}
  h1{font-size:20pt;break-before:page;break-after:avoid}
  h1:first-of-type{break-before:auto}
  h2{font-size:14pt;break-after:avoid;margin-top:22px;border-top:0;padding-top:0}
  h3{font-size:11.5pt;break-after:avoid}
  table{font-size:9pt}
  tr{break-inside:avoid}
  thead{display:table-header-group}
  pre{break-inside:avoid}
  a{color:inherit;text-decoration:none}
}
"""


def build_html() -> str:
    source = SOURCE.read_text(encoding="utf-8")
    parser = MarkdownIt("commonmark", {"html": False}).enable("table")
    tokens = parser.parse(source)

    sections: list[tuple[str, str, list[tuple[str, str]]]] = []
    for index, token in enumerate(tokens):
        if token.type != "heading_open":
            continue
        title = tokens[index + 1].content
        if token.tag == "h1":
            anchor = f"chapter-{len(sections) + 1:02d}"
            token.attrSet("id", anchor)
            sections.append((anchor, title, []))
        elif token.tag == "h2" and sections:
            anchor = f"{sections[-1][0]}-{len(sections[-1][2]) + 1:02d}"
            token.attrSet("id", anchor)
            sections[-1][2].append((anchor, title))

    body = parser.renderer.render(tokens, parser.options, {})
    toc_items = []
    for anchor, title, children in sections:
        sub = "".join(
            f'<li class="sub"><a href="#{child_anchor}">{escape(child_title)}</a></li>'
            for child_anchor, child_title in children
        )
        toc_items.append(
            f'<li><a href="#{anchor}">{escape(title)}</a>'
            + (f"<ol>{sub}</ol>" if sub else "")
            + "</li>"
        )
    toc = "\n".join(toc_items)

    document = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(STEM)}</title>
<style>{CSS}</style>
</head>
<body>
<div class="layout">
<aside aria-label="手册目录">
<p class="brand">陕铺</p>
<p class="aside-label">{escape(STEM)}</p>
<nav><ol>{toc}</ol></nav>
<div class="tools"><button type="button" onclick="window.print()">打印 / 保存为 PDF</button></div>
</aside>
<main><article>{body}</article>
<footer>本手册随版本迭代更新；如界面与手册不一致，以线上实际界面为准。</footer>
</main>
</div>
</body>
</html>
"""
    with HTML_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(document)
    return document


def _set_font(style_or_run_element, en_font: str, cn_font: str) -> None:
    rpr = style_or_run_element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), en_font)
    rfonts.set(qn("w:hAnsi"), en_font)
    rfonts.set(qn("w:eastAsia"), cn_font)
    rfonts.set(qn("w:cs"), en_font)


def _resolve_style(doc, name):
    """pandoc 生成的样式名是小写（heading 1），需容错查找。"""
    try:
        return doc.styles[name]
    except KeyError:
        pass
    lowered = name.lower()
    for style in doc.styles:
        if style.name.lower() == lowered:
            return style
    return None


def _add_borders(table) -> None:
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), "BFBFBF")
        borders.append(element)
    tbl_pr.append(borders)


def _shade(cell, color: str) -> None:
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    cell._tc.get_or_add_tcPr().append(shd)


def _add_page_number(section) -> None:
    paragraph = section.footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("第 ")
    run.font.size = Pt(9)
    field_run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    field_run._r.append(begin)
    field_run._r.append(instr)
    field_run._r.append(end)
    field_run.font.size = Pt(9)
    tail = paragraph.add_run(" 页")
    tail.font.size = Pt(9)


def build_docx() -> None:
    subprocess.run(
        ["pandoc", str(SOURCE), "-f", "markdown", "-t", "docx", "-o", str(DOCX_PATH)],
        check=True,
    )

    doc = Document(str(DOCX_PATH))

    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(2.2)
        _add_page_number(section)

    normal = doc.styles["Normal"]
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0x24, 0x2A, 0x26)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(4)
    _set_font(normal.element, EN_FONT, CN_FONT)

    body_styles = {
        "Body Text": (10.5, 1.5, 4),
        "First Paragraph": (10.5, 1.5, 4),
        "Compact": (10.5, 1.35, 2),
        "Block Text": (10, 1.45, 4),
    }
    for name, (size, spacing, after) in body_styles.items():
        style = _resolve_style(doc, name)
        if style is None:
            continue
        style.font.size = Pt(size)
        style.paragraph_format.line_spacing = spacing
        style.paragraph_format.space_after = Pt(after)
        _set_font(style.element, EN_FONT, CN_FONT)
        if name == "Block Text":
            style.font.color.rgb = RGBColor(0x3E, 0x4B, 0x41)
            style.paragraph_format.left_indent = Cm(0.4)
            style.paragraph_format.right_indent = Cm(0.2)

    heading_specs = {
        "Heading 1": (18, RGBColor(0x12, 0x28, 0x1A), 18, 10),
        "Heading 2": (14, RGBColor(0x1D, 0x3C, 0x29), 16, 8),
        "Heading 3": (12, RGBColor(0x2B, 0x53, 0x3B), 12, 6),
        "Heading 4": (11, RGBColor(0x33, 0x33, 0x33), 10, 4),
    }
    for name, (size, color, before, after) in heading_specs.items():
        style = _resolve_style(doc, name)
        if style is None:
            continue
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
        _set_font(style.element, EN_FONT, CN_FONT)

    for name in ("Source Code", "Verbatim Char"):
        style = _resolve_style(doc, name)
        if style is None:
            continue
        style.font.size = Pt(9)
        _set_font(style.element, CODE_FONT, CN_FONT)

    first_heading_seen = False
    for paragraph in doc.paragraphs:
        if paragraph.style.name != "Heading 1":
            continue
        if not first_heading_seen:
            first_heading_seen = True
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            continue
        paragraph.paragraph_format.page_break_before = True

    for table in doc.tables:
        table.autofit = True
        _add_borders(table)
        if not table.rows:
            continue
        header_row = table.rows[0]
        tr_pr = header_row._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:tblHeader"))
        for cell in header_row.cells:
            _shade(cell, "EAF2EC")
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.bold = True
        for row in table.rows:
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.line_spacing = 1.25
                    paragraph.paragraph_format.space_before = Pt(0)
                    paragraph.paragraph_format.space_after = Pt(0)
                    for run in paragraph.runs:
                        run.font.size = Pt(9.5)

    doc.core_properties.title = STEM
    doc.core_properties.subject = "陕铺商城交付文档"
    doc.core_properties.author = "陕铺"
    doc.save(str(DOCX_PATH))


def build_pdf() -> bool:
    if not CHROME.exists():
        print("未找到 Google Chrome，跳过 PDF；可在浏览器打开 HTML 后使用「打印 → 存储为 PDF」。")
        return False
    # 无头 Chrome 需要可写的独立用户目录，显式放在本目录下避免系统沙箱限制。
    profile_dir = BASE_DIR / ".chrome-headless-profile"
    profile_dir.mkdir(exist_ok=True)
    for headless in ("--headless=new", "--headless"):
        result = subprocess.run(
            [
                str(CHROME),
                headless,
                "--disable-gpu",
                "--no-first-run",
                "--no-pdf-header-footer",
                "--virtual-time-budget=3000",
                f"--user-data-dir={profile_dir}",
                f"--print-to-pdf={PDF_PATH}",
                HTML_PATH.as_uri(),
            ],
            capture_output=True,
            text=True,
        )
        if result.returncode == 0 and PDF_PATH.exists() and PDF_PATH.stat().st_size > 10000:
            shutil.rmtree(profile_dir, ignore_errors=True)
            return True
        if PDF_PATH.exists():
            PDF_PATH.unlink()
    shutil.rmtree(profile_dir, ignore_errors=True)
    print("PDF 生成失败，请改用浏览器打印：", result.stderr.strip()[:300])
    return False


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"找不到源文件：{SOURCE}")
    build_html()
    build_docx()
    build_pdf()
    for path in (HTML_PATH, PDF_PATH, DOCX_PATH):
        if path.exists():
            print(f"已生成：{path.name}（{path.stat().st_size / 1024:.0f} KB）")


if __name__ == "__main__":
    main()