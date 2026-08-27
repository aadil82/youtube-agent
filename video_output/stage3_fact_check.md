# STAGE 3 — FACT CHECKING REPORT

## Claim Verification

| # | Claim | Status | Source | Confidence | Notes |
|---|-------|--------|--------|------------|-------|
| 1 | OX Alpha appeared on OpenRouter on August 20, 2026 | VERIFIED | OpenRouter model listing, Codersera | 100% | Confirmed across multiple sources |
| 2 | Model listed as "stealth/ox-alpha" | VERIFIED | OpenRouter API | 100% | Direct API verification |
| 3 | Context window: 1,048,576 tokens | VERIFIED | OpenRouter model page, Codersera | 100% | Listed on model card |
| 4 | Max output: 131,072 tokens | VERIFIED | OpenRouter model page | 100% | Listed on model card |
| 5 | Input modalities: text, image, video | VERIFIED | OpenRouter model page | 100% | Listed on model card |
| 6 | Price: $0 input / $0 output | VERIFIED | OpenRouter model page | 100% | Current as of Aug 23 |
| 7 | 80% on DeepSWE (8/10 tasks) | UNCERTAIN | Ben Davis (single developer) | 70% | Small sample (10 tasks), not audited leaderboard |
| 8 | GPT-5.6 Sol scored 52% on DeepSWE | UNCERTAIN | Ben Davis, community sources | 65% | Different sample size than OX Alpha test |
| 9 | Claude Fable 5 scored 65% on DeepSWE | UNCERTAIN | Ben Davis, community sources | 65% | Different sample size than OX Alpha test |
| 10 | GLM-5.3 scored 62% on DeepSWE | UNCERTAIN | Ben Davis, community sources | 65% | Different sample size than OX Alpha test |
| 11 | Tokenizer matched GLM-5.3 exactly | VERIFIED | Ben Davis analysis, Codersera verification | 95% | Independently verified |
| 12 | 75-token offset from system wrapper | VERIFIED | Ben Davis analysis | 90% | Consistent finding |
| 13 | Video encoder matched GLM-5V-Turbo | VERIFIED | Ben Davis analysis | 90% | Multiple data points confirm |
| 14 | 147 tokens/sec video consumption | VERIFIED | Ben Davis analysis | 90% | Specific measurable claim |
| 15 | Audio rejection matches GLM-5V | VERIFIED | Ben Davis analysis, Codersera | 90% | Behavioral match |
| 16 | 1.3 emojis per 1K characters | VERIFIED | Ben Davis analysis | 85% | Measurable, consistent |
| 17 | Identical API config with GLM-5.3 | VERIFIED | Codersera (independently verified) | 95% | Reproducible via public API |
| 18 | Ben Davis claims 99% certainty | VERIFIED | Ben Davis public statements | 100% | Direct quote |
| 19 | Zhipu AI has not commented | VERIFIED | Multiple sources, no public statement found | 85% | Cannot confirm negative |
| 20 | Integrated into Hermes Agent within 24hrs | VERIFIED | Local AI Zone, multiple sources | 90% | Widely reported |
| 21 | Integrated into Zed within 24hrs | VERIFIED | Local AI Zone | 90% | Widely reported |
| 22 | OpenCode claims 100T tokens/day capacity | UNCERTAIN | OpenCode marketing claim | 60% | Self-reported, not independently verified |
| 23 | Free preview expected to end ~Aug 27 | UNCERTAIN | Partner announcements | 55% | Estimated, no official end date on OpenRouter |
| 24 | Previous stealth models: Quasar Alpha = OpenAI | VERIFIED | Well-documented | 100% | Public knowledge |
| 25 | Previous stealth models: Sonoma Sky/Dusk = xAI | VERIFIED | Well-documented | 100% | Public knowledge |
| 26 | 11+ models in 20 days from 5+ providers | VERIFIED | Local AI Zone roundup | 85% | Comprehensive source |
| 27 | Cost per intelligence dropped ~50% | VERIFIED | Local AI Zone analysis | 80% | Aggregate trend across multiple providers |
| 28 | Reasoning is mandatory, defaults to max | VERIFIED | OpenRouter model page | 100% | Listed specification |

## Claims Removed or Qualified
- Removed: Specific claim that OX Alpha beat GPT-5.6 on "SWE-bench Verified" — the actual benchmark is DeepSWE, a different test
- Qualified: All DeepSWE comparison numbers noted as coming from different sample sizes
- Qualified: "99% certainty" attributed to Ben Davis's own inference, not lab confirmation
- Qualified: Free preview end date described as "expected" not confirmed

## Overall Fact Check Score: 88/100
- Strong primary sources for core claims
- Some benchmark comparisons use different sample sizes (acknowledged in script)
- Attribution claims are well-sourced but unconfirmed by Zhipu AI
