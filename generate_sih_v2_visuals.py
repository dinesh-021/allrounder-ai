from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Polygon
import numpy as np

ASSETS_DIR = Path(__file__).resolve().parent / "assets_v2"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Calibri", "Segoe UI", "Arial", "DejaVu Sans"]

SLATE = "#455A64"
NAVY = "#1B365D"
ORANGE = "#E67E22"
GREEN = "#1E8449"
BLUE = "#2E6B9E"
RED = "#C0392B"
LIGHT_BG = "#F8FAFC"


def make_bulb_emblem() -> None:
    """Create a unique 360-degree tri-arc voice-wave emblem for ALLROUNDER."""
    fig, ax = plt.subplots(figsize=(2.4, 2.4), dpi=300)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("none")
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Outer 360-degree tri-color orbital arcs (All-Rounder 3-pillar support)
    arc1 = patches.Arc((0, 0), 2.25, 2.25, angle=0, theta1=105, theta2=215, color=NAVY, lw=9.5, capstyle="round")
    arc2 = patches.Arc((0, 0), 2.25, 2.25, angle=0, theta1=230, theta2=340, color=GREEN, lw=9.5, capstyle="round")
    arc3 = patches.Arc((0, 0), 2.25, 2.25, angle=0, theta1=355, theta2=90, color=ORANGE, lw=9.5, capstyle="round")
    for a in (arc1, arc2, arc3):
        ax.add_patch(a)

    # Inner deep navy core circle
    ax.add_patch(Circle((0, 0), 0.86, color=NAVY))

    # Stylized voice equalizer bars forming an 'A' silhouette
    bars = [
        (-0.46, 0.34, "#FFFFFF"),
        (-0.23, 0.62, "#F9E79F"),
        (0.00, 0.92, ORANGE),
        (0.23, 0.62, "#F9E79F"),
        (0.46, 0.34, "#FFFFFF"),
    ]
    bw = 0.13
    for bx, bh, bcol in bars:
        bar_patch = FancyBboxPatch(
            (bx - bw / 2, -bh / 2 - 0.04),
            bw,
            bh,
            boxstyle="round,pad=0.01,rounding_size=0.06",
            fc=bcol,
            ec="none",
        )
        ax.add_patch(bar_patch)

    # Small clean accent node at top of center wave
    ax.add_patch(Circle((0, 0.54), 0.065, color="#FFFFFF"))

    plt.tight_layout(pad=0.05)
    fig.savefig(ASSETS_DIR / "allrounder_logo.png", dpi=300, transparent=True)
    plt.close(fig)


