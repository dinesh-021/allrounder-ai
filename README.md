# ALLROUNDER — Voice-First AI for Every Worker & Citizen

<p align="center">
  <img src="assets_v2/allrounder_logo.png" alt="ALLROUNDER Logo" width="120" />
</p>

**Team:** `FRIENDS`  
**Competition:** EY Techathon 7.0 — Round 1 Idea Submission  
**Track / Category:** Software (Cloud Telecom SIP Voice AI + Flutter Android/iOS Mobile App)  
**Theme:** All-India 22 Scheduled Languages & Code-Mixing · Citizen Welfare, Daily Work Struggles & Disaster Relief (All 3 Missions in One)

---

## 1. Problem & Ground Reality
India's **~38 Crore informal workers** (including **31.89 Crore e-Shram UANs**, **54.28% women**) and **~220M 2G feature/button-phone users** face three daily barriers when trying to access welfare schemes, resolve workplace issues, or survive emergencies:
1. **The Smartphone & Literacy Wall:** Portals and apps require smartphones, mobile data, and English literacy—shutting out daily-wage earners who only have a 2G keypad phone.
2. **Wasted Daily Wages at CSCs:** Workers travel miles to Common Service Centres (CSCs) only to learn a required document is missing or unclear, losing an entire day's pay.
3. **Critical Site & Disaster Latency:** During burns, electric shocks, heatwaves (~2% GDP labor productivity loss), floods, or wage theft disputes on remote worksites, callers need immediate, vernacular, zero-hallucination action—not hold music or complex IVR trees.

---

## 2. Proposed Solution: One Voice AI, Two Channels

<p align="center">
  <img src="assets_v2/sih_v2_slide2_devices.png" alt="Dual-Channel Interface: 2G Button Phone and Smartphone App" width="760" />
</p>

- **2G Button Phones (Zero Internet Needed):** Missed-call **toll-free callback** connects callers directly to native conversational voice AI. No smartphone, no app install, no internet, and no English reading needed.
- **Android & iOS App (Flutter):** 1-tap WebRTC voice agent, camera/photo diagnosis, GPS-pinned **SOS**, voice overtime/wage logbook, and **INR 0/min offline safety guides**.
- **All 3 Missions in One (Strictly Pack-Isolated):**
  - **Challenge I — Service Readiness (Primary PS-1):** Converts spoken citizen needs into a source-cited **Service-Readiness Case File (JSON)**, missing-document checklist, and alternate proof list before visiting **6.5L+ CSCs** or calling helpline **14434** (never issues official eligibility rulings).
  - **Challenge II — Daily Worker Copilot:** On-job troubleshooting, migrant worker two-way live voice translation across 22 Indian languages, unpaid wage/overtime logging, proactive IMD/NDMA cyclone/flood/WBGT heatwave alerts, and `<300ms` **Press `0` Emergency Bypass**.
  - **Challenge III — Contractor Compliance Pack:** Strictly isolated contractor session context for safety & wage verification without cross-pack contamination.

### Innovation & Uniqueness
- **Code-Mixed Barge-In Speech:** Understands natural **Hinglish / Tanglish** and all **22 scheduled Indian languages**, pausing within **<250ms** when interrupted in noisy construction or factory environments.
- **Zero-LLM Emergency Bypass (`260ms`):** Pressing `0` on any keypad phone or speaking *"fire / shock / bleeding"* bypasses generative LLM latency and streams pre-verified **WHO/NDMA audio coaching** in **260ms** with warm routing to **ERSS 112**, guaranteeing zero hallucination risk.

---

## 3. Technical Architecture & Methodology Flowchart

<p align="center">
  <img src="assets_v2/sih_v2_slide3_flowchart.png" alt="ALLROUNDER Dual-Path Voice Process Flowchart" width="880" />
</p>

### Architecture Stack
| Layer | Technologies Used | Purpose |
| --- | --- | --- |
| **Telecom & App** | Exotel / Plivo SIP, Flutter (Android & iOS) | 2G button-phone missed-call SIP + WebRTC / camera / offline app |
| **Media & Audio** | LiveKit / Pipecat, RNNoise, Silero VAD | 8 kHz telephony denoising + `<250ms` barge-in detection |
| **Indian Speech AI** | Bhashini ULCA, IndicConformer, Sarvam TTS | 22 scheduled Indian languages + real-time code-mixing |
| **Logic & Data** | Python FastAPI, LangGraph, PostgreSQL, Redis | Pack-locked RAG, Case File JSON output, 24-hour audio purge TTL |

### PS-1 Stress-Condition Safeguards
- **Noisy Audio:** Real-time denoising + voice/DTMF `"Press 1 to confirm"` verification.
- **Mid-Call Language Switch:** Per-utterance language ID preserves collected session state slots across switches.
- **Ambiguity Guardrail:** Marks field as `Uncertain` and asks one focused clarifying question (never guesses).
- **Missing Document Handling:** Generates an interim gap checklist plus valid alternate proofs.
- **Out-of-Scope Safety:** Polite refusal + warm transfer to **CSC / 14434 / 112 ERSS**.

---

## 4. Feasibility, Risks & Unit Economics

<p align="center">
  <img src="assets_v2/sih_v2_slide4_economics.png" alt="Performance and Unit Economics Proof" width="680" />
</p>

- **Performance Proof:** Normal conversational voice turns complete in **~1.05s**; emergency coaching triggers in **260ms**; offline smartphone safety guides run at **INR 0/min**.
- **Unit Economics:** **~INR 3.60/min** (~INR 10.80 per 3-minute full Case File call), kept **zero cost to workers** via CSR / state welfare sponsorship.

| Challenge / Risk | Impact if Unhandled | Overcoming Strategy |
| --- | --- | --- |
| 2G signal dead zones | Dropped calls mid-checklist | Redis session resume + offline app safety guide |
| Rare rural sub-dialects | Higher ASR word error rate | DTMF `1/2` confirmation fallback + human CSC transfer |
| AI eligibility guessing | Wrong advice / disqualification | Strict single-pack retrieval + mandatory `Uncertain` flag |
| Medical / crisis latency | Delay during site injury | `0` / SOS bypasses LLM -> `260ms` locked WHO/NDMA audio |
| Worker data privacy | Sensitive Aadhaar exposure | Tokenized caller ID + automatic **24h audio purge** |

---

## 5. Social, Economic & Safety Impact

<p align="center">
  <img src="assets_v2/sih_v2_slide5_impact.png" alt="Target Audience Impact Ecosystem" width="840" />
</p>

- **Social Inclusion:** Closes the 220M feature-phone divide and serves India's 31.89 Cr e-Shram workers (54.28% women) and internal migrants via two-way regional voice translation.
- **Economic Protection:** Pre-checks missing documents before workers spend travel fare/wages visiting a CSC, logs overtime in voice to resolve wage disputes, and mitigates ~2% GDP heatwave productivity losses.
- **Golden-Hour Safety & Climate Resilience:** `<300ms` verified first-aid voice coaching + `112` ERSS escalation and IMD/NDMA cyclone, flood, and heat alerts (`Press 1/2/3` mass safety check-ins).

---

## 6. Market Research, Datasets & Phased Roadmap

<p align="center">
  <img src="assets_v2/sih_v2_slide6_research.png" alt="Market Research Summary" width="660" />
</p>

### Verified Official Datasets & References
- **Informal Workforce & e-Shram:** Ministry of Labour & Employment (`labour.gov.in`, `eshram.gov.in`, `pib.gov.in`) — `31.89 Cr` e-Shram UANs; ILO & PLFS 2024–25 (`~38 Cr` informal workers, `88–90%` share).
- **Feature Phones & Vernacular Usage:** Counterpoint Research (`~220M` feature phones in India); IAMAI-Kantar *Internet in India 2025* (`958M` users, `57%` rural, `98%` regional language preference, `44%` AI/voice usage).
- **Indian Speech & Code-Mixing:** Bhashini ULCA (`bhashini.gov.in`) & AI4Bharat IIT Madras (`ai4bharat.iitm.ac.in`) — IndicConformer, IndicWhisper & Nirantar 22-language corpora.
- **Emergency, CSC & Heat Loss Data:** MHA ERSS `112` (36 States/UTs); MeitY PIB (`6.5L+` Common Service Centres); NDMA Guidelines & IIED / *Lancet* (`~2%` GDP heat productivity loss).
- **Telecom & Voice AI Pricing:** Exotel / Plivo inbound SIP (`~INR 0.30–0.50/min`) & Sarvam AI INR voice pricing (`~INR 3.00–3.50/min`).

### Phased Rollout Plan
1. **Phase 1 (Weeks 1–4):** 5-language SIP + Flutter App MVP, PS-1 Case File output, and 150 noisy/code-mixed call evaluation harness (`≥98%` citation precision).
2. **Phase 2 (Months 2–3):** Expand to all 22 scheduled Indian languages via Bhashini ULCA, 1,000-worker pilot & partner CSC integration.
3. **Phase 3 (Months 4–6):** Live IMD/NDMA weather alerts, mass check-in campaigns & Challenge III Contractor Compliance Packs.

---

## 7. Files Included in This Repository
- [ALLROUNDER_EY_Techathon_7_FRIENDS.pptx](ALLROUNDER_EY_Techathon_7_FRIENDS.pptx) — Complete 6-slide SIH-format EY Techathon 7.0 Round 1 submission deck
- [generate_sih_v2_visuals.py](generate_sih_v2_visuals.py) — Python generator for the custom `ALLROUNDER` emblem, dual-device UI mockup, process flowchart, economics charts, impact ecosystem & market research graphics
- [build_sih_v2_deck.py](build_sih_v2_deck.py) — Python (`python-pptx`) slide deck builder
- [assets_v2/](assets_v2/) — Generated high-resolution PNG diagrams, charts & custom logo
- [requirements.txt](requirements.txt) — Python dependencies to regenerate all visuals & PPTX slides

### Regenerating the Deck
```bash
pip install -r requirements.txt
python generate_sih_v2_visuals.py
python build_sih_v2_deck.py
```
