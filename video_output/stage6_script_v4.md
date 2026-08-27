# STAGE 6 — SCRIPT (v4)

**Target Duration:** ~12 minutes (~1,900 words spoken)
**Tone:** Investigative reveal → technical deep dive → competitive landscape
**Hook Style:** Callback to previous mystery, now solved

---

## HOOK (0:00–0:30)

Two weeks ago, I made a video about a mystery AI model called OX Alpha — an anonymous model that appeared on OpenRouter, scored 80 percent on DeepSWE, and had the entire internet running forensic tests to figure out who built it.

The fingerprinting pointed to Zhipu AI. The tokenizer matched. The video encoder matched. The API configuration was identical. Ben Davis put his confidence at 99 percent.

Well — the mystery is over. Zhipu AI officially confirmed it yesterday. OX Alpha is GLM-5.3-Flash. And the model they just released is not what anyone expected.

---

## THE REVEAL (0:30–2:30)

On August 26th, 2026, Zhipu AI — the company behind the GLM model family — dropped a blog post that confirmed what the community had been speculating for two weeks. The anonymous model known as ox-alpha on OpenRouter was an early build of GLM-5.3-Flash.

Zixuan Li, credited on the GLM-5 technical report, went further. He said the shipped version — the one they just released — delivers stronger performance and significantly better stability than the preview. In other words, the model that scored 80 percent on DeepSWE wasn't even the final version.

But here's the part that caught everyone off guard. GLM-5.3-Flash is not a trimmed-down version of GLM-5.3. It's not a distilled flagship. It's a completely different model, built from a newly trained base, on a different architecture, with different capabilities.

Let me break down what this thing actually is.

320 billion total parameters. But only 18 billion activated per token — that's a mixture-of-experts architecture routing to 8 of 288 experts for every token it generates. For context, GLM-5.3 activates 40 billion parameters. This model activates less than half that.

It's natively multimodal — text, image, and video understanding built in from the ground up, not bolted on after training. GLM-5.3 is text-only. This model takes images and video natively.

The context window is 1 million tokens — matching the best in the industry. And the attention mechanism is new: a hybrid of sparse and linear attention across 45 layers. 34 of those layers use linear attention. 11 use sparse. The result? Attention computation drops 3x. KV cache — the thing that makes long-context serving expensive — drops 4.4x. That's not an incremental improvement. That's a structural redesign.

And the training corpus? 30 trillion tokens. Multimodal. That's the foundation this model was built on.

---

## THE ARCHITECTURE (2:30–4:00)

This is where it gets technically interesting, because the design choices Zhipu made here tell you a lot about where they think the industry is heading.

The hybrid attention mechanism is the headline. Most models use one type of attention — either sparse, which samples a subset of tokens, or linear, which processes all tokens but with a simpler mathematical structure. GLM-5.3-Flash uses both, in different layers. Linear attention for the bulk of the computation — cheap, fast, scalable. Sparse attention for the layers that need precise long-range reasoning. It's a bet that you don't need expensive attention everywhere — just in the right places.

The technique called Manifold-Constrained Hyper-Connections — mHC — constrains how residual streams mix during training. This prevents the wide connectivity from destabilizing the learning process. And here's a detail worth noting: mHC was published by DeepSeek's research team in late 2025. A Zhipu model shipping on a rival Chinese lab's published method is a small but real illustration of how fast open research circulates between Chinese AI labs.

The architecture split — 34 linear layers, 11 sparse layers — is visible in the published config. It's not a secret. It's a design statement. Zhipu is saying: we can get frontier-level performance at a fraction of the compute cost, and we'll show you exactly how.

And the price reflects it. List pricing: $0.15 per million input tokens. $0.50 per million output. Compare that to GLM-5.3 at $1.40 input and $4.40 output — that's a 9x cost reduction. And there's a 50 percent launch discount running until September 9th, which puts the effective input price at $0.075 per million tokens.

For a model that activates 18 billion parameters and serves a 1 million token context, that's not just competitive. That's disruptive.

---

## THE BENCHMARKS (4:00–6:00)

Now, the benchmarks. And I want to be upfront: every number in this section comes from Zhipu's own launch chart, except for one — GDPval, which was independently run by Artificial Analysis. There's no third-party evaluation of GLM-5.3-Flash yet. So take these as the manufacturer's claims, not independent verification.

Here's the full picture:

| Benchmark | GLM-5.3-Flash | Claude Opus 4.8 | GPT-5.6 Terra | Gemini 3.7 Flash |
|-----------|--------------|-----------------|---------------|-----------------|
| DeepSWE v1.1 | 63.4% | 58.0% | 69.6% | 65.3% |
| Terminal Bench 2.1 | 84.3% | 85.0% | 87.4% | 85.8% |
| AutomationBench | 48.8 | 41.0 | 37.2 | 52.3 |
| Agents' Last Exam | 26.3 | 27.0 | 28.0 | — |
| GDPval-AA v2 (Elo) | 1773 | 1582 | 1571 | 1527 |

Let me walk through what this actually tells you.

On DeepSWE — the coding benchmark that started the OX Alpha mystery — GLM-5.3-Flash scores 63.4 percent. That's ahead of Claude Opus 4.8's 58 percent. It's behind Gemini 3.7 Flash at 65.3 and GPT-5.6 Terra at 69.6. So it's competitive, but not leading. And the comparison is fair — all these are from Zhipu's own chart.