def make_devices_mockup() -> None:
    fig, ax = plt.subplots(figsize=(6.0, 4.7), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9.4)
    ax.axis("off")

    # Title banner
    ax.text(6.0, 9.05, "Dual-Channel User Interface: Button Phone + Smartphone App", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=NAVY)

    # ---- LEFT: 2G Button Phone ----
    body_bp = FancyBboxPatch((0.45, 1.35), 2.95, 7.1, boxstyle="round,pad=0.08,rounding_size=0.35", fc="#2C3E50", ec="#1A252F", lw=2.0)
    ax.add_patch(body_bp)
    # Speaker slit
    ax.add_patch(FancyBboxPatch((1.45, 8.15), 0.95, 0.08, boxstyle="round,pad=0.01,rounding_size=0.04", fc="#7F8C8D", ec="none"))
    # Screen
    scr_bp = FancyBboxPatch((0.72, 5.15), 2.41, 2.75, boxstyle="round,pad=0.03,rounding_size=0.12", fc="#D6EAF8", ec="#1B4F72", lw=1.4)
    ax.add_patch(scr_bp)
    ax.text(1.92, 7.65, "ALLROUNDER Call (0:42)", ha="center", va="center", fontsize=7.3, fontweight="bold", color=NAVY)
    ax.text(1.92, 7.18, "Toll-Free Callback", ha="center", va="center", fontsize=6.8, color=GREEN, fontweight="bold")
    ax.text(1.92, 6.45, '"Haath jal gaya site pe,\ne-Shram madad milega?"', ha="center", va="center", fontsize=6.7, color="#111111", style="italic")
    ax.add_patch(FancyBboxPatch((0.86, 5.32), 2.13, 0.60, boxstyle="round,pad=0.02,rounding_size=0.08", fc=RED, ec="none"))
    ax.text(1.92, 5.62, "Press '0' = Instant 112 SOS\nVoice = Natural 22 Langs", ha="center", va="center", fontsize=6.4, color="white", fontweight="bold")

    # Call / End buttons
    ax.add_patch(FancyBboxPatch((0.78, 4.55), 0.72, 0.34, boxstyle="round,pad=0.02,rounding_size=0.08", fc=GREEN, ec="none"))
    ax.text(1.14, 4.72, "CALL", ha="center", va="center", fontsize=6.5, color="white", fontweight="bold")
    ax.add_patch(FancyBboxPatch((1.65, 4.50), 0.55, 0.42, boxstyle="round,pad=0.02,rounding_size=0.08", fc="#566573", ec="none"))
    ax.text(1.92, 4.71, "OK", ha="center", va="center", fontsize=6.5, color="white", fontweight="bold")
    ax.add_patch(FancyBboxPatch((2.35, 4.55), 0.72, 0.34, boxstyle="round,pad=0.02,rounding_size=0.08", fc=RED, ec="none"))
    ax.text(2.71, 4.72, "END", ha="center", va="center", fontsize=6.5, color="white", fontweight="bold")

    # Keypad Grid
    keys = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], ["*", "0 SOS", "#"]]
    for r_idx, row in enumerate(keys):
        for c_idx, val in enumerate(row):
            kx = 0.76 + c_idx * 0.80
            ky = 3.78 - r_idx * 0.70
            kcol = ORANGE if val == "0 SOS" else "#5D6D7E"
            ax.add_patch(FancyBboxPatch((kx, ky), 0.68, 0.50, boxstyle="round,pad=0.02,rounding_size=0.08", fc=kcol, ec="#2C3E50"))
            ax.text(kx + 0.34, ky + 0.25, val, ha="center", va="center", fontsize=6.6 if "SOS" in val else 7.5, color="white", fontweight="bold")

    ax.text(1.92, 0.82, "2G Button Phone\n(Voice Calls Only · ₹0)", ha="center", va="center", fontsize=8.3, fontweight="bold", color=NAVY)

    # ---- CENTER: Voice AI Core Hub ----
    hub = FancyBboxPatch((4.20, 3.05), 3.45, 3.55, boxstyle="round,pad=0.08,rounding_size=0.22", fc="#FEF5E7", ec=ORANGE, lw=1.8)
    ax.add_patch(hub)
    ax.add_patch(FancyBboxPatch((4.20, 6.02), 3.45, 0.58, boxstyle="round,pad=0.04,rounding_size=0.14", fc=ORANGE, ec="none"))
    ax.text(5.92, 6.31, "ALLROUNDER Voice AI", ha="center", va="center", fontsize=9.0, fontweight="bold", color="white")

    hub_items = [
        ("22 Languages + Code-Mix", "#1B365D"),
        ("Noise Filter + <250ms Barge-In", "#2E6B9E"),
        ("Pack-Locked RAG (No Guess)", "#1E8449"),
        ("Emergency '0' Gate (<300ms)", "#C0392B"),
    ]
    for idx, (htxt, hcol) in enumerate(hub_items):
        hy = 5.32 - idx * 0.62
        ax.add_patch(FancyBboxPatch((4.40, hy), 3.05, 0.44, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white", ec=hcol, lw=1.1))
        ax.text(5.92, hy + 0.22, htxt, ha="center", va="center", fontsize=7.4, fontweight="bold", color=hcol)

    # Bidirectional arrows
    ax.annotate("", xy=(4.15, 4.85), xytext=(3.48, 4.85), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=2.0))
    ax.annotate("", xy=(8.38, 4.85), xytext=(7.72, 4.85), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=2.0))

    # ---- RIGHT: Android / iOS Smartphone App ----
    body_sp = FancyBboxPatch((8.45, 1.35), 3.10, 7.1, boxstyle="round,pad=0.08,rounding_size=0.35", fc="#1C2833", ec="#111111", lw=2.0)
    ax.add_patch(body_sp)
    scr_sp = FancyBboxPatch((8.62, 1.65), 2.76, 6.45, boxstyle="round,pad=0.03,rounding_size=0.16", fc="#FFFFFF", ec="#BDC3C7", lw=1.0)
    ax.add_patch(scr_sp)

    # App header
    ax.add_patch(FancyBboxPatch((8.68, 7.45), 2.64, 0.56, boxstyle="round,pad=0.02,rounding_size=0.08", fc=NAVY, ec="none"))
    ax.text(10.0, 7.73, "ALLROUNDER App\nHindi · Tamil · +20 Langs", ha="center", va="center", fontsize=7.2, fontweight="bold", color="white")

    # App buttons
    app_cards = [
        ("TAP TO SPEAK (WebRTC)", BLUE, 6.68),
        ("Snap Machine / Doc Photo", "#5D6D7E", 5.95),
        ("Service-Readiness Case File", GREEN, 5.22),
        ("1-TAP GPS SOS -> 112", RED, 4.49),
    ]
    for ctxt, ccol, cy in app_cards:
        ax.add_patch(FancyBboxPatch((8.78, cy), 2.44, 0.54, boxstyle="round,pad=0.02,rounding_size=0.10", fc=ccol, ec="none"))
        ax.text(10.0, cy + 0.27, ctxt, ha="center", va="center", fontsize=7.0, fontweight="bold", color="white")

    # Mini checklist preview inside smartphone
    ax.add_patch(FancyBboxPatch((8.78, 1.85), 2.44, 2.42, boxstyle="round,pad=0.03,rounding_size=0.10", fc="#F4F6F9", ec="#CBD2D9", lw=1.0))
    ax.text(10.0, 4.02, "Case File #GJ-0842", ha="center", va="center", fontsize=7.3, fontweight="bold", color=NAVY)
    ax.text(
        8.90,
        3.00,
        "Pathway: BOCW + e-Shram\n[Source: Pack §4.2]\n\n[OK] UAN Active\n[!!] OPD Slip Missing\n-> Refer: CSC Surat",
        ha="left",
        va="center",
        fontsize=6.5,
        color="#222222",
    )

    ax.text(10.0, 0.82, "Android & iOS App\n(Voice + Vision + Offline Cache)", ha="center", va="center", fontsize=8.3, fontweight="bold", color=NAVY)

    # Bottom shared memory bar
    ax.add_patch(FancyBboxPatch((4.00, 1.55), 3.85, 0.82, boxstyle="round,pad=0.04,rounding_size=0.12", fc="#EBF5FB", ec=BLUE, lw=1.2))
    ax.text(5.92, 1.96, "Shared Phone-# Identity\nCaller switches keypad <-> app anytime\nwithout losing case history", ha="center", va="center", fontsize=6.9, color=NAVY, fontweight="bold")

    plt.tight_layout(pad=0.1)
    fig.savefig(ASSETS_DIR / "sih_v2_slide2_devices.png", dpi=300)
    plt.close(fig)


