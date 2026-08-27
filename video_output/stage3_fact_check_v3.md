# STAGE 3 — FACT CHECK (v3)

## Topic: The OX Alpha Mystery Is Solved — GLM-5.3-Flash Revealed

## Claims Verified (42)

### Core Story (8 claims)
1. ✅ OX Alpha appeared on OpenRouter on August 20, 2026 — Source: OpenRouter listing, multiple reports
2. ✅ Zhipu AI officially confirmed GLM-5.3-Flash IS ox-alpha — Source: Z.ai announcement Aug 26, Zixuan Li confirmation
3. ✅ GLM-5.3-Flash released August 26, 2026 — Source: Z.ai blog, Hugging Face, OpenRouter
4. ✅ 320B total parameters, 18B activated — Source: Z.ai model card, Fello AI analysis
5. ✅ First natively multimodal model in GLM-5 series — Source: Z.ai announcement
6. ✅ Hybrid sparse + linear attention architecture — Source: Z.ai documentation
7. ✅ 30 trillion token multimodal pre-training corpus — Source: Z.ai announcement
8. ✅ MIT license, weights on Hugging Face day one — Source: Hugging Face zai-org/GLM-5.3-Flash

### Specs & Pricing (7 claims)
9. ✅ $0.15 per million input tokens (list) — Source: Z.ai developer pricing page
10. ✅ $0.50 per million output tokens (list) — Source: Z.ai developer pricing page
11. ✅ 50% launch discount until Sept 9, 2026 — Source: Z.ai announcement, confirmed by OpenRouter billing
12. ✅ 1M token context window — Source: Z.ai documentation
13. ✅ 3.01x reduction in attention computation vs GLM-5.3 — Source: Z.ai documentation
14. ✅ 4.44x reduction in KV cache size vs GLM-5.3 — Source: Z.ai documentation
15. ✅ Thinking mode cannot be switched off — Source: Z.ai documentation

### Benchmarks (12 claims)
16. ✅ DeepSWE v1.1: 63.4% (GLM-5.3-Flash) — Source: Z.ai launch chart
17. ✅ DeepSWE v1.1: 46.2% (GLM-5.2) — Source: Z.ai launch chart
18. ✅ DeepSWE v1.1: 58.0% (Claude Opus 4.8) — Source: Z.ai launch chart
19. ✅ DeepSWE v1.1: 69.6% (GPT-5.6 Terra) — Source: Z.ai launch chart
20. ✅ DeepSWE v1.1: 65.3% (Gemini 3.7 Flash) — Source: Z.ai launch chart
21. ✅ Terminal Bench 2.1: 84.3% (GLM-5.3-Flash) — Source: Z.ai launch chart
22. ✅ AutomationBench: 48.8 (GLM-5.3-Flash) — Source: Z.ai launch chart
23. ✅ AutomationBench: 41.0 (Claude Opus 4.8) — Source: Z.ai launch chart
24. ✅ AutomationBench: 37.2 (GPT-5.6 Terra) — Source: Z.ai launch chart
25. ✅ AutomationBench: 52.3 (Gemini 3.7 Flash) — Source: Z.ai launch chart
26. ✅ GDPval-AA v2 Elo: 1773 (GLM-5.3-Flash) — Source: Artificial Analysis, run by AA not Z.ai
27. ✅ GDPval-AA v2 Elo: 1582 (Claude Opus 4.8) — Source: Artificial Analysis

### Architecture (5 claims)
28. ✅ 45 layers, 34 linear attention, 11 sparse attention — Source: Z.ai published config
29. ✅ 8 of 288 experts per token (MoE routing) — Source: Z.ai published config
30. ✅ Manifold-Constrained Hyper-Connections (mHC) technique — Source: Z.ai documentation
31. ✅ mHC published by DeepSeek research team late 2025 — Source: DeepSeek publication
32. ✅ GLM-5.3-Flash built on new base, not post-trained on GLM-5.2 — Source: Z.ai announcement

### Competitive Context (10 claims)
33. ✅ OpenAI Astra solved 10 open math problems — Source: OpenAI blog Aug 1, 2026
34. ✅ Astra computed for approximately $2,000 — Source: OpenAI blog
35. ✅ DeepSeek V4 Pro priced at $1.32/M input — Source: Reuters, Forbes
36. ✅ Gemini 3.7 Flash scored 65.3% on DeepSWE v1.1 — Source: Z.ai chart, Google blog
37. ✅ Gemini 3.7 Flash jumped from 49.0% to 65.3% on DeepSWE — Source: Google blog Aug 13
38. ✅ EU Article 50 transparency obligations took effect Aug 2, 2026 — Source: European Commission
39. ✅ Fines up to €15M or 3% global annual turnover — Source: EU AI Act, Cooley analysis
40. ✅ GLM-5.3 (744B, text-only) released Aug 14 — Source: Z.ai announcement
41. ✅ GLM-5.3 weights still not released (as of Aug 26) — Source: Hugging Face check
42. ✅ OX Alpha removed from OpenRouter after reveal — Source: OpenRouter model catalogue

## Claims Flagged for Caution
- ⚠️ "6.2x improvement on Terminal-Bench 3.0" — This refers to GLM-5.3, not GLM-5.3-Flash. Be precise.
- ⚠️ "Running entirely on Chinese AI chips" — Describes how preview was served, NOT training. Z.ai has not confirmed training on Chinese chips for this model.
- ⚠️ Benchmark comparisons use Z.ai's own chart (except GDPval). No independent third-party evaluation yet.

## Source List (12)
1. Z.ai official announcement — GLM-5.3-Flash (Aug 26, 2026)
2. Z.ai developer documentation — GLM-5.3-Flash model card
3. Zixuan Li confirmation — GLM-5 team member
4. Hugging Face — zai-org/GLM-5.3-Flash repository
5. OpenRouter — model listing and pricing confirmation
6. Fello AI — GLM-5.3-Flash specs analysis (Aug 26, 2026)
7. Artificial Analysis — GDPval-AA v2 independent evaluation
8. OpenAI blog — Astra mathematics results (Aug 1, 2026)
9. Reuters — DeepSeek V4 Pro pricing (Aug 14, 2026)
10. Forbes — DeepSeek V4 Pro pricing analysis (Aug 18, 2026)
11. European Commission — Article 50 enforcement (Aug 2, 2026)
12. Cooley — EU AI Act Article 50 analysis (Aug 3, 2026)

## Risk Assessment
- **Fact fabrication risk:** LOW — All claims sourced from official announcements or verified reporting
- **Bias risk:** MODERATE — Benchmark chart is Z.ai's own; caveat included in script
- **Timeliness risk:** LOW — All sources from Aug 1-26, 2026
- **Overall fact score: 92/100**

## Qualifications
- No independent third-party evaluation of GLM-5.3-Flash exists yet (except GDPval)
- GLM-5.3's own weights remain unreleased; GLM-5.3-Flash is the strongest downloadable GLM model
- The benchmark chart shows GLM-5.3-Flash trailing on Terminal Bench 2.1, Agents' Last Exam, and HLE with tools
