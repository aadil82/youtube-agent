# STAGE 6 — SCRIPT

**Target Duration:** ~8 minutes (approximately 1,200 words spoken)
**Tone:** Intelligent, conversational, technically informed, suspenseful

---

## HOOK (0:00–0:30)

Three days ago, a completely anonymous AI model appeared on OpenRouter. No company name. No announcement. No press release. Just a model called "stealth/ox-alpha" — and within hours, developers everywhere started testing it. What they found stopped them in their tracks.

This unnamed model scored 80% on DeepSWE, a hard software engineering benchmark. GPT-5.6 Sol? 52%. Claude Fable 5? 65%. A model with no identified creator just outperformed every major Western frontier system on one of the toughest coding tests in the world.

And here's the thing — it's free. Completely free. For at least one more week.

So who made it? Why anonymous? And what does this mean for the AI race?

---

## CONTEXT (0:30–1:30)

Let me give you the timeline. On August 20th, 2026, at 8:04 PM UTC, a model listing appeared on OpenRouter under the provider name "Stealth." The model was described as built for "coding, sustained agentic work, and production workloads" — specifically "long-horizon software engineering."

The specs were staggering. A context window of over one million tokens. A maximum output of 131,000 tokens. Support for text, images, and video input. Function calling. Structured output. And mandatory reasoning that defaults to maximum effort.

The price? Zero dollars. Input and output — completely free.

Now, OpenRouter has hosted anonymous models before. Quasar Alpha turned out to be an OpenAI pre-release. Optimus Alpha was also OpenAI. Sonoma Sky and Dusk Alpha were xAI's Grok 4 Fast. These are typically test models that labs use to gather real-world feedback before an official launch.

But OX Alpha is different. It's not just free — it's performing at a level that none of those previous stealth models achieved.

---

## EXPLANATION (1:30–3:30)

Let's talk about what OX Alpha actually did. The headline number — 80% on DeepSWE — comes from independent developer Ben Davis. He ran the model through a 10-task subset of DeepSWE, which is a long-horizon software engineering benchmark that tests AI agents on real coding tasks requiring multiple steps, tool use, and sustained reasoning.

OX Alpha passed 8 out of 10 tasks. Now, the comparison models weren't all tested on the same 10 tasks — Claude Fable 5's 65% and GPT-5.6 Sol's 52% come from different, larger test runs. So this isn't a perfectly controlled experiment. But the signal is clear: OX Alpha completed coding tasks that multiple frontier models failed on, with a low retry rate across long tool-calling sequences.

What makes this remarkable is the context. We're talking about a model that appeared with zero attribution, zero marketing, zero benchmark claims from any company — and it's performing in the same league as models that cost tens of millions of dollars to train and are backed by the largest tech companies on Earth.

But the real story isn't just the benchmarks. It's the fingerprinting.

---

## THE FINGERPRINT (3:30–5:00)

Within hours of OX Alpha's appearance, developers started running their own tests. Ben Davis conducted a detailed technical analysis, and what he found points overwhelmingly to one company: Zhipu AI, the Chinese lab behind the GLM model family.

The evidence is striking. First, the tokenizer. Across 25 test prompts, OX Alpha's token counts matched GLM-5.3 exactly — with a constant 75-token offset that appears to come from a hidden system wrapper. That's not a coincidence. That's the same tokenizer.

Second, the video encoder. OX Alpha's video token consumption matched GLM-5V-Turbo — the same frame-sampling behavior, the same duration scaling at roughly 147 tokens per second of video, the same resolution mechanics. Other candidate models diverged.

Third, audio rejection. OX Alpha refuses audio input the exact same way GLM-5V does. Xiaomi's MiMo v2.5, one alternative candidate, accepts audio — which weakens that theory.

Fourth, output style. OX Alpha produces roughly 1.3 emojis per thousand characters. That matches GLM and Qwen outputs perfectly, and it's far above the near-zero rate of Claude, GPT, and Grok models.