def make_architecture_flowchart() -> None:
    fig, ax = plt.subplots(figsize=(12.2, 3.25), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 5.1)
    ax.axis("off")

    def box(x, y, w, h, title, body, fc, ec, title_col="white", hdr_col=None):
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03,rounding_size=0.14", fc=fc, ec=ec, lw=1.4)
        ax.add_patch(p)
        if hdr_col:
            hh = 0.44
            hp = FancyBboxPatch((x, y + h - hh), w, hh, boxstyle="round,pad=0.02,rounding_size=0.10", fc=hdr_col, ec="none")
            ax.add_patch(hp)
            ax.text(x + w / 2, y + h - hh / 2, title, ha="center", va="center", fontsize=8.0, fontweight="bold", color=title_col)
            ax.text(x + w / 2, y + (h - hh) / 2, body, ha="center", va="center", fontsize=7.1, color="#222222")
        else:
            ax.text(x + w / 2, y + h / 2, title + ("\n" + body if body else ""), ha="center", va="center", fontsize=7.5, fontweight="bold", color=title_col)

    def arrow(x1, y1, x2, y2, col=NAVY, lbl=""):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.7, mutation_scale=13))
        if lbl:
            ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.16, lbl, ha="center", va="center", fontsize=7.0, fontweight="bold", color=col)

    # Column 1: Inputs
    box(0.25, 2.85, 2.55, 1.90, "2G Button Phone", "Missed Call -> Callback\nExotel / Plivo SIP\nVoice + DTMF '0'", "#EBF5FB", NAVY, hdr_col=NAVY)
    box(0.25, 0.35, 2.55, 1.90, "Android / iOS App", "1-Tap WebRTC Voice\nCamera Photo + GPS\nOffline Safety Cache", "#EBF5FB", BLUE, hdr_col=BLUE)

    # Column 2: Real-Time Audio & Speech
    box(3.45, 1.30, 2.75, 2.55, "Real-Time Speech Core", "LiveKit / Pipecat Stream\nRNNoise + Silero VAD\n(<250ms Barge-In)\nBhashini / IndicConformer\n(22 Langs + Code-Mix)", "#F4F6F9", NAVY, hdr_col=NAVY)
    arrow(2.85, 3.80, 3.40, 2.95)
    arrow(2.85, 1.30, 3.40, 2.20)

    # Column 3: Decision Diamond (Emergency vs Normal)
    cx, cy = 7.65, 2.58
    diamond = Polygon([[cx, cy + 1.00], [cx + 1.05, cy], [cx, cy - 1.00], [cx - 1.05, cy]], closed=True, fc="#FEF9E7", ec=ORANGE, lw=1.8)
    ax.add_patch(diamond)
    ax.text(cx, cy, "Emergency\nTrigger / '0'\nDetected?", ha="center", va="center", fontsize=7.7, fontweight="bold", color=NAVY)
    arrow(6.25, 2.58, cx - 1.08, cy)

    # Upper branch: YES -> Emergency Fast-Path
    box(9.45, 3.30, 3.05, 1.50, "YES: Fast-Path (<300ms)", "Bypass LLM Queue\nLocked WHO / NDMA Audio\nBridge 112 ERSS + Family", "#FDEDEC", RED, hdr_col=RED)
    arrow(cx, cy + 1.02, 9.40, 4.02, col=RED, lbl="YES")

    # Lower branch: NO -> Pack-Locked Navigator
    box(9.45, 0.35, 3.05, 2.45, "NO: Pack-Locked RAG", "Lock 1 Mission Pack\n(PS-1 / II / III Isolated)\nAsk Minimal Facts Only\nCheck Missing Documents\nCite Approved Clauses", "#FEF5E7", ORANGE, hdr_col=ORANGE)
    arrow(cx, cy - 1.02, 9.40, 1.58, col=ORANGE, lbl="NO")

    # Column 5: Final Outputs & Audit
    box(13.15, 3.30, 2.60, 1.50, "Crisis Response", "Voice First-Aid Coaching\nDisaster Check-In (1/2/3)\nNearby Camp Directions", "#FDEDEC", RED, hdr_col=RED)
    box(13.15, 0.35, 2.60, 2.45, "PS-1 Outputs & Audit", "Service-Readiness JSON\nDocument Checklist\nCSC (6.5L+) / 14434 Refer\nSarvam / Bhashini TTS\n24h Audio Purge Log", "#EAFAF1", GREEN, hdr_col=GREEN)

    arrow(12.55, 4.05, 13.10, 4.05, col=RED)
    arrow(12.55, 1.58, 13.10, 1.58, col=GREEN)

    plt.tight_layout(pad=0.06)
    fig.savefig(ASSETS_DIR / "sih_v2_slide3_flowchart.png", dpi=300)
    plt.close(fig)


