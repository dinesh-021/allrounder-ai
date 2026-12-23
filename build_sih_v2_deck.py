from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets_v2"
OUT_PPTX = BASE_DIR / "ALLROUNDER_EY_Techathon_7_FRIENDS.pptx"

C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_LIGHT = RGBColor(0xF5, 0xF7, 0xFA)
C_LIGHT_BLUE = RGBColor(0xEB, 0xF3, 0xFA)
C_LIGHT_ORG = RGBColor(0xFE, 0xF5, 0xE7)
C_LIGHT_GRN = RGBColor(0xEA, 0xFA, 0xF1)
C_LIGHT_RED = RGBColor(0xFD, 0xED, 0xEC)
C_SLATE = RGBColor(0x45, 0x5A, 0x64)
C_NAVY = RGBColor(0x1B, 0x36, 0x5D)
C_ORANGE = RGBColor(0xE6, 0x7E, 0x22)
C_GREEN = RGBColor(0x1E, 0x84, 0x49)
C_BLUE = RGBColor(0x2E, 0x6B, 0x9E)
C_RED = RGBColor(0xC0, 0x39, 0x2B)
C_TEXT = RGBColor(0x22, 0x22, 0x22)
C_MUTED = RGBColor(0x55, 0x5E, 0x68)
C_LINE = RGBColor(0xCB, 0xD2, 0xD9)

FONT = "Calibri"
TOTAL_SLIDES = 6


def disable_shadow(shp) -> None:
    shp.shadow.inherit = False
    spPr = shp._element.spPr
    for child in list(spPr):
        if child.tag.endswith("effectLst"):
            spPr.remove(child)
    spPr.append(parse_xml('<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>'))


def set_bg(slide, color: RGBColor = C_WHITE) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_box(slide, x, y, w, h, fill_color, line_color=C_LINE, line_pt=0.85):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if line_color is not None:
        shp.line.color.rgb = line_color
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    disable_shadow(shp)
    return shp


def add_text(
    slide,
    x,
    y,
    w,
    h,
    text="",
    size=10.5,
    bold=False,
    italic=False,
    color=C_TEXT,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    margin_lr=0.04,
    margin_tb=0.02,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin_lr)
    tf.margin_right = Inches(margin_lr)
    tf.margin_top = Inches(margin_tb)
    tf.margin_bottom = Inches(margin_tb)
    if text:
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = text
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, size=9.8, lead_color=C_NAVY, space_after=4, bullet="• "):
    tb = add_text(slide, x, y, w, h, margin_lr=0.03, margin_tb=0.02)
    tf = tb.text_frame
    tf.clear()
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if bullet:
            rb = p.add_run()
            rb.text = bullet
            rb.font.name = FONT
            rb.font.size = Pt(size)
            rb.font.bold = True
            rb.font.color.rgb = C_ORANGE
        if lead:
            r1 = p.add_run()
            r1.text = lead + (" " if body else "")
            r1.font.name = FONT
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = lead_color
        if body:
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT
            r2.font.size = Pt(size)
            r2.font.color.rgb = C_TEXT
    return tb


def style_cell(cell, text, bg, fg, size=9.3, bold=False, align=PP_ALIGN.LEFT):
    cell.fill.solid()
    cell.fill.fore_color.rgb = bg
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.10)
    cell.margin_right = Inches(0.08)
    cell.margin_top = Inches(0.04)
    cell.margin_bottom = Inches(0.04)
    p = cell.text_frame.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = fg