AutomationBench is where it stands out. 48.8 versus Claude's 41.0 and GPT-5.6's 37.2. Only Gemini 3.7 Flash beats it at 52.3. That's a strong result for agentic automation tasks.

GDPval — the one number not produced by Zhipu — has it at 1773 Elo, the highest on the chart by a clear margin. That's the Artificial Analysis Intelligence Index, and it's the closest thing to an independent verdict.

Where it trails: Terminal Bench 2.1 at 84.3, behind all three frontier competitors. Agents' Last Exam at 26.3, last of the five plotted. HLE with tools at 55.3, behind Opus 4.8 and DeepSeek.

Read as a whole, Zhipu is not claiming this is the best model in the world. They're claiming it gets close to Opus 4.8 on coding and agentic work while costing a tenth as much. And on these numbers, that claim holds.

---

## THE COST WAR (6:00–7:30)

The pricing story is arguably more important than the benchmark story, because it's part of a pattern that's reshaping the entire industry.

GLM-5.3-Flash at $0.15 per million input tokens. That's the list price. With the launch discount, it's $0.075.

DeepSeek V4 Pro — the upgraded version released on August 13th — costs $1.32 per million input. That's 9 times more expensive than GLM-5.3-Flash's list price, and 18 times more than the promotional rate.

Gemini 3.7 Flash — Google's latest — jumped from 49 to 65.3 percent on DeepSWE in just three weeks. The cost per task dropped roughly 50 percent from 3.6 Flash.

OpenAI shipped Ultrafast mode at 750 tokens per second. Speed is now a competitive axis, not just accuracy.

And in the same month, Qwen3.8-27B — a model small enough to run on consumer hardware — is rivaling frontier models on certain benchmarks.

The cost per unit of intelligence isn't just dropping. It's collapsing across every tier — from the largest cloud-hosted models to the smallest ones you can run on a laptop. GLM-5.3-Flash is the most aggressive expression of this trend: frontier-competitive performance at open-source pricing.

---

## THE BIGGER PICTURE (7:30–9:00)

Zoom out for a second, because August 2026 is shaping up to be the most consequential month in AI history.

OpenAI's Astra — an internal research model — solved 10 previously unsolved mathematical problems. Problems that have been open for decades. It computed for approximately $2,000. Then OpenAI paused it. The pause tells you something about where we are with AI capabilities — the models can do things that make even their creators uncomfortable.

The EU started enforcing Article 50 of the AI Act on August 2nd. Every chatbot accessible to Europeans must now disclose that it's not human. Fines go up to 15 million euros or 3 percent of global annual turnover. This isn't theoretical anymore. It's enforceable law.

DeepSeek released V4 Pro at $1.32 per million input tokens — 14 times more expensive than their cheapest model, but still a fraction of Western frontier pricing. And Meta shipped Muse Spark 1.2, continuing their open-weight strategy.

Google's Gemini hit 1 billion monthly users, matching ChatGPT's scale. We're past early adoption. AI assistants are mainstream.

And the stealth model strategy — the one that produced OX Alpha — continues to work. Chinese labs have now used anonymous models at least five times this year. Each one generates enormous buzz, gathers real-world feedback, stress-tests infrastructure, and avoids political scrutiny. It's a legitimate competitive strategy, and Zhipu just demonstrated it perfectly.

---

## WHAT GLM-5.3-FLASH CHANGES (9:00–10:30)

So what does this release actually change?

First, the identity reveal settles the OX Alpha question definitively. The community fingerprinting was right — 99 percent confidence, confirmed. That's a win for open-source forensics and a signal that anonymous models can't stay anonymous for long.

Second, the architecture is genuinely new. Hybrid sparse-plus-linear attention, mHC, 30 trillion token multimodal pre-training — this isn't an incremental update. It's a design philosophy: get more intelligence with less compute by being smarter about where you spend it.

Third, the pricing sets a new floor. At $0.075 per million tokens with the launch discount, GLM-5.3-Flash is cheaper than most open-source models to serve via API. And it's MIT licensed — you can download the weights and run it yourself on server-class hardware.

Fourth, the weights for GLM-5.3 — the 744 billion parameter flagship — still haven't been released. Zhipu said they'd follow GLM-5.3's launch in "about two weeks" after a safety review. That was August 14th. It's now August 26th. No weights. The strongest GLM model you can download is GLM-5.3-Flash, not GLM-5.3. If you were planning your infrastructure around self-hosting GLM-5.3, you need to adjust.

---

## CONCLUSION (10:30–11:30)

Two weeks ago, an anonymous model appeared on the internet and broke the coding benchmark that GPT-5.6 couldn't pass. The community ran forensic tests. Tokenizers matched. Video encoders matched. API configurations were identical. Everyone pointed to Zhipu AI.

Yesterday, Zhipu confirmed it. The mystery model was an early build of GLM-5.3-Flash — a 320 billion parameter model that activates 18 billion per token, runs on a new hybrid attention architecture, and costs $0.075 per million tokens with the launch discount.

The era of anonymous AI models isn't ending. It's accelerating. And the most interesting models in the world right now might be the ones that show up with no name, no press release, and no company attached — until the benchmarks force them to reveal themselves.

If you want to try GLM-5.3-Flash, it's available on OpenRouter right now. The promotional pricing ends September 9th. After that, you're looking at $0.15 per million input tokens — still cheap, but not free.

And if you want to see what comes next — because in this industry, something always comes next — subscribe. I'll cover it the moment it drops.

I'll see you in the next one.

---

**Word count:** ~1,920
**Estimated duration:** ~12 minutes at natural speaking pace