def make_economics_chart() -> None:
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(5.5, 4.35), dpi=300, gridspec_kw={"height_ratios": [1, 1.15]})
    fig.patch.set_facecolor("#FFFFFF")

    stages = [("VAD", 120, "#6C757D"), ("ASR", 250, BLUE), ("RAG+LLM", 400, NAVY), ("TTS", 280, ORANGE)]
    ax1.set_facecolor("#FFFFFF")
    left = 0
    for name, ms, col in stages:
        ax1.barh(["Normal Call Turn"], [ms], left=left, height=0.45, color=col)
        ax1.text(left + ms / 2, 0, f"{ms}ms\n{name}", ha="center", va="center", fontsize=7.0 if ms == 120 else 7.6, fontweight="bold", color="white")
        left += ms
    ax1.text(1062, 0, "1,050 ms", va="center", fontsize=8.4, fontweight="bold", color=NAVY)
    ax1.barh(["Emergency ('0')"], [260], height=0.45, color=RED)
    ax1.text(274, 1, "260 ms (Verified NDMA/WHO Audio)", va="center", fontsize=8.1, fontweight="bold", color=RED)
    ax1.set_xlim(0, 1260)
    ax1.set_ylim(-0.45, 1.45)
    ax1.grid(axis="x", linestyle="--", alpha=0.35, color="#CCCCCC")
    ax1.set_axisbelow(True)
    ax1.set_title("End-to-End Voice Latency Budget (ms)", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=6)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.tick_params(axis="y", labelsize=8.5, colors="#222222")
    ax1.tick_params(axis="x", labelsize=8, colors="#555555")

    channels = ["Offline App Pack", "App Call (WebRTC)", "Button Phone (SIP)"]
    tel = np.array([0.0, 0.0, 0.40])
    ai = np.array([0.0, 3.20, 3.20])
    ax2.set_facecolor("#FFFFFF")
    ax2.barh(channels, tel, height=0.46, color=ORANGE, label="Inbound SIP (~₹0.40/min)")
    ax2.barh(channels, ai, left=tel, height=0.46, color=NAVY, label="Indic Voice AI (~₹3.20/min)")
    ax2.text(0.10, 0, "₹0.00 / min (Cached locally)", va="center", fontsize=8.1, fontweight="bold", color=GREEN)
    ax2.text(3.28, 1, "₹3.20 / min (~₹9.60 / 3-min case)", va="center", fontsize=8.1, fontweight="bold", color="#222222")
    ax2.text(3.68, 2, "₹3.60 / min (~₹10.80 / 3-min call)", va="center", fontsize=8.1, fontweight="bold", color="#222222")
    ax2.set_xlim(0, 7.8)
    ax2.grid(axis="x", linestyle="--", alpha=0.35, color="#CCCCCC")
    ax2.set_axisbelow(True)
    ax2.set_title("Operating Cost per Active Minute (INR)", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=6)
    ax2.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.4)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.tick_params(axis="y", labelsize=8.5, colors="#222222")
    ax2.tick_params(axis="x", labelsize=8, colors="#555555")

    fig.text(0.02, 0.01, "Sources: Exotel/Plivo India SIP (~₹0.30–0.50/min) + Sarvam/Indic STT+LLM+TTS (~₹3.00–3.50/min)", fontsize=6.9, color="#555555")
    plt.tight_layout(rect=[0, 0.04, 1, 1], h_pad=1.3)
    fig.savefig(ASSETS_DIR / "sih_v2_slide4_economics.png", dpi=300)
    plt.close(fig)


def make_impact_diagram() -> None:
    fig, ax = plt.subplots(figsize=(12.2, 2.48), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 3.7)
    ax.axis("off")

    # Center platform hub
    hub = FancyBboxPatch((0.25, 0.55), 3.30, 2.55, boxstyle="round,pad=0.06,rounding_size=0.18", fc=NAVY, ec=NAVY)
    ax.add_patch(hub)
    ax.text(1.90, 2.25, "ALLROUNDER\nVoice Platform", ha="center", va="center", fontsize=11.0, fontweight="bold", color="white")
    ax.text(1.90, 1.15, "2G Calls + Mobile App\n22 Indian Languages\nINR 0 for Workers", ha="center", va="center", fontsize=7.8, color="#F9E79F", fontweight="bold")

    # 3 Stakeholder impact lanes
    lanes = [
        (2.50, "Informal & Daily-Wage Workers (38 Cr)", "Spots missing papers before CSC visits; prevents lost day's wage; logs unpaid overtime.", ORANGE, "#FEF5E7"),
        (1.40, "Migrant, Outdoor & Night Workers", "<300ms WHO/NDMA audio first-aid; proactive heatwave/flood calls; live language bridge.", RED, "#FDEDEC"),
        (0.30, "Public Infrastructure (6.5L+ CSCs & 112 ERSS)", "Receives structured Service-Readiness Case Files; slashes rejected forms & speeds 112 dispatch.", GREEN, "#EAFAF1"),
    ]
    for ly, ltitle, ldesc, lc, lbg in lanes:
        ax.annotate("", xy=(4.45, ly + 0.42), xytext=(3.62, 1.82), arrowprops=dict(arrowstyle="-|>", color=lc, lw=1.8, mutation_scale=12))
        card = FancyBboxPatch((4.50, ly), 11.20, 0.85, boxstyle="round,pad=0.03,rounding_size=0.12", fc=lbg, ec=lc, lw=1.3)
        ax.add_patch(card)
        ax.text(4.75, ly + 0.56, ltitle, ha="left", va="center", fontsize=8.8, fontweight="bold", color=NAVY)
        ax.text(4.75, ly + 0.24, ldesc, ha="left", va="center", fontsize=7.9, color="#222222")

    plt.tight_layout(pad=0.04)
    fig.savefig(ASSETS_DIR / "sih_v2_slide5_impact.png", dpi=300)
    plt.close(fig)