def add_sih_template_chrome(slide, slide_num: int, header_title: str, sub_pointers: str) -> None:
    set_bg(slide, C_WHITE)
    # Top orange + green subtle hairline matching SIH tricolor vibe
    add_box(slide, 0, 0, 6.666, 0.06, C_ORANGE, line_color=None)
    add_box(slide, 6.666, 0, 6.667, 0.06, C_GREEN, line_color=None)

    # Top-Left: Bold Uppercase SIH Title + Sub-pointers
    add_text(slide, 0.50, 0.16, 9.20, 0.42, header_title, size=22, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    add_text(slide, 0.50, 0.58, 9.40, 0.24, sub_pointers, size=9.4, italic=False, color=C_MUTED, margin_lr=0, margin_tb=0)

    # Top-Right: Unique ALLROUNDER Logo + Stacked Team/Event Label
    slide.shapes.add_picture(str(ASSETS_DIR / "allrounder_logo.png"), Inches(10.02), Inches(0.13), height=Inches(0.68))
    add_text(
        slide,
        10.76,
        0.16,
        2.15,
        0.64,
        "ALLROUNDER\nEY TECHATHON 7.0\nTEAM: FRIENDS",
        size=10.0,
        bold=True,
        color=C_NAVY,
        align=PP_ALIGN.LEFT,
        valign=MSO_ANCHOR.MIDDLE,
        margin_lr=0,
        margin_tb=0,
    )

    # Divider line
    add_box(slide, 0.50, 0.88, 12.33, 0.022, C_ORANGE, line_color=None)

    # Bottom Footer: Page Number | Project | Team Name
    add_box(slide, 0.50, 7.06, 12.33, 0.014, C_LINE, line_color=None)
    add_text(slide, 0.50, 7.12, 0.50, 0.24, str(slide_num), size=9.5, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    add_text(
        slide,
        0.90,
        7.12,
        6.50,
        0.24,
        "EY Techathon 7.0  |  Project: ALLROUNDER",
        size=9.0,
        color=C_MUTED,
        margin_lr=0,
        margin_tb=0,
    )
    add_text(
        slide,
        8.80,
        7.12,
        4.03,
        0.24,
        "Team: FRIENDS",
        size=9.5,
        bold=True,
        color=C_NAVY,
        align=PP_ALIGN.RIGHT,
        margin_lr=0,
        margin_tb=0,
    )


def build_slide_1(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide, C_WHITE)

    add_box(slide, 0, 0, 6.666, 0.09, C_ORANGE, line_color=None)
    add_box(slide, 6.666, 0, 6.667, 0.09, C_GREEN, line_color=None)

    # Top Unique ALLROUNDER Logo + Competition Banner
    slide.shapes.add_picture(str(ASSETS_DIR / "allrounder_logo.png"), Inches(2.55), Inches(0.28), height=Inches(1.24))
    add_text(
        slide,
        3.95,
        0.34,
        7.10,
        1.10,
        "ALLROUNDER\nEY TECHATHON 7.0 · AI FOR A BILLION VOICES",
        size=24,
        bold=True,
        color=C_NAVY,
        align=PP_ALIGN.LEFT,
        valign=MSO_ANCHOR.MIDDLE,
        margin_lr=0,
        margin_tb=0,
    )

    # TITLE PAGE Banner
    add_box(slide, 0.70, 1.70, 11.93, 0.44, C_NAVY, line_color=None)
    add_text(
        slide,
        0.70,
        1.72,
        11.93,
        0.40,
        "TITLE PAGE  —  ROUND 1 IDEA SUBMISSION",
        size=13,
        bold=True,
        color=C_WHITE,
        align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE,
        margin_lr=0,
        margin_tb=0,
    )

    # Clean 4-Row Project Table (Team ID & Problem ID removed as requested)
    fields = [
        ("Project Title –", "ALLROUNDER: Voice-First AI for Every Worker & Citizen (2G Button Phones + Android/iOS App)"),
        ("Theme –", "All-India 22 Languages & Code-Mixing  |  Citizen Welfare, Daily Work Struggles & Disaster Relief (All 3 Missions in One)"),
        ("PS Category – Software/Hardware", "Software (Cloud Telecom SIP Voice AI + Flutter Mobile App)"),
        ("Team Name –", "FRIENDS"),
    ]
    tbl = slide.shapes.add_table(len(fields), 2, Inches(0.70), Inches(2.38), Inches(11.93), Inches(3.16)).table
    tbl.columns[0].width = Inches(3.65)
    tbl.columns[1].width = Inches(8.28)

    for idx, (k, v) in enumerate(fields):
        bg = C_WHITE if idx % 2 == 0 else C_LIGHT
        style_cell(tbl.cell(idx, 0), k, C_LIGHT_BLUE, C_NAVY, size=11.5, bold=True)
        style_cell(tbl.cell(idx, 1), v, bg, C_NAVY if idx in (0, 3) else C_TEXT, size=11.2, bold=(idx in (0, 3)))

    # Bottom visual 3-pill summary strip
    cards = [
        ("2G Button Phones", "Missed-call toll-free native voice AI (no internet needed)", C_LIGHT_ORG, C_ORANGE),
        ("Android & iOS App", "1-tap WebRTC call, camera diagnosis, GPS SOS & offline guides", C_LIGHT_BLUE, C_NAVY),
        ("All 3 Missions Isolated", "PS-1 Service Readiness + Worker Copilot + Contractor Pack", C_LIGHT_GRN, C_GREEN),
    ]
    x_c = 0.70
    for c_title, c_sub, c_bg, c_col in cards:
        add_box(slide, x_c, 5.86, 3.82, 0.96, c_bg, line_color=c_col, line_pt=1.0)
        add_text(slide, x_c + 0.14, 5.95, 3.54, 0.28, c_title, size=11.2, bold=True, color=c_col, margin_lr=0, margin_tb=0)
        add_text(slide, x_c + 0.14, 6.26, 3.54, 0.48, c_sub, size=9.5, color=C_TEXT, margin_lr=0, margin_tb=0)
        x_c += 4.055

    add_text(slide, 0.70, 7.12, 11.93, 0.24, "1  |  EY Techathon 7.0  |  ALLROUNDER — Team FRIENDS", size=9.0, color=C_MUTED, align=PP_ALIGN.RIGHT, margin_lr=0, margin_tb=0)


def build_slide_2(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_sih_template_chrome(
        slide,
        2,
        "PROJECT TITLE: ALLROUNDER (PROPOSED SOLUTION)",
        "Proposed Solution  ·  Detailed Explanation  ·  How It Addresses the Problem  ·  Innovation & Uniqueness",
    )

    # Left: Detailed Dual-Device Mockup Image
    add_box(slide, 0.50, 1.02, 6.18, 5.90, C_WHITE, line_color=C_LINE, line_pt=1.0)
    slide.shapes.add_picture(str(ASSETS_DIR / "sih_v2_slide2_devices.png"), Inches(0.56), Inches(1.12), width=Inches(6.04))

    # Right: Clean 3-section explanation directly matching SIH pointers
    # 1. Proposed Solution
    add_box(slide, 6.84, 1.02, 5.99, 0.30, C_NAVY, line_color=None)
    add_text(slide, 6.96, 1.04, 5.75, 0.26, "1. Proposed Solution & Prototype Overview", size=10.2, bold=True, color=C_WHITE, margin_lr=0, margin_tb=0)
    add_bullets(
        slide,
        6.84,
        1.36,
        5.99,
        1.60,
        [
            ("One Voice AI, Two Channels:", "2G keypad phone callers use toll-free native voice calls only; smartphone users access the Android/iOS app (voice + camera + offline SOS)."),
            ("All-in-One, Pack-Isolated:", "Unites Challenge I (e-Shram & welfare readiness — Primary PS-1), Challenge II (worker field safety & 112/NDMA crises), and Challenge III (contractor compliance) in strictly isolated session packs."),
        ],
        size=9.5,
        space_after=4,
    )

    # 2. How It Addresses the Problem
    add_box(slide, 6.84, 3.04, 5.99, 0.30, C_ORANGE, line_color=None)
    add_text(slide, 6.96, 3.06, 5.75, 0.26, "2. How It Addresses the Ground Problem", size=10.2, bold=True, color=C_WHITE, margin_lr=0, margin_tb=0)
    add_bullets(
        slide,
        6.84,
        3.38,
        5.99,
        1.68,
        [
            ("Reaches 220M Button Phones:", "Zero app, zero internet, and zero English literacy needed. Removes the wall blocking India's 38 Cr informal workers."),
            ("Produces Ready Action:", "Moves callers from spoken needs to a source-cited Service-Readiness Case File, missing-doc checklist, and CSC/14434 referral (never makes official eligibility rulings)."),
            ("Protects Working People Daily:", "Supports on-job struggles, migrant voice translation, unpaid wage logs, and <300ms Press '0' emergency/disaster coaching."),
        ],
        size=9.4,
        space_after=4,
    )

    # 3. Innovation & Uniqueness
    add_box(slide, 6.84, 5.14, 5.99, 0.30, C_GREEN, line_color=None)
    add_text(slide, 6.96, 5.16, 5.75, 0.26, "3. Innovation & Uniqueness", size=10.2, bold=True, color=C_WHITE, margin_lr=0, margin_tb=0)
    add_bullets(
        slide,
        6.84,
        5.48,
        5.99,
        1.44,
        [
            ("Code-Mixed Barge-In Speech:", "Understands Hinglish/Tanglish across 22 scheduled languages and pauses within 250ms when interrupted on noisy sites."),
            ("Zero-LLM Emergency Bypass:", "Pressing '0' or saying 'fire/shock/bleeding' triggers pre-verified WHO/NDMA audio in 260ms with zero hallucination risk."),
        ],
        size=9.4,
        space_after=4,
    )


def build_slide_3(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_sih_template_chrome(
        slide,
        3,
        "TECHNICAL APPROACH",
        "Technologies to Be Used (Languages, Frameworks, Telephony)  ·  Methodology & Process Flowchart",
    )

    # Top: Full visual flowchart
    add_box(slide, 0.50, 0.98, 12.33, 3.60, C_WHITE, line_color=C_LINE, line_pt=1.0)
    add_text(slide, 0.64, 1.02, 11.8, 0.24, "Methodology & End-to-End Voice Process Flowchart (Dual-Path Routing)", size=10.0, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    slide.shapes.add_picture(str(ASSETS_DIR / "sih_v2_slide3_flowchart.png"), Inches(0.58), Inches(1.26), height=Inches(3.24))

    # Bottom Left: Tech Stack Table
    add_text(slide, 0.50, 4.74, 7.30, 0.24, "Technologies & Architecture Stack", size=10.0, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    stack = [
        ("Layer", "Technologies Used", "Purpose"),
        ("Telecom & App", "Exotel/Plivo SIP, Flutter (Android/iOS)", "Button-phone calls + WebRTC/camera app"),
        ("Media & Audio", "LiveKit/Pipecat, RNNoise, Silero VAD", "8kHz denoising + <250ms barge-in"),
        ("Indian Speech AI", "Bhashini ULCA, IndicConformer, Sarvam TTS", "22 scheduled languages + code-mixing"),
        ("Logic & Data", "Python FastAPI, LangGraph, Postgres, Redis", "Pack-locked RAG, Case File JSON, 24h TTL"),
    ]
    tbl_t = slide.shapes.add_table(len(stack), 3, Inches(0.50), Inches(5.00), Inches(7.45), Inches(1.94)).table
    tbl_t.columns[0].width = Inches(1.50)
    tbl_t.columns[1].width = Inches(3.25)
    tbl_t.columns[2].width = Inches(2.70)
    for r_i, row in enumerate(stack):
        is_h = r_i == 0
        bg = C_NAVY if is_h else (C_WHITE if r_i % 2 == 1 else C_LIGHT)
        for c_i, v in enumerate(row):
            style_cell(tbl_t.cell(r_i, c_i), v, bg, C_WHITE if is_h else (C_NAVY if c_i == 0 else C_TEXT), size=8.8, bold=is_h or (c_i == 0))

    # Bottom Right: Stress-Condition Safeguards & Prototype Workflow
    add_box(slide, 8.12, 4.74, 4.71, 2.20, C_LIGHT_ORG, line_color=C_ORANGE, line_pt=1.0)
    add_box(slide, 8.12, 4.74, 4.71, 0.30, C_ORANGE, line_color=None)
    add_text(slide, 8.24, 4.76, 4.48, 0.26, "PS-1 Stress-Condition Safeguards", size=9.8, bold=True, color=C_WHITE, margin_lr=0, margin_tb=0)
    add_bullets(
        slide,
        8.22,
        5.08,
        4.52,
        1.82,
        [
            ("Noisy Audio:", "Denoising + voice/DTMF 'Press 1' confirm."),
            ("Language Switch:", "Per-utterance ID keeps state slots intact."),
            ("Ambiguity:", "Marks 'Uncertain'; asks 1 clarifier (never guesses)."),
            ("Missing Doc:", "Outputs interim gap + alternate proof list."),
            ("Out-of-Scope:", "Polite refusal + warm transfer (CSC/14434/112)."),
        ],
        size=8.8,
        space_after=3,
    )


def build_slide_4(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_sih_template_chrome(
        slide,
        4,
        "FEASIBILITY AND VIABILITY",
        "Analysis of Feasibility  ·  Potential Challenges & Risks  ·  Strategies for Overcoming Challenges",
    )

    # Top Left: 4-Pillar Feasibility Visual Grid
    add_text(slide, 0.50, 1.00, 6.50, 0.24, "1. Feasibility Analysis (4 Dimensions)", size=10.2, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    pillars = [
        ("Technical Feasibility", "Proven Bhashini/AI4Bharat 22-language ASR + Exotel/Plivo SIP & Flutter WebRTC.", C_LIGHT_BLUE, C_NAVY, 0.50, 1.28),
        ("Operational Feasibility", "Zero learning curve on 2G phones (missed call); backed by 6.5L+ CSCs & 112 ERSS.", C_LIGHT_GRN, C_GREEN, 3.78, 1.28),
        ("Economic Viability", "~INR 3.60/min (~INR 10.80 per 3-min case); zero charge to workers via CSR/state funding.", C_LIGHT_ORG, C_ORANGE, 0.50, 2.40),
        ("Compliance Viability", "Single-pack isolation & non-decision guardrail meet EY Techathon PS-1 rules.", C_LIGHT, C_BLUE, 3.78, 2.40),
    ]
    for ptitle, pbody, pbg, pcol, px, py in pillars:
        add_box(slide, px, py, 3.16, 1.00, pbg, line_color=pcol, line_pt=1.0)
        add_text(slide, px + 0.10, py + 0.06, 2.96, 0.24, ptitle, size=9.8, bold=True, color=pcol, margin_lr=0, margin_tb=0)
        add_text(slide, px + 0.10, py + 0.32, 2.96, 0.62, pbody, size=8.9, color=C_TEXT, margin_lr=0, margin_tb=0)

    # Bottom Left: Challenges & Mitigation Strategies Table
    add_text(slide, 0.50, 3.54, 6.50, 0.24, "2. Potential Challenges, Risks & Mitigation Strategies", size=10.2, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    risks = [
        ("Challenge / Risk", "Impact if Unhandled", "Overcoming Strategy"),
        ("2G signal dead zones", "Dropped calls mid-checklist", "Redis session resume + offline app guide"),
        ("Rare rural sub-dialects", "Higher ASR word error rate", "DTMF '1/2' fallback + human CSC transfer"),
        ("AI eligibility guessing", "Wrong advice / disqualification", "Strict pack retrieval + 'Uncertain' flag"),
        ("Medical/crisis latency", "Delay during site injury", "'0'/SOS bypasses LLM -> 260ms locked audio"),
        ("Worker data privacy", "Sensitive Aadhaar exposure", "Tokenized phone ID + 24h audio purge"),
    ]
    tbl_r = slide.shapes.add_table(len(risks), 3, Inches(0.50), Inches(3.82), Inches(6.44), Inches(3.10)).table
    tbl_r.columns[0].width = Inches(1.85)
    tbl_r.columns[1].width = Inches(1.95)
    tbl_r.columns[2].width = Inches(2.64)
    for r_i, row in enumerate(risks):
        is_h = r_i == 0
        bg = C_NAVY if is_h else (C_WHITE if r_i % 2 == 1 else C_LIGHT)
        for c_i, v in enumerate(row):
            style_cell(
                tbl_r.cell(r_i, c_i),
                v,
                bg,
                C_WHITE if is_h else (C_NAVY if c_i == 0 else (C_GREEN if c_i == 2 else C_TEXT)),
                size=8.8,
                bold=is_h or (c_i == 0),
            )

    # Right: Economics & Latency Chart
    add_box(slide, 7.12, 1.00, 5.71, 5.92, C_WHITE, line_color=C_LINE, line_pt=1.0)
    add_box(slide, 7.12, 1.00, 5.71, 0.32, C_NAVY, line_color=None)
    add_text(slide, 7.24, 1.03, 5.47, 0.26, "Performance & Unit Economics Proof (India)", size=10.2, bold=True, color=C_WHITE, margin_lr=0, margin_tb=0)
    slide.shapes.add_picture(str(ASSETS_DIR / "sih_v2_slide4_economics.png"), Inches(7.20), Inches(1.40), width=Inches(5.55))

    add_box(slide, 7.26, 6.08, 5.43, 0.72, C_LIGHT_GRN, line_color=C_GREEN, line_pt=0.9)
    add_text(
        slide,
        7.36,
        6.13,
        5.23,
        0.62,
        "Viability Takeaway: Normal voice turns complete in ~1.05s; emergency audio triggers in 260ms. Offline app safety guides cost INR 0/min.",
        size=9.0,
        bold=True,
        color=C_TEXT,
        valign=MSO_ANCHOR.MIDDLE,
        margin_lr=0,
        margin_tb=0,
    )


def build_slide_5(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_sih_template_chrome(
        slide,
        5,
        "IMPACT AND BENEFITS",
        "Potential Impact on Target Audience  ·  Social, Economic, Safety & Administrative Benefits",
    )

    # Top: Stakeholder Impact Flow Diagram
    add_box(slide, 0.50, 0.98, 12.33, 2.86, C_WHITE, line_color=C_LINE, line_pt=1.0)
    add_text(slide, 0.64, 1.02, 11.8, 0.24, "Target Audience Impact Ecosystem", size=10.2, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    slide.shapes.add_picture(str(ASSETS_DIR / "sih_v2_slide5_impact.png"), Inches(0.58), Inches(1.28), height=Inches(2.48))

    # Bottom: 4 SIH Benefit Categories (2x2 clean visual quadrants)
    quads = [
        (
            0.50,
            3.98,
            "Social Benefits (Digital & Gender Inclusion)",
            C_NAVY,
            C_LIGHT_BLUE,
            [
                ("Closes Keypad Divide:", "Empowers 220M feature-phone users and India's 31.89 Cr e-Shram workers (54.28% women) using spoken regional languages."),
                ("Migrant & Literacy Support:", "Removes English barrier via live two-way voice translation across 22 scheduled Indian languages."),
            ],
        ),
        (
            6.75,
            3.98,
            "Economic Benefits (Wage & Productivity Protection)",
            C_ORANGE,
            C_LIGHT_ORG,
            [
                ("Saves Daily Wages:", "Pre-checks missing documents before workers travel to a CSC, preventing lost daily pay."),
                ("Dispute & Heat Protection:", "Voice overtime ledger protects earned wages while heat alerts help curb ~2% GDP labor productivity loss."),
            ],
        ),
        (
            0.50,
            5.50,
            "Safety & Climate Resilience Benefits",
            C_RED,
            C_LIGHT_RED,
            [
                ("Golden-Hour First Aid:", "Instant <300ms verified WHO/NDMA audio coaching and 112 ERSS routing during site burns, shocks, or falls."),
                ("Disaster Check-Ins:", "Proactive IMD/NDMA cyclone, flood, and WBGT heatwave alerts plus Press 1/2/3 worker safety tracking."),
            ],
        ),
        (
            6.75,
            5.50,
            "Administrative & Scalability Benefits",
            C_GREEN,
            C_LIGHT_GRN,
            [
                ("Built on Public Infrastructure:", "Integrates seamlessly with e-Shram, Bhashini ULCA, 6.5L+ CSCs, and pan-India 112 ERSS."),
                ("Data-Driven Policy Insights:", "Anonymized missing-document logs help state labor boards identify recurring enrollment bottlenecks."),
            ],
        ),
    ]

    for qx, qy, qtitle, qcol, qbg, qbullets in quads:
        add_box(slide, qx, qy, 6.08, 1.42, qbg, line_color=qcol, line_pt=1.0)
        add_box(slide, qx, qy, 6.08, 0.30, qcol, line_color=None)
        add_text(slide, qx + 0.12, qy + 0.03, 5.84, 0.24, qtitle, size=9.8, bold=True, color=C_WHITE, margin_lr=0, margin_tb=0)
        add_bullets(slide, qx + 0.10, qy + 0.34, 5.88, 1.04, qbullets, size=9.0, lead_color=qcol, space_after=3)


def build_slide_6(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_sih_template_chrome(
        slide,
        6,
        "RESEARCH AND REFERENCES",
        "Empirical Market Research  ·  Official Datasets & Literature  ·  Implementation & Evaluation Plan",
    )

    # Left: Verified Market Research Visual Chart
    add_box(slide, 0.50, 1.00, 5.65, 5.92, C_WHITE, line_color=C_LINE, line_pt=1.0)
    add_box(slide, 0.50, 1.00, 5.65, 0.32, C_NAVY, line_color=None)
    add_text(slide, 0.62, 1.03, 5.40, 0.26, "Market Research Summary (Verified Data)", size=10.2, bold=True, color=C_WHITE, margin_lr=0, margin_tb=0)
    slide.shapes.add_picture(str(ASSETS_DIR / "sih_v2_slide6_research.png"), Inches(0.58), Inches(1.40), width=Inches(5.48))

    add_box(slide, 0.64, 6.08, 5.37, 0.72, C_LIGHT_ORG, line_color=C_ORANGE, line_pt=0.9)
    add_text(
        slide,
        0.74,
        6.13,
        5.17,
        0.62,
        "Evaluation Harness: 150 noisy/code-mixed test calls measuring WER, Citation Precision (≥98%), Refusal Recall & IVR baseline improvement.",
        size=8.9,
        bold=True,
        color=C_TEXT,
        valign=MSO_ANCHOR.MIDDLE,
        margin_lr=0,
        margin_tb=0,
    )

    # Right Top: Official References Table
    add_text(slide, 6.32, 1.00, 6.50, 0.24, "Verified Sources, Datasets & Technical References", size=10.2, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    refs = [
        ("Domain", "Verified Source & Link / Reference"),
        ("Informal Workforce & e-Shram", "Ministry of Labour & Employment (labour.gov.in / eshram.gov.in / pib.gov.in): 31.89 Cr UANs; ILO & PLFS 2024–25 (~38 Cr informal, 88–90% share)."),
        ("Feature Phones & Vernacular", "Counterpoint Research (~220M feature phones); IAMAI-Kantar 'Internet in India' 2025 (958M users, 57% rural, 98% regional languages, 44% AI/voice)."),
        ("Indian Speech & Code-Mixing", "Bhashini ULCA (bhashini.gov.in) & AI4Bharat IIT Madras (ai4bharat.iitm.ac.in): IndicConformer, IndicWhisper & Nirantar 22-language datasets."),
        ("Emergency, CSC & Heat Data", "MHA ERSS 112 (36 States/UTs); MeitY PIB (6.5L+ CSCs); NDMA Guidelines & IIED/Lancet Heat Productivity (~2% GDP loss)."),
        ("Cloud SIP & AI Costing", "Exotel / Plivo India inbound SIP (~₹0.30–0.50/min) & Sarvam AI public INR voice pricing (~₹3.00–3.50/min)."),
    ]
    tbl_ref = slide.shapes.add_table(len(refs), 2, Inches(6.32), Inches(1.28), Inches(6.51), Inches(3.86)).table
    tbl_ref.columns[0].width = Inches(1.90)
    tbl_ref.columns[1].width = Inches(4.61)
    for r_i, (rk, rv) in enumerate(refs):
        is_h = r_i == 0
        bg = C_NAVY if is_h else (C_WHITE if r_i % 2 == 1 else C_LIGHT)
        style_cell(tbl_ref.cell(r_i, 0), rk, bg, C_WHITE if is_h else C_NAVY, size=8.8, bold=True)
        style_cell(tbl_ref.cell(r_i, 1), rv, bg, C_WHITE if is_h else C_TEXT, size=8.7, bold=is_h)

    # Right Bottom: 3-Phase Roadmap Strip
    add_text(slide, 6.32, 5.28, 6.50, 0.24, "Phased Rollout Plan", size=10.2, bold=True, color=C_NAVY, margin_lr=0, margin_tb=0)
    phases = [
        ("Phase 1 (Wks 1–4)", "5-Lang SIP + App MVP,\nPS-1 Case File &\n150-Call Stress Suite", C_LIGHT_BLUE, C_NAVY, 6.32),
        ("Phase 2 (Mos 2–3)", "22 Langs via Bhashini,\n1,000-Worker Pilot &\nPartner CSC Integration", C_LIGHT_ORG, C_ORANGE, 8.53),
        ("Phase 3 (Mos 4–6)", "NDMA Weather Alerts,\nMass Check-Ins &\nMission III Packs", C_LIGHT_GRN, C_GREEN, 10.74),
    ]
    for p_t, p_d, p_bg, p_col, p_x in phases:
        add_box(slide, p_x, 5.56, 2.09, 1.36, p_bg, line_color=p_col, line_pt=1.0)
        add_box(slide, p_x, 5.56, 2.09, 0.28, p_col, line_color=None)
        add_text(slide, p_x + 0.06, 5.58, 1.97, 0.24, p_t, size=8.8, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER, margin_lr=0, margin_tb=0)
        add_text(slide, p_x + 0.08, 5.92, 1.93, 0.90, p_d, size=8.8, color=C_TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_lr=0, margin_tb=0)


def main() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.500)

    build_slide_1(prs)
    build_slide_2(prs)
    build_slide_3(prs)
    build_slide_4(prs)
    build_slide_5(prs)
    build_slide_6(prs)

    prs.save(str(OUT_PPTX))
    print(f"Saved visual SIH-template presentation to {OUT_PPTX}")


if __name__ == "__main__":
    main()