Fifth — and this one's clever — if you pull both models from OpenRouter's public API and compare their configuration blocks, OX Alpha and GLM-5.3 return an identical parameter surface. The same ten supported parameters. The same defaults. The same unusual reasoning configuration. The same missing JSON-schema enforcement that people are calling an Ox Alpha limitation — it's actually a GLM-5.3-generation trait.

Ben Davis put his confidence at 99%. That's his estimate of his own inference, not a lab confirmation. Zhipu AI has not commented.

---

## WHY IT MATTERS (5:00–6:00)

So why should you care about an anonymous model from a Chinese lab?

Three reasons. First, it signals that the gap between Chinese and Western frontier AI is closing — or may have already closed. Zhipu AI isn't even considered one of China's top labs. That's Alibaba, ByteDance, DeepSeek. Zhipu is a smaller player. And yet their unreleased model appears to match or exceed the best Western systems.

Second, the stealth model pattern is becoming a genuine competitive strategy. Chinese labs have now used anonymous pre-release testing with at least five different models this year — Pony Alpha, Hunter Alpha, Elephant Alpha, Owl Alpha, and now Ox Alpha. It lets them gather real-world feedback, stress-test infrastructure, and generate enormous buzz — all without the political and regulatory scrutiny that comes with an official launch.

Third, and maybe most importantly, this model is free. For at least a few more days. That means right now, today, you can access frontier-level coding performance without paying a dime. Developers have already integrated OX Alpha into Nous Research's Hermes Agent and the Zed code editor within 24 hours of its appearance. OpenCode claims it can serve 100 trillion tokens per day through this model.

---

## LIMITATIONS (6:00–7:00)

But let's be honest about what we don't know. The 80% DeepSWE score is from a 10-task sample by a single developer. It's not an audited leaderboard entry. Artificial Analysis doesn't list this model. It doesn't appear on official SWE-bench leaderboards. We simply don't know how it performs on reasoning, math, multilingual tasks, or long-context recall at its full one million token window.

There are practical concerns too. Your prompts go to an anonymous operator. OpenRouter says data isn't used for training, but you can't audit a company you can't name. There's no published retention period, no jurisdiction, no data-processing agreement. Don't send proprietary code or customer data to this model.

Throughput is slow — roughly 25 tokens per second with mandatory max-effort reasoning. Fine for batch work, painful for interactive use. And there's no JSON-schema enforcement, which matters if your agent pipeline expects guaranteed output format.

Most importantly, this model can vanish. Previous stealth models disappeared the moment the parent company revealed them. There's no SLA, no deprecation policy. If you build a production pipeline around OX Alpha, you're building on sand.

---

## WHAT'S NEXT (7:00–7:45)

The free preview period is expected to end around August 27th — that's in about four days. At that point, we'll likely get the official reveal. If the Zhipu attribution holds, expect it to be announced as some version of GLM-5.x — possibly GLM-5.3V or GLM-5.5.

The broader picture is what matters. August 2026 has seen eleven or more model releases in twenty days from five or more providers. The cost per unit of intelligence has dropped roughly fifty percent across multiple tiers. Open-source models are matching proprietary performance. And the era of simple prompts is over — we're now in the age of multi-agent orchestration, million-token context windows as standard, and specialized models for every use case.

OX Alpha might be a footnote. Or it might be the moment we realize the AI race has more competitors than we thought — and some of them prefer to stay in the shadows.

---

## CONCLUSION (7:45–8:15)

A nameless model appeared on the internet. It outperformed the best systems from OpenAI, Anthropic, and Google on a hard coding test. It's free for a few more days. And the most likely creator won't confirm or deny it.

This is what the AI landscape looks like in August 2026. The models are getting better. The costs are dropping. And the biggest story might be the one nobody is claiming credit for.

If you want to try OX Alpha yourself, it's available right now on OpenRouter. Just search for "stealth/ox-alpha." But be careful what you send it — we don't know who's on the other end.

I'll see you in the next one.

---

**Word count:** ~1,350
**Estimated duration:** ~8 minutes at natural speaking pace