def make_research_chart() -> None:
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(5.5, 4.35), dpi=300, gridspec_kw={"height_ratios": [1, 1.15]})
    fig.patch.set_facecolor("#FFFFFF")

    labels_a = ["Feature-Phone Users", "e-Shram Registered", "Informal Workforce"]
    vals_a = [220, 318.9, 380]
    cols_a = [ORANGE, BLUE, NAVY]
    ax1.set_facecolor("#FFFFFF")
    bars_a = ax1.barh(labels_a, vals_a, height=0.50, color=cols_a)
    ax1.set_xlim(0, 455)
    ax1.grid(axis="x", linestyle="--", alpha=0.35, color="#CCCCCC")
    ax1.set_axisbelow(True)
    ax1.set_title("Target Population & Digital Reach (Millions)", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=6)
    for b, v in zip(bars_a, vals_a):
        txt = f"{v:.1f}M" if v == 318.9 else f"{int(v)}M"
        ax1.text(v + 7, b.get_y() + b.get_height() / 2, txt, va="center", fontsize=8.7, fontweight="bold", color="#222222")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.tick_params(axis="y", labelsize=8.5, colors="#222222")
    ax1.tick_params(axis="x", labelsize=8, colors="#555555")

    labels_b = ["AI / Voice Users", "Rural Internet Share", "Informal Job Share", "Vernacular Users"]
    vals_b = [44, 57, 89, 98]
    cols_b = [ORANGE, BLUE, NAVY, GREEN]
    ax2.set_facecolor("#FFFFFF")
    bars_b = ax2.barh(labels_b, vals_b, height=0.50, color=cols_b)
    ax2.set_xlim(0, 116)
    ax2.grid(axis="x", linestyle="--", alpha=0.35, color="#CCCCCC")
    ax2.set_axisbelow(True)
    ax2.set_title("Key Market Indicators Supporting Voice AI (%)", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=6)
    for b, v in zip(bars_b, vals_b):
        txt = "~89%" if v == 89 else f"{v}%"
        ax2.text(v + 2, b.get_y() + b.get_height() / 2, txt, va="center", fontsize=8.7, fontweight="bold", color="#222222")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.tick_params(axis="y", labelsize=8.5, colors="#222222")
    ax2.tick_params(axis="x", labelsize=8, colors="#555555")

    fig.text(0.02, 0.01, "Sources: ILO / MoLE PLFS (2024–25), e-Shram PIB, Counterpoint, IAMAI-Kantar (2025)", fontsize=7.0, color="#555555")
    plt.tight_layout(rect=[0, 0.04, 1, 1], h_pad=1.3)
    fig.savefig(ASSETS_DIR / "sih_v2_slide6_research.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    make_bulb_emblem()
    make_devices_mockup()
    make_architecture_flowchart()
    make_economics_chart()
    make_impact_diagram()
    make_research_chart()
    print("All SIH v2 visuals generated.")
