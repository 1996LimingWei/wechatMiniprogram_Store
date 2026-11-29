#!/usr/bin/env python3
"""生成《陕铺商城 使用与维护培训》PPT（16:9，客户培训用）。

用法：
    python3 docs/delivery/生成培训PPT.py

依赖：python-pptx（已安装在仓库根目录 .pydeps，脚本会自动加入 sys.path）。
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEPS = ROOT / ".pydeps"
if DEPS.exists():
    sys.path.insert(0, str(DEPS))

from pptx import Presentation  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN  # noqa: E402
from pptx.oxml.ns import qn  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402

OUT = Path(__file__).resolve().parent / "陕铺商城使用与维护培训.pptx"

W, H = 13.333, 7.5
M = 0.85
CONTENT_W = W - 2 * M

DARK = RGBColor(0x1F, 0x3A, 0x2A)
GREEN = RGBColor(0x30, 0x68, 0x49)
MID = RGBColor(0x5C, 0x8A, 0x6E)
LIGHT = RGBColor(0xEA, 0xF2, 0xEC)
PALE = RGBColor(0xF5, 0xF8, 0xF5)
TEXT = RGBColor(0x24, 0x2A, 0x26)
GRAY = RGBColor(0x5D, 0x6B, 0x60)
LINE = RGBColor(0xD8, 0xE2, 0xD6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
WARN = RGBColor(0xB4, 0x5F, 0x1E)

FONT = "微软雅黑"


def _font(run, size, bold=False, color=TEXT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = FONT
    rpr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        node = rpr.find(qn(tag))
        if node is None:
            node = rpr.makeelement(qn(tag), {"typeface": FONT})
            rpr.append(node)
        node.set("typeface", FONT)


def add_text(slide, l, t, w, h, text, size=16, bold=False, color=TEXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.25):
    box = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    lines = str(text).split("\n")
    for index, line in enumerate(lines):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        run = p.add_run()
        run.text = line
        _font(run, size, bold, color)
    return box


def add_rect(slide, l, t, w, h, fill, shape=MSO_SHAPE.RECTANGLE, line=None):
    node = slide.shapes.add_shape(shape, Inches(l), Inches(t), Inches(w), Inches(h))
    node.fill.solid()
    node.fill.fore_color.rgb = fill
    if line is None:
        node.line.fill.background()
    else:
        node.line.color.rgb = line
        node.line.width = Pt(0.75)
    node.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        node.adjustments[0] = 0.06
    return node


def blank(prs, bg=WHITE):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = bg
    return slide


def footer(slide, page):
    add_text(slide, W - 3.2, H - 0.55, 2.35, 0.3, f"陕铺商城 · 使用与维护培训   {page:02d}",
             9, False, GRAY, PP_ALIGN.RIGHT)


def header(slide, title, subtitle=None):
    add_rect(slide, M, 0.62, 0.09, 0.52, GREEN)
    add_text(slide, M + 0.28, 0.58, CONTENT_W - 0.3, 0.6, title, 25, True, DARK)
    if subtitle:
        add_text(slide, M + 0.28, 1.18, CONTENT_W - 0.3, 0.4, subtitle, 13, False, GRAY)


def note(slide, text):
    if text:
        slide.notes_slide.notes_text_frame.text = text


def bullets(slide, items, top=1.95, size=18, gap=0.62):
    for index, item in enumerate(items):
        level = 0
        text = item
        if isinstance(item, tuple):
            text, level = item
        y = top + index * gap
        if level == 0:
            add_rect(slide, M, y + 0.14, 0.12, 0.12, GREEN, MSO_SHAPE.OVAL)
            add_text(slide, M + 0.34, y, CONTENT_W - 0.4, 0.5, text, size, False, TEXT)
        else:
            add_text(slide, M + 0.75, y, CONTENT_W - 0.9, 0.45, text, size - 3, False, GRAY)


def table(slide, headers, rows, ratios, top=1.95, size=12, head_size=12.5, reserve=0.0):
    n = len(rows) + 1
    available = 6.62 - top - reserve
    head_h = 0.46
    row_h = min(0.72, (available - head_h) / max(len(rows), 1))
    height = head_h + row_h * len(rows)
    if height < 3.9:
        top = top + max(0.0, (5.95 - top - height) / 2)
    shape = slide.shapes.add_table(n, len(headers), Inches(M), Inches(top),
                                   Inches(CONTENT_W), Inches(height))
    tbl = shape.table
    tbl.first_row = True
    tbl.horz_banding = False
    total = sum(ratios)
    for index, ratio in enumerate(ratios):
        tbl.columns[index].width = Inches(CONTENT_W * ratio / total)
    tbl.rows[0].height = Inches(head_h)
    for r in range(1, n):
        tbl.rows[r].height = Inches(row_h)
    for c, head in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = GREEN
        cell.margin_left = Inches(0.1)
        cell.margin_right = Inches(0.08)
        cell.margin_top = Inches(0.02)
        cell.margin_bottom = Inches(0.02)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = ""
        run = p.add_run()
        run.text = head
        _font(run, head_size, True, WHITE)
    for r, row in enumerate(rows, start=1):
        for c, value in enumerate(row):
            cell = tbl.cell(r, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = PALE if r % 2 == 0 else WHITE
            cell.margin_left = Inches(0.1)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.02)
            cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = ""
            p.line_spacing = 1.1
            run = p.add_run()
            run.text = str(value)
            _font(run, size, c == 0, TEXT if c else DARK)
    return shape


def render_cover(prs, d):
    s = blank(prs, DARK)
    add_rect(s, 0, 0, 0.18, H, GREEN)
    add_text(s, 1.15, 1.55, 8, 0.4, d["kicker"], 13, False, MID)
    add_text(s, 1.15, 2.05, 11, 2.0, d["title"], 46, True, WHITE, spacing=1.3)
    add_text(s, 1.15, 4.25, 10, 0.5, d["sub"], 18, False, RGBColor(0xC9, 0xDC, 0xCF))
    add_rect(s, 1.15, 5.15, 1.3, 0.06, GREEN)
    add_text(s, 1.15, 5.45, 10, 0.4, d.get("meta", ""), 12, False, MID)
    note(s, d.get("note"))


def render_section(prs, d):
    s = blank(prs, DARK)
    add_text(s, 0.95, 1.9, 3, 1.4, d["no"], 78, True, RGBColor(0x3F, 0x6B, 0x51))
    add_text(s, 1.0, 3.25, 10.5, 0.9, d["title"], 40, True, WHITE)
    add_text(s, 1.02, 4.2, 10.5, 0.6, d["desc"], 16, False, RGBColor(0xB9, 0xD2, 0xC2))
    note(s, d.get("note"))


def render_agenda(prs, d, page):
    s = blank(prs)
    header(s, d["title"])
    items = d["items"]
    gap = 0.35
    cw = (CONTENT_W - gap * 2) / 3
    for i, (no, title, desc) in enumerate(items):
        x = M + i * (cw + gap)
        add_rect(s, x, 2.1, cw, 3.3, LIGHT, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, x + 0.35, 2.4, 1.2, 0.7, no, 30, True, MID)
        add_text(s, x + 0.35, 3.15, cw - 0.7, 0.55, title, 20, True, DARK)
        add_text(s, x + 0.35, 3.8, cw - 0.7, 1.3, desc, 13, False, GRAY, spacing=1.35)
    footer(s, page)
    note(s, d.get("note"))


def render_bullets(prs, d, page):
    s = blank(prs)
    header(s, d["title"], d.get("sub"))
    bullets(s, d["items"], top=d.get("top", 2.0), size=d.get("size", 18),
            gap=d.get("gap", 0.62))
    if d.get("hint"):
        add_rect(s, M, 6.05, CONTENT_W, 0.55, LIGHT, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, M + 0.25, 6.17, CONTENT_W - 0.5, 0.4, d["hint"], 12, False, GREEN)
    footer(s, page)
    note(s, d.get("note"))


def render_table(prs, d, page):
    s = blank(prs)
    header(s, d["title"], d.get("sub"))
    table(s, d["headers"], d["rows"], d["ratios"], top=d.get("top", 2.0),
          size=d.get("size", 12), reserve=0.62 if d.get("hint") else 0.0)
    if d.get("hint"):
        add_text(s, M, 6.55, CONTENT_W, 0.4, d["hint"], 11.5, False, GRAY)
    footer(s, page)
    note(s, d.get("note"))


def render_cards(prs, d, page):
    s = blank(prs)
    header(s, d["title"], d.get("sub"))
    cards = d["cards"]
    cols = d.get("cols", 2)
    rows = (len(cards) + cols - 1) // cols
    gap = 0.32
    top = d.get("top", 1.95)
    cw = (CONTENT_W - gap * (cols - 1)) / cols
    ch = min(1.9, (6.3 - top - gap * (rows - 1)) / rows)
    for i, (title, desc) in enumerate(cards):
        r, c = divmod(i, cols)
        x = M + c * (cw + gap)
        y = top + r * (ch + gap)
        add_rect(s, x, y, cw, ch, LIGHT, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_rect(s, x, y + 0.28, 0.07, 0.32, GREEN)
        add_text(s, x + 0.26, y + 0.22, cw - 0.45, 0.45, title, 16, True, DARK)
        add_text(s, x + 0.26, y + 0.74, cw - 0.45, ch - 0.85, desc, 12.5, False, GRAY,
                 spacing=1.3)
    footer(s, page)
    note(s, d.get("note"))


def render_steps(prs, d, page):
    s = blank(prs)
    header(s, d["title"], d.get("sub"))
    steps = d["steps"]
    top = d.get("top", 2.0)
    if len(steps) <= 4 and "per_row" not in d:
        row_h = min(1.15, (6.25 - top) / len(steps))
        for i, (title, desc) in enumerate(steps):
            y = top + i * row_h
            add_rect(s, M, y, 0.58, 0.58, GREEN, MSO_SHAPE.OVAL)
            add_text(s, M, y + 0.08, 0.58, 0.42, str(i + 1), 16, True, WHITE,
                     PP_ALIGN.CENTER)
            add_text(s, M + 0.85, y + 0.1, 2.6, 0.4, title, 17, True, DARK)
            add_text(s, M + 3.5, y + 0.11, CONTENT_W - 3.55, 0.5, desc, 13.5, False,
                     GRAY, spacing=1.3)
            if i < len(steps) - 1:
                add_rect(s, M, y + row_h - 0.14, CONTENT_W, 0.012, LINE)
    else:
        per_row = d.get("per_row", 3 if len(steps) > 4 else len(steps))
        rows = (len(steps) + per_row - 1) // per_row
        gap = 0.4
        cw = (CONTENT_W - gap * (per_row - 1)) / per_row
        row_gap = 2.05 if rows > 1 else 2.35
        for i, (title, desc) in enumerate(steps):
            r, c = divmod(i, per_row)
            x = M + c * (cw + gap)
            y = top + r * row_gap
            add_rect(s, x, y, 0.52, 0.52, GREEN, MSO_SHAPE.OVAL)
            add_text(s, x, y + 0.045, 0.52, 0.42, str(i + 1), 16, True, WHITE,
                     PP_ALIGN.CENTER)
            add_text(s, x + 0.7, y + 0.03, cw - 0.8, 0.5, title, 16, True, DARK)
            add_text(s, x + 0.02, y + 0.72, cw - 0.1, 1.35, desc, 12.5, False, GRAY,
                     spacing=1.35)
    if d.get("hint"):
        add_text(s, M, 6.6, CONTENT_W, 0.35, d["hint"], 11.5, False, GRAY)
    footer(s, page)
    note(s, d.get("note"))


def render_end(prs, d):
    s = blank(prs, DARK)
    add_text(s, 1.0, 2.2, 11.3, 1.0, d["title"], 40, True, WHITE, PP_ALIGN.CENTER)
    add_text(s, 1.0, 3.4, 11.3, 0.5, d["sub"], 17, False, RGBColor(0xC9, 0xDC, 0xCF),
             PP_ALIGN.CENTER)
    add_rect(s, W / 2 - 0.65, 4.15, 1.3, 0.06, GREEN)
    add_text(s, 1.0, 4.5, 11.3, 1.2, d.get("meta", ""), 13, False, MID,
             PP_ALIGN.CENTER, spacing=1.6)
    note(s, d.get("note"))


# ---------------------------------------------------------------- 内容

SLIDES = [
    {"t": "cover",
     "kicker": "客户培训 · 2026 年 11 月",
     "title": "陕铺商城\n使用与维护培训",
     "sub": "后台操作  ·  服务器与宝塔  ·  到期维护",
     "meta": "https://bhtjl.top/   |   配套：《管理后台用户手册》《交付后维护手册》",
     "note": "开场：今天不讲技术原理，只讲三件事——每天怎么用、出问题怎么看服务器、到期前怎么换证书。"},

    {"t": "agenda", "title": "培训内容：三个部分", "items": [
        ("01", "把店开起来", "后台日常操作：商品、订单、售后、营销、内容"),
        ("02", "认识你的服务器", "腾讯云控制台怎么用、宝塔面板怎么打开和看什么"),
        ("03", "到期维护", "网站证书、微信支付证书，到期前怎么换"),
    ], "note": "强调：三部分都能照着手册做，也能交给任何一位技术人员。"},

    {"t": "cards", "title": "系统构成：四个组成部分", "cards": [
        ("顾客用的：微信小程序", "浏览商品、下单、支付、退款。内容全部由后台配置决定。"),
        ("你每天用的：管理后台", "浏览器打开 https://bhtjl.top/，管商品、订单、内容、会员。"),
        ("系统跑的：腾讯云服务器", "一台 2 核 2G 的云服务器，上面用 5 个容器跑数据库、缓存、后端、后台、网站。"),
        ("收钱的：微信支付商户号", "顾客付的钱先进商户号，第二天结算到你的结算银行卡。"),
    ], "cols": 2, "note": "这四块分别对应今天的三个部分：第一块讲后台，第二块讲服务器，第四块在维护部分讲证书。"},

    {"t": "table", "title": "你会用到的 4 个平台", "headers": ["平台", "用来做什么", "使用频率"],
     "rows": [
         ["管理后台  https://bhtjl.top/", "商品、订单、售后、营销、内容、会员", "每天"],
         ["腾讯云控制台  console.cloud.tencent.com", "看服务器状态、续费、域名、申请证书", "每月 / 到期时"],
         ["宝塔面板  http://服务器IP:28888", "看服务器负载、传文件、改配置", "每周 / 维护时"],
         ["微信支付商户平台  pay.weixin.qq.com", "看收款、提现、退款、更新支付证书", "每周 / 到期时"],
     ], "ratios": [4, 4.6, 2.2],
     "note": "四个网址建议收藏到浏览器书签。腾讯云和宝塔是今天第二部分的重点。"},

    {"t": "section", "no": "01", "title": "把店开起来", "desc": "管理后台的日常操作：从登录到发货、退款、上活动",
     "note": "第一部分对应《管理后台用户手册》，这里只讲最高频的动作。"},

    {"t": "steps", "title": "第一步：登录后台", "steps": [
        ("打开网址", "Chrome / Edge 浏览器打开 bhtjl.top"),
        ("输入账号密码", "账号由超级管理员分配，一人一号"),
        ("密码规则", "至少 10 位，同时包含字母和数字"),
        ("首次登录改密码", "右上角头像 → 修改密码"),
    ], "hint": "连续输错会被临时锁定，由超级管理员在「系统管理 → 管理员账号」点解锁。",
     "note": "演示一次登录，注意地址栏必须带 https。"},

    {"t": "cards", "title": "后台地图：左边 8 个菜单", "cols": 4, "cards": [
        ("数据看板", "今日订单、实收、退款、趋势、热销 TOP10"),
        ("商品管理", "商品、分类、库存、素材、评论"),
        ("交易管理", "订单、售后、退款异常、支付异常、对账、监控"),
        ("内容管理", "Banner、频道、品牌、专题、用户反馈"),
        ("会员中心", "注册会员查询（只读）"),
        ("营销管理", "优惠券、满减活动、包邮规则"),
        ("系统管理", "店铺设置、订单通知、账号、角色、审计日志"),
        ("可视化装修", "左边预览右边改，首页内容实时调整"),
    ], "note": "菜单按权限显示，看不到某个菜单说明账号没授权，找超级管理员加角色。"},

    {"t": "bullets", "title": "数据看板：每日运营首屏", "items": [
        "今日订单 / 今日实收 / 今日退款 / 今日净销售，四张卡按自然日统计",
        "出现「有 N 笔订单待备货发货」→ 点「立即处理」直接去发货",
        "订单趋势可切近 7 天 / 近 30 天，判断是否在增长",
        "订单状态分布：待发货堆积说明仓库跟不上，要加人",
        "热销商品 TOP10：补货和首页推荐都看它",
    ], "hint": "建议：早上看提醒，中午看金额，每周一看趋势和 TOP10。",
     "note": "现场演示待处理提醒的跳转。"},

    {"t": "bullets", "title": "新增商品：六个区块从上到下填", "items": [
        "基础信息：名称（≤100 字）、分类、上架状态、单规格 / 多规格",
        "图片：主图 1:1、轮播图最多 10 张、详情图按顺序展示",
        "价格与库存：售价、市场价（划线价）；改库存必须填 4~200 字原因",
        "运费设置：留空跟随全局，单独填写则只对这一件商品生效",
        "商品详情：写卖点、使用场景、配料参数、注意事项，不需要写代码",
        "SKU：多规格时系统自动生成组合表，逐个填价格、编码、库存",
    ], "hint": "新商品建议先「下架」保存，核对图片和价格后再上架。",
     "note": "重点提醒库存修改原因会写入流水，方便日后对账。"},

    {"t": "table", "title": "运费设置：五种填写方式", "headers": ["填写方式", "实际效果"],
     "rows": [
         ["两项都留空", "跟随全局规则：满 199 元包邮，不满收 10 元"],
         ["单品运费填 0", "这件商品免运费"],
         ["单品运费填 8", "这件商品单独收 8 元，不看全局"],
         ["包邮门槛填 0", "这件商品始终包邮"],
         ["包邮门槛填 88", "这件商品满 88 元包邮，否则收运费"],
     ], "ratios": [3, 6],
     "hint": "单品设置只覆盖你填的那一项；改完保存后，去小程序结算页确认金额。",
     "note": "这是客服最常被问的问题，建议现场演示一遍结算页。"},

    {"t": "bullets", "title": "库存与分类", "items": [
        "可售 = 当前库存 − 锁定（锁定 = 已付款未发货的订单占用）",
        "调库存必须写原因，系统写入「库存流水」，可追溯",
        "库存工作台可设预警值、看流水、做库存对账",
        "库存对账出现差异时先看流水，不要直接改数",
        ("分类最多两级；排序值越大越靠前；有子分类时不能删除", 1),
        ("分类被禁用后，该分类下的商品在分类页不再展示", 1),
    ], "note": "库管角色只需要「商品查看 + 库存工作台」两项权限。"},

    {"t": "bullets", "title": "内容管理：首页内容自行维护", "items": [
        "Banner：图片 + 跳转目标（商品 / 专题 / 固定页面）+ 排序",
        "频道：首页快捷入口，比如「新品」「热销」「养生茶饮」",
        "品牌、专题：填名称图片，专题要记得「关联商品」",
        "可视化装修：左边手机预览、右边编辑，保存后立即生效",
        "改错了可以用「一键回退」，但只恢复展示，不恢复价格和库存",
    ], "hint": "内容类修改保存即生效，建议改完用手机打开小程序看一遍。",
     "note": "演示可视化装修的保存与回退。"},

    {"t": "steps", "title": "订单：从付款到发货", "steps": [
        ("看待发货", "交易管理 → 订单管理 → 待发货"),
        ("点发货", "选择物流公司，填写 6~32 位物流单号"),
        ("状态自动变化", "订单变「待收货」，顾客可在小程序看物流"),
        ("批量发货", "下载 CSV 模板 → 填写 → 预校验 → 确认导入"),
        ("打印", "勾选多笔订单打印拣货单，交给仓库"),
    ], "hint": "物流单号只支持英文状态下的字母、数字、连字符，复制时注意不要带空格。",
     "note": "发货是最容易出错的环节，强调单号格式。"},

    {"t": "table", "title": "履约状态：给顾客看的进度", "headers": ["状态", "什么时候用", "要不要填单号"],
     "rows": [
         ["待备货", "刚付款，仓库还没开始处理", "否"],
         ["备货中", "仓库正在打包", "否"],
         ["待揽收", "已打包，等快递上门取件", "否"],
         ["已发货", "快递已取件 / 已交寄", "必须填物流公司和单号"],
         ["已签收", "顾客已收到货", "否"],
         ["物流异常", "丢件、破损、地址异常", "否"],
     ], "ratios": [2, 6, 3.6],
     "hint": "履约状态是进度标记，和订单状态（待发货/待收货/已完成）配合使用。",
     "note": "选「已发货」不填单号会被系统直接拦截。"},

    {"t": "table", "title": "售后：两种类型，两条路径", "headers": ["类型", "处理流程"],
     "rows": [
         ["仅退款", "待审核 → 点「同意」→ 立即发起退款 → 已退款"],
         ["退货退款", "同意 → 等买家寄回 → 收到货点「确认收货」→ 退款"],
         ["拒绝", "必须填 4~200 字原因，原因会展示给买家"],
     ], "ratios": [2, 7.5],
     "hint": "入口：交易管理 → 售后管理 → 待审核。退货退款在确认收货前不会退款。",
     "note": "演示同意与拒绝弹窗，强调退货退款要收到货再点确认。"},

    {"t": "bullets", "title": "退款失败的处理流程", "items": [
        ("第一步：交易管理 → 退款异常，查看异常编码", 0),
        ("NOT_ENOUGH = 商户号可用余额不足", 1),
        ("原因：前一天的货款被自动提现转走了，账户余额为 0", 1),
        ("处理：等结算或充值 → 回退款单点「人工重试」", 1),
        ("注意：不要用「人工处理」代替真实退款，它只标记、不退钱", 0),
        ("预防：商户平台自动提现留存额设为 500~1000 元", 0),
    ], "note": "这是上线后最可能遇到的问题，建议现场打开退款异常页面讲。"},

    {"t": "table", "title": "营销：三种活动", "headers": ["活动", "怎么用", "注意"],
     "rows": [
         ["优惠券", "满减券 / 新人券，可设总量与有效期", "门槛填 0 = 无门槛；总量填 0 = 不限量"],
         ["满减活动", "满 X 减 Y，可设起止时间", "优先级数值越大越优先"],
         ["包邮规则", "基础运费 + 免邮门槛", "同一时间只有一条规则生效"],
     ], "ratios": [2.4, 5, 4.6],
     "hint": "配置后用测试账号下一单，核对实际支付金额，再正式对外。",
     "note": "活动叠加规则复杂，配置前建议小额下单验证一次实际金额。"},

    {"t": "bullets", "title": "会员、评论、用户反馈", "items": [
        "会员列表只读：按昵称或手机号查注册信息，客服核实身份用",
        "评论审核：通过 = 前台显示，隐藏 = 前台撤下（不删除数据）",
        "差评建议先联系顾客，再决定是否隐藏",
        "用户反馈：待处理 / 处理中 / 已完成，每天清空待处理",
        "有联系电话的优先回访，避免差评升级",
    ], "note": "评论和反馈是店铺口碑的入口，建议指定客服每天处理。"},

    {"t": "bullets", "title": "系统管理：4 个常用设置", "items": [
        "店铺展示：店铺名、Logo、简介、客服联系方式（改完小程序刷新可见）",
        "新订单通知：支付成功后发邮件提醒备货；SMTP 填「授权码」不是登录密码",
        "管理员账号：一人一号；离职当天停用；忘记密码由超管重置",
        "角色权限：按接口勾选，改完相关账号需重新登录",
        "审计日志：谁改过价格、库存、权限，都能查到变更前后",
    ], "hint": "建议：老板持有超级管理员，运营/客服/库管/财务各建一个角色。",
     "note": "强调一人一号，不要共用超管账号。"},

    {"t": "table", "title": "日常运营周期表", "headers": ["周期", "固定动作"],
     "rows": [
         ["每天开店", "看数据看板 → 处理待发货 → 处理售后 → 清退款异常 → 看低库存"],
         ["每天闭店", "待发货清零、处理完待收货退货、清用户反馈、看通知是否正常"],
         ["每周", "7 天趋势与 TOP10、下架滞销品、检查券和活动是否到期、审评论"],
         ["每月", "逐日核对日终对账、盘点管理员账号、导出数据留档、抽查审计日志"],
     ], "ratios": [2.2, 9],
     "note": "这一页可以直接打印贴在办公室。"},

    {"t": "table", "title": "常见问题与处理入口", "headers": ["问题", "排查入口"],
     "rows": [
         ["改了商品，小程序看不到", "商品是否上架、分类是否被禁用、是否点了保存"],
         ["运费收得不对", "包邮规则是否有生效中的规则、商品是否填了单品运费"],
         ["顾客申请了退款，在哪处理", "交易管理 → 售后管理 → 待审核"],
         ["收不到新订单邮件", "通知总开关、收件人逗号分隔、先保存再发测试邮件"],
         ["看不到某个菜单", "角色没授权，找超管在角色权限里加，重新登录"],
     ], "ratios": [4, 7],
     "note": "手册第十章有 12 条 FAQ，这里只挑最高频的 5 条。"},

    {"t": "section", "no": "02", "title": "认识你的服务器", "desc": "腾讯云控制台与宝塔面板的查看方式、故障排查入口",
     "note": "第二部分客户最容易紧张，先说明：日常不需要动服务器，只在出问题和续费时打开。"},

    {"t": "cards", "title": "系统跑在哪里", "cards": [
        ("腾讯云轻量应用服务器", "2 核 2G，系统 OpenCloudOS；所有程序都跑在这台机器上。"),
        ("域名 bhtjl.top", "把顾客的访问指向这台服务器；域名过期同样会全站打不开。"),
        ("5 个容器（Docker）", "数据库、缓存、后端、后台、网站，各自独立运行。"),
        ("数据目录 /www/shop", "配置、数据库文件、证书、日志都在这里；维护操作几乎都在这个目录。"),
    ], "cols": 2, "note": "不需要记容器名，只要记住服务器上有一个 /www/shop 目录。"},

    {"t": "steps", "title": "腾讯云控制台：找到你的服务器", "steps": [
        ("登录", "浏览器打开 console.cloud.tencent.com，用腾讯云账号登录"),
        ("搜索产品", "顶部搜索框输入「轻量应用服务器」"),
        ("看实例列表", "找到主机名含 opencloudos 的那台，记下公网 IP 与到期时间"),
        ("点进详情", "可看监控、防火墙、快照、续费入口"),
    ], "note": "建议现场登录一次，把公网 IP 抄在交接单上。"},

    {"t": "bullets", "title": "腾讯云：三个常看的地方", "items": [
        "实例列表：状态是否「运行中」、公网 IP、到期时间",
        "监控：CPU、内存、带宽曲线；CPU 长期 80% 以上要关注",
        "续费：实例右侧「续费」，或「费用中心 → 续费管理」统一续",
        "续费建议：一次续 2~3 年，避免忘记导致整站停机",
        "重启：实例详情 → 重启，会让网站中断 1~2 分钟，尽量在夜间操作",
    ], "hint": "服务器到期不会立刻删数据，但网站会停机；停机期间顾客无法下单。",
     "note": "提醒：重启前先在后台确认没有正在处理的支付。"},

    {"t": "bullets", "title": "腾讯云：什么时候需要看监控", "items": [
        "顾客反馈「网站很慢」→ 先看 CPU 和带宽是否打满",
        "后台打开很卡、图片加载慢 → 看带宽曲线是否到上限",
        "怀疑被攻击 → 看流量是否突然暴涨，必要时开防火墙",
        "看不清原因时：截图监控曲线，发给技术人员",
        "不要自己在控制台改防火墙端口，80/443/28888 必须保持放行",
    ], "note": "强调：只看看，不改配置。改错可能让网站直接打不开。"},

    {"t": "steps", "title": "宝塔面板：怎么打开", "steps": [
        ("输入地址", "http://服务器IP:28888（如启用安全入口，地址以交接记录为准）"),
        ("提示不安全", "点「高级」→「继续前往」，这是面板自签证书，正常现象"),
        ("登录", "输入面板账号和密码"),
        ("先改密码", "并在「设置」里开启二次验证"),
    ], "hint": "面板地址和账号请记录在密码本里，不要发微信群。",
     "note": "如果打不开：先确认服务器在运行、腾讯云防火墙放行了 28888。"},

    {"t": "cards", "title": "宝塔面板：只需要认识 6 个入口", "cols": 3, "cards": [
        ("首页", "CPU、内存、磁盘、负载，一眼看服务器累不累"),
        ("文件", "管理服务器上的文件，维护操作都在 /www/shop"),
        ("计划任务", "每日自动备份、证书同步等定时任务在这里"),
        ("终端", "粘贴一行命令执行，比如让新证书生效"),
        ("网站", "看 HTTPS 证书到期时间、手动续签"),
        ("Docker", "看 5 个容器是否都是「运行中」"),
    ], "note": "其他菜单（软件商店、数据库、安全）日常不需要动。"},

    {"t": "table", "title": "宝塔首页：健康指标判断", "headers": ["指标", "正常范围", "超出后的处理"],
     "rows": [
         ["CPU 使用率", "平时低于 60%", "持续 80% 以上：截图发给技术人员"],
         ["内存使用率", "低于 80%", "接近 100%：可能程序异常，需排查"],
         ["磁盘使用率", "低于 80%", "清理日志和临时文件，或扩容"],
         ["负载（2 核机器）", "低于 2.0", "持续高于 2：说明排队严重"],
     ], "ratios": [3, 3, 5.5],
     "hint": "看趋势比看瞬间值重要：偶尔冲高正常，持续高才需要处理。",
     "note": "现场打开宝塔首页对照讲解。"},

    {"t": "steps", "title": "文件管理器：找到商城目录", "steps": [
        ("进入文件", "宝塔左侧「文件」"),
        ("输入路径", "地址栏输入 /www/shop 回车"),
        ("认识三个目录", "deploy（配置/数据/证书）、shop-admin（后台页面）、shop-backend（后端）"),
        ("维护常去", "deploy/secrets（证书）、deploy/data（数据库文件）、.env.prod"),
    ], "hint": "注意：不要删除任何不认识的目录或文件；不确定就先截图问技术人员。",
     "note": "演示进入 /www/shop/deploy/secrets/tls 看证书文件。"},

    {"t": "steps", "title": "每日备份文件在哪看", "steps": [
        ("打开文件", "宝塔左侧「文件」"),
        ("输入路径", "地址栏输入 /www/shop-backup 回车"),
        ("认文件名", "每天一个 shop-2026-11-29.sql.gz，保留 14 天"),
        ("每月下载", "选最新文件点「下载」，存电脑 + 网盘各一份"),
    ], "hint": "有今天或昨天的文件、几百 KB 以上即正常；只有几 KB 说明备份失败，把任务日志发给技术人员。",
     "note": "现场带客户自己找一次这个目录，以后每月自己下载。"},

    {"t": "section", "no": "03", "title": "到期维护", "desc": "两项到期事项：网站证书、微信支付证书",
     "note": "第三部分是本次交付的核心，讲完再让客户当场完成清单。"},

    {"t": "table", "title": "两项到期风险", "headers": ["事项", "时间", "未处理的后果", "需要做什么"],
     "rows": [
         ["网站 HTTPS 证书", "2027-02-10 到期", "小程序全部报错、后台打不开、支付回调失败", "2027 年 1 月中旬前换新证书"],
         ["微信支付证书", "约 2031-11 到期", "无法收款、无法退款", "到期前 3 个月申请新证书并替换"],
     ], "ratios": [3, 3, 4.6, 4],
     "note": "这一页建议打印贴在办公室，或设置手机日历提醒。"},

    {"t": "bullets", "title": "网站证书：2027-02-10 到期", "items": [
        "当前证书由 TrustAsia 签发，有效期 2026-11-12 至 2027-02-10（90 天）",
        "到期后不会提前弹窗：小程序白屏、后台提示「连接不安全」",
        "到期期间微信支付回调进不来，可能出现「顾客付了钱、后台没订单」",
        "建议：2027 年 1 月中旬前换成腾讯云 1 年证书，一年只操作一次",
        ("宝塔 90 天证书的自动续期很可能失败：80 端口已被商城容器占用", 1),
    ], "note": "如果坚持用宝塔证书，必须先点一次「手动续签」验证是否成功。"},

    {"t": "steps", "title": "换网站证书：腾讯云 5 步", "steps": [
        ("申请", "腾讯云 → SSL 证书 → 申请免费证书，域名填 bhtjl.top，选 DNS 验证"),
        ("下载改名", "下载 Nginx 版：crt → fullchain.pem，key → privkey.pem"),
        ("上传", "宝塔「文件」进入 deploy/secrets/tls/，覆盖两个文件"),
        ("生效", "宝塔终端粘贴维护手册第一章的那行 reload 命令"),
        ("验证", "浏览器出现小锁、能登录；小程序商品能正常加载"),
    ], "per_row": 3, "hint": "腾讯云证书 1 年有效，到期前 30 天腾讯云会提醒，可再申请一张。",
     "note": "演示改名这一步，这是最容易出错的地方。"},

    {"t": "table", "title": "三份关键文件：必须单独离线保存", "headers": ["文件 / 目录", "内容说明", "丢失后的影响"],
     "rows": [
         ["/www/shop/.env.prod", "数据库密码、商户号、全部密钥配置", "系统无法启动，支付配置要全部重做"],
         ["deploy/secrets/wechat-pay/", "微信支付证书私钥", "无法收款、无法退款，只能重新申请"],
         ["deploy/secrets/tls/", "网站 HTTPS 证书", "网站打不开，需要重新申请"],
     ], "ratios": [3.4, 4.2, 4.6],
     "hint": "保存方法：宝塔里分别压缩 → 下载到电脑 → 复制到网盘或 U 盘，每换一次证书就重做一次。",
     "note": "建议单独一个 U 盘只存这三份文件。"},

    {"t": "bullets", "title": "微信支付证书：2031 年 11 月到期", "items": [
        "文件名 1118201818_20261112_cert 里的 20261112 是申请日，不是到期日",
        "有效期 5 年，约 2031 年 11 月到期；到期前 3 个月申请新证书",
        "在哪看：商户平台 → 账户中心 → API 安全 → 商户 API 证书",
        "到期不换：所有支付、退款、查单接口全部失败",
        "证书文件位置：/www/shop/deploy/secrets/wechat-pay/apiclient_key.pem",
    ], "hint": "在手机日历设置 2031 年 8 月提醒，就不会忘。",
     "note": "强调先申请新证书、验证通过后再作废旧证书。"},

    {"t": "steps", "title": "换微信支付证书：4 步", "steps": [
        ("申请新证书", "商户平台 → API 安全 → 申请新证书，用证书工具在电脑上生成"),
        ("上传私钥", "/www/shop/deploy/secrets/wechat-pay/ 上传新的 apiclient_key.pem 覆盖"),
        ("改序列号", "编辑 /www/shop/.env.prod，替换 WECHAT_PAY_MERCHANT_SERIAL_NO 的值"),
        ("重启并验证", "宝塔终端粘贴手册 3.4 节的重启命令；再下 0.01 元订单 + 退款验证。"),
    ], "hint": "注意：两个验证都通过后，再回商户平台作废旧证书；作废不可恢复。",
     "note": "建议在晚上 22:00 后操作，避免影响顾客下单。"},

    {"t": "table", "title": "其他到期项：按期续费", "headers": ["事项", "周期", "不续的后果", "在哪续"],
     "rows": [
         ["腾讯云服务器", "按购买时长", "整站停机", "腾讯云 → 轻量应用服务器 → 续费"],
         ["域名 bhtjl.top", "按购买时长", "域名解析失效，全站打不开", "腾讯云 → 域名注册 → 续费"],
         ["微信小程序年审", "每年一次", "小程序被下架，顾客搜不到", "微信公众平台 → 设置 → 基本设置"],
         ["微信支付商户号", "无固定年审", "结算/提现失败", "商户平台 → 账户中心 → 结算账户"],
     ], "ratios": [3, 2.4, 4.2, 4.4],
     "hint": "把 4 个日期记进手机日历，提前 30 天提醒；服务器和域名建议一次续 3 年。",
     "note": "小程序年审由微信公众平台发起，通常提前 3 个月通知。"},

    {"t": "table", "title": "账号与钥匙：交接后逐一改密码", "headers": ["平台", "用途", "交接后必须做"],
     "rows": [
         ["腾讯云账号", "服务器、域名、证书", "改密码，绑定自己的手机和邮箱"],
         ["宝塔面板", "服务器管理", "改密码，开启二次验证"],
         ["微信公众平台", "小程序管理、发布新版本", "确认超级管理员是你本人"],
         ["微信支付商户平台", "收款、退款、提现、证书", "确认超级管理员是你本人"],
         ["商城管理后台", "日常运营", "新建自己的账号，停用测试账号"],
     ], "ratios": [3.2, 4.4, 5],
     "hint": "微信公众平台和微信支付商户平台的超级管理员必须是店铺负责人本人。",
     "note": "这两个平台的超管决定了小程序归属和钱款去向，必须当场确认。"},

    {"t": "table", "title": "遇到问题找谁", "headers": ["问题", "找谁"],
     "rows": [
         ["小程序打不开、证书报错", "先查维护手册第一章；解决不了找技术人员"],
         ["微信支付失败、退款失败", "微信支付商户客服 95017"],
         ["服务器打不开、欠费", "腾讯云控制台右下角「工单」"],
         ["宝塔面板进不去", "宝塔官方论坛 / 客服 bt.cn"],
         ["其他系统问题", "委托的技术服务商，把对应手册章节发给他"],
     ], "ratios": [4, 7],
     "note": "报障时提供：截图、发生时间、订单号、最近是否改过配置或证书。"},

    {"t": "bullets", "title": "交付当天需完成的 4 项工作", "items": [
        "确认证书到期日 2027-02-10，设置 2027-01-10 的手机提醒",
        "把三份关键文件压缩下载到电脑 + 网盘",
        "确认四个平台的超级管理员都是店铺负责人本人",
        "修改所有默认密码并记录在密码本；设置 4 个续费日历提醒",
    ], "hint": "完成以上 4 项后，日常维护仅剩按年续费与证书到期更换两项工作。",
     "note": "这一页对照维护手册附录 C 逐项打勾。"},

    {"t": "end", "title": "谢谢", "sub": "日常操作看《管理后台用户手册》，到期维护看《交付后维护手册》",
     "meta": "两份手册都有 PDF 和 Word 版本\n遇到不确定的操作，先停下来截图，不要凭感觉改配置",
     "note": "结束语：强调「不确定就问」，避免客户误删文件或改错配置。"},
]


def main():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    page = 0
    for data in SLIDES:
        kind = data["t"]
        if kind == "cover":
            render_cover(prs, data)
        elif kind == "section":
            render_section(prs, data)
        elif kind == "end":
            render_end(prs, data)
        else:
            page += 1
            {"agenda": render_agenda, "bullets": render_bullets,
             "table": render_table, "cards": render_cards,
             "steps": render_steps}[kind](prs, data, page)
    prs.core_properties.title = "陕铺商城 使用与维护培训"
    prs.core_properties.author = "陕铺"
    prs.save(str(OUT))
    print(f"已生成：{OUT.name}，共 {len(prs.slides)} 页")


if __name__ == "__main__":
    main()