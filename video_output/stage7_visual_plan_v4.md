# STAGE 7 — VISUAL PLAN (v4)

## Design Principles
- **Callback-first:** Visuals reference the previous OX Alpha video's aesthetic
- **Data-first:** Every benchmark claim gets a chart or table
- **Reveal structure:** Mystery → confirmation → specs → benchmarks → landscape
- **Terminal aesthetic:** Dark backgrounds, monospace fonts, green/blue accents

## Color Palette
- Background: #0a0a0a (near-black)
- Primary accent: #00d4ff (electric blue)
- Data highlight: #00ff88 (neon green)
- Warning: #ff4444 (red)
- Text: #ffffff (white)
- Secondary: #888888 (gray)
- Zhipu brand: #ff6600 (orange)

---

## Scene-by-Scene Breakdown

| Scene | Duration | Narration Segment | Visual Type | Visual Description | On-Screen Text | Transition |
|-------|----------|-------------------|-------------|-------------------|----------------|------------|
| 1 | 5s | "Two weeks ago..." | Callback graphic | Split screen: left = OX Alpha mystery from prev video, right = "??" fading to "SOLVED" | MYSTERY → SOLVED | Wipe |
| 2 | 8s | "The fingerprinting pointed to Zhipu" | Evidence recap | 5 evidence cards cascade in: tokenizer, video encoder, audio, emoji, API config | 5 LINES OF EVIDENCE | Cascade |
| 3 | 10s | "Zhipu AI officially confirmed it" | Announcement graphic | Z.ai blog post screenshot, highlight "previously previewed as Ox Alpha" | CONFIRMED | Flash |
| 4 | 8s | "Zixuan Li went further" | Quote card | Large quote: "delivers stronger performance and significantly better stability" — Zixuan Li, GLM-5 team | "STRONGER + MORE STABLE" | Fade |
| 5 | 12s | "GLM-5.3-Flash is not a trimmed-down version" | Split comparison | Left: GLM-5.3 (744B, text-only, $1.40). Right: GLM-5.3-Flash (320B, multimodal, $0.15) — completely different | NOT A DISTILLATION | Contrast |
| 6 | 10s | "320 billion total parameters... 18 billion activated" | Spec card | Large "320B" with "18B ACTIVE" overlay, MoE routing diagram: 8 of 288 experts | 320B / 18B ACTIVE | Pop in |
| 7 | 8s | "Natively multimodal" | Icon grid | Three icons: text, image, video with "NATIVE" label, vs GLM-5.3 "TEXT ONLY" crossed out | TEXT + IMAGE + VIDEO | Cascade |
| 8 | 10s | "1 million token context" | Data card | Large "1M TOKENS" with context bar showing scale vs competitors | 1M TOKENS | Pop in |
| 9 | 15s | "The hybrid attention mechanism" | Architecture diagram | Animated layer diagram: 45 layers, 34 linear (blue), 11 sparse (green), mHC connections | HYBRID ATTENTION | Build |
| 10 | 10s | "3x attention computation, 4.4x KV cache" | Efficiency bars | Horizontal bars: GLM-5.3 vs Flash — computation 3.01x reduction, KV cache 4.44x reduction | 3x COMPUTE / 4.4x CACHE | Animate down |
| 11 | 8s | "mHC published by DeepSeek" | Attribution card | "mHC → DeepSeek 2025 → Zhipu 2026" flow with open-source badge | OPEN RESEARCH IN ACTION | Flow |
| 12 | 10s | "30 trillion tokens" | Training card | Large "30T TOKENS" with "MULTIMODAL" label and gradient background | 30T TOKENS | Zoom in |
| 13 | 8s | "$0.15 per million input tokens" | Price card | Large "$0.15/M" with "9x cheaper than GLM-5.3" subtitle | $0.15 / $0.50 | Pop in |
| 14 | 8s | "50% launch discount" | Promo card | "$0.075/M" with countdown "UNTIL SEPT 9" and clock icon | $0.075/M — LIMITED | Tick |
| 15 | 20s | "The benchmarks" | Full benchmark table | Animated table: GLM-5.3-Flash vs Claude Opus 4.8 vs GPT-5.6 Terra vs Gemini 3.7 Flash across 5 benchmarks | BENCHMARK COMPARISON | Row reveal |
| 16 | 12s | "DeepSWE: 63.4%" | Focus highlight | Zoom into DeepSWE row: 63.4% highlighted green, others grayed, source label "Z.ai chart" | DeepSWE v1.1 | Highlight |
| 17 | 12s | "AutomationBench: 48.8" | Focus highlight | Zoom into AutomationBench row: 48.8 highlighted, Claude 41.0 and GPT 37.2 dimmed | AutomationBench | Highlight |
| 18 | 10s | "GDPval: 1773 Elo" | Independent badge | GDPval row with "INDEPENDENT — Artificial Analysis" badge, 1773 highlighted | GDPval-AA v2 (Elo) | Badge |
| 19 | 10s | "Terminal Bench trails" | Honest card | Red-tinted card: "84.3 — Last but one" with all competitors listed above | ⚠️ TRAILS ON TERMINAL BENCH | Warning |
| 20 | 15s | "The cost war" | Price comparison chart | Horizontal bar chart: GLM-5.3-Flash $0.075 vs DeepSeek V4 $1.32 vs GLM-5.3 $1.40 vs Claude Opus $2.34 | COST PER 1M INPUT TOKENS | Animate |
| 21 | 10s | "Gemini 3.7 Flash jumped 49→65.3" | Progress arrow | Arrow: 49.0% → 65.3% on DeepSWE in 3 weeks, Google logo | GEMINI 3.7: +16.3% | Arrow |
| 22 | 10s | "Qwen3.8-27B on consumer hardware" | Size comparison | Small model icon: "27B" running on laptop, vs large "320B" server | 27B ON YOUR LAPTOP | Pop in |
| 23 | 15s | "Astra solved 10 math problems" | Incident graphic | OpenAI logo, "10 UNSOLVED PROBLEMS", "$2,000 COMPUTE", "PAUSED" stamp | ASTRA: SOLVED + PAUSED | Stamp |
| 24 | 10s | "EU Article 50 enforcement" | Regulation card | EU flag, "ARTICLE 50", "AUG 2", "€15M FINE" | EU AI ACT: ENFORCED | Alert |
| 25 | 12s | "DeepSeek V4 Pro at $1.32" | Price card | DeepSeek logo, "$1.32/M", "14x MORE THAN CHEAPEST" | DEEPSEEK V4 PRO | Pop in |
| 26 | 8s | "Gemini hit 1 billion users" | Milestone card | Large "1B USERS" with Google/Gemini logo, "MATCHING CHATGPT" | 1B MONTHLY USERS | Zoom |
| 27 | 12s | "The identity reveal settles it" | Forensic win | Checkmark over 5 evidence cards from scene 2, all green | FORENSICS: CONFIRMED | Confirm |
| 28 | 10s | "Architecture is genuinely new" | Tech highlight | Layer diagram from scene 9 with "NEW" badge | ARCHITECTURE: NEW | Badge |
| 29 | 10s | "Pricing sets a new floor" | Floor graphic | Price chart with GLM-5.3-Flash at bottom, all others above | NEW PRICE FLOOR | Drop |
| 30 | 10s | "GLM-5.3 weights still not released" | Missing card | GLM-5.3 logo with "WEIGHTS: MISSING" and X mark, GLM-5.3-Flash with "WEIGHTS: MIT" and checkmark | GLM-5.3: STILL LOCKED | Contrast |
| 31 | 8s | "The anonymous model was an early build" | Reveal card | OX Alpha logo morphing into GLM-5.3-Flash logo | OX ALPHA → GLM-5.3-FLASH | Morph |
| 32 | 8s | "Subscribe" | CTA | Channel branding, subscribe button, "NEXT VIDEO" | SUBSCRIBE | Fade |

## Visual Style Notes
- **Callback visual language:** Scenes 1-2 reference the previous video's aesthetic
- **Reveal structure:** Scenes 3-4 are the confirmation; scenes 5-12 are the deep dive
- **Data density:** Scenes 15-20 are benchmark-heavy with animated tables
- **Honest reporting:** Scene 19 explicitly shows where the model trails
- **Total scenes:** 32
- **Estimated visual complexity:** High — requires chart/infographic creation tools
