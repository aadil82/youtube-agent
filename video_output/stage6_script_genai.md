# STAGE 6 — SCRIPT (GenAI Interview)

**Target Duration:** ~14 minutes (~2,200 words spoken)
**Tone:** Educational, clear, interview-prep focused
**Hook Style:** Pain point — "90% of GenAI interviews ask the same questions"

---

## HOOK (0:00–0:30)

If you're preparing for a GenAI interview in 2026, here's the uncomfortable truth: 90 percent of all questions come from the same eight topics. Transformers. RAG. Fine-tuning. Agents. Evaluation. Prompt engineering. System design. And alignment.

I've compiled the questions that actually get asked — not the theoretical ones, but the ones interviewers use to separate people who've built things from people who've only read about them. And for every concept, I'm going to show you the architecture diagram so you can explain it visually in your interview.

Let's start with the foundation everything else builds on.

---

## Q1: TRANSFORMER ARCHITECTURE (0:30–2:30)

"What is the Transformer architecture and why does it matter?"

Here's the diagram you should draw on the whiteboard.

The Transformer has two main parts: an encoder and a decoder. The encoder reads the input — it takes tokens, adds positional information so the model knows word order, then passes them through layers of multi-head self-attention and feed-forward networks.

Self-attention is the key innovation. For every token, it computes three vectors: a Query, a Key, and a Value. The Query asks "what am I looking for?" The Key says "what do I contain?" The Value says "what information do I pass along?" The attention score is the dot product of Query and Key, scaled by the square root of the dimension, passed through softmax, then multiplied by Value.

In practice, modern LLMs like GPT and Claude use only the decoder side — they're decoder-only transformers. They process tokens left to right, and they use something called causal masking to prevent attending to future tokens. This is why they generate text sequentially — one token at a time.

The visual flow is: Input tokens → Token embedding + Positional encoding → Multi-head self-attention → Add & Norm → Feed-forward network → Add & Norm → Output logits → Softmax → Next token probability distribution.

Interview tip: When you draw this, label the Query, Key, Value matrices and explain why scaling by sqrt(d_k) prevents gradient vanishing. That detail separates you from 90 percent of candidates.

---

## Q2: BASE MODEL VS INSTRUCTION-TUNED (2:30–3:30)

"What's the difference between a base model and an instruction-tuned model?"

A base model — like LLaMA or Mistral — is trained purely on next-token prediction over massive text corpora. It can complete sentences and predict what comes next, but it won't follow your instructions. Ask it to "explain quantum computing" and it might respond with a list of related text it's seen, not an actual explanation.

An instruction-tuned model goes through a second training phase. First, supervised fine-tuning on instruction-response pairs teaches it the format. Then reinforcement learning from human feedback — or RLHF — aligns its outputs with human preferences. The result is a model that understands and follows instructions.

The diagram here is simple: Base Model → Supervised Fine-Tuning (instruction-response pairs) → RLHF/DPO → Instruction-Tuned Model.

The key insight for interviews: base models are better for some tasks — like continued pre-training or classification — where you don't want the model's behavior constrained by instruction tuning.

---

## Q3: RAG PIPELINE (3:30–5:30)

This is the question that gets asked in almost every GenAI interview. "Explain a RAG pipeline end to end."

RAG stands for Retrieval-Augmented Generation. The core idea: instead of relying solely on the model's training data, you retrieve relevant documents at query time and inject them into the prompt.

Here's the architecture diagram.

Step one: Document ingestion. You take your knowledge base — PDFs, databases, websites — and chunk them into smaller pieces. Chunking strategy matters. Fixed-size chunks are simple but can break mid-sentence. Semantic chunks use sentence boundaries. Recursive chunks try both.

Step two: Embedding. Each chunk gets converted into a vector — a list of numbers — using an embedding model like OpenAI's text-embedding-3 or Cohere's embed-v3. Similar content produces similar vectors.

Step three: Storage. These vectors go into a vector database — Pinecone, Weaviate, Milvus, or even pgvector. The database indexes them for fast similarity search.

Step four: Query processing. When a user asks a question, you embed the query the same way, then search the vector database for the most similar chunks. This is the retrieval step.

Step five: Reranking. Optional but powerful. A reranker model takes the top results and rescores them based on relevance to the specific query. This catches cases where embedding similarity doesn't perfectly match relevance.

Step six: Generation. You take the top-k retrieved chunks, inject them into the LLM's prompt as context — "here's some relevant information, now answer the question" — and let the model generate a grounded response.

The full pipeline visual: Documents → Chunking → Embedding → Vector DB ← Query Embedding → Retriever → Reranker → LLM with Context → Generated Answer.

Interview tip: Mention hybrid search — combining dense vector retrieval with sparse BM25 keyword search. This catches cases where semantic similarity misses exact terms. It's the current best practice for production RAG systems.

---

## Q4: RAG VS FINE-TUNING (5:30–6:30)

"When should you use RAG versus fine-tuning?"

This is the second most common GenAI interview question. The answer is nuanced.

Use RAG when your knowledge changes frequently and needs to be updatable. When you need auditability — showing exactly which documents informed an answer. When you're working with structured data that's too large to fit in training. When you need to reduce hallucination by grounding responses in retrieved facts.

Use fine-tuning when you need to change the model's behavior, not just its knowledge. When you need a specific output format or style. When the model needs to learn domain-specific reasoning patterns. When latency matters and you can't afford retrieval overhead.

The visual comparison:

RAG: Knowledge Updates ✓ | Auditable ✓ | No Retraining ✓ | Latency Higher ✗
Fine-Tuning: Behavior Change ✓ | Style Control ✓ | Faster Inference ✓ | Knowledge Static ✗

In practice, the best systems use both. Fine-tune the model for style and reasoning, then add RAG for up-to-date knowledge. This is called "parameterized knowledge plus retrieved knowledge."

---

## Q5: LORA AND PEFT (6:30–7:30)

"Explain LoRA and why it's used for fine-tuning."

LoRA stands for Low-Rank Adaptation. The key insight: when you fine-tune a large model, the weight updates have low intrinsic rank. You don't need to update all billions of parameters.

Instead, LoRA freezes the original model weights and injects small trainable matrices — called adapters — into each attention layer. For a model with weight matrix W of shape d-by-d, LoRA adds two small matrices A and B where A is d-by-r and B is r-by-d, and r is much smaller than d — typically 8, 16, or 64.

The forward pass becomes: output = Wx + BAx, where only A and B are trained. This means you're training less than one percent of the total parameters while achieving comparable performance to full fine-tuning.

QLoRA takes this further by quantizing the base model to 4-bit precision before adding the LoRA adapters. This allows fine-tuning a 65 billion parameter model on a single 48-gigabyte GPU.

The diagram: Frozen Base Model (W) → LoRA Adapter A (d×r) → LoRA Adapter B (r×d) → Output. Only A and B are trainable.

Interview tip: Mention that r — the rank — is a hyperparameter. Lower r means fewer parameters but potentially less capacity. Higher r means more capacity but more memory. Typical values are 8-64.

---

## Q6: AI AGENTS (7:30–9:00)

"What is an AI agent and how does it differ from a simple LLM call?"

An AI agent is an LLM-powered system that can reason, plan, and take actions in a loop. The key difference from a simple API call: an agent observes the environment, decides what to do, executes an action, observes the result, and repeats.

The architecture diagram for an agent:

User Input → LLM (Reasoning Engine) → Decision: Use Tool? → Yes → Execute Tool → Observe Result → Back to LLM. No → Generate Response → Return to User.

The core loop is called ReAct — Reasoning and Acting. The LLM generates a thought, decides on an action, executes it, observes the result, and continues until it has enough information to answer.

Key components of an agent:
1. Memory — Short-term (conversation context) and long-term (vector store for past interactions)
2. Tools — Functions the agent can call: web search, code execution, API calls, database queries
3. Planning — Breaking complex tasks into subtasks, sometimes using chain-of-thought reasoning
4. Guardrails — Validation layers that check outputs before execution to prevent harmful actions

Multi-agent systems take this further: multiple specialized agents collaborate. A researcher agent gathers information, a coder agent writes code, a reviewer agent checks quality. They communicate through shared memory or message passing.

The visual for multi-agent: User → Orchestrator Agent → [Researcher Agent, Coder Agent, Reviewer Agent] → Shared Memory → Final Output.

---

## Q7: PROMPT ENGINEERING TECHNIQUES (9:00–10:00)

"What prompt engineering techniques do you use in production?"

Five techniques that actually matter:

Chain-of-Thought prompting: Ask the model to show its reasoning step by step. "Let's think through this step by step" improves accuracy on complex reasoning tasks by 20-40 percent.

Few-shot learning: Include 2-5 examples in your prompt that demonstrate the desired output format. This is more reliable than zero-shot for structured outputs.

System prompts: Set the model's behavior, role, and constraints at the beginning. This persists across the conversation and is more reliable than repeating instructions.

Structured output: Use JSON schemas or function calling to constrain the model's output format. This eliminates parsing errors in production systems.

Prompt chaining: Break complex tasks into a pipeline of simpler prompts. One prompt extracts information, another summarizes, another validates. This is more reliable than one massive prompt.

The diagram: Complex Task → Prompt 1 (Extract) → Prompt 2 (Process) → Prompt 3 (Validate) → Final Output.

---

## Q8: EVALUATION AND GUARDRAILS (10:00–11:00)

"How do you evaluate LLM outputs in production?"

This is where most candidates fail. Evaluation is the hardest part of GenAI engineering.

Three layers of evaluation:

Layer 1: Automated metrics. BLEU and ROUGE for text similarity. Task-specific metrics — accuracy for classification, pass rate for code generation. These are fast but shallow.

Layer 2: LLM-as-judge. Use a stronger model to evaluate outputs from your production model. Compare against reference answers, check for hallucination, verify format compliance. This scales better than human evaluation.

Layer 3: Human evaluation. The gold standard but doesn't scale. Use it for edge cases, safety-critical decisions, and calibrating your automated metrics.

For guardrails in production: Input validation — check for prompt injection, PII, policy violations. Output validation — check for hallucination, format compliance, harmful content. Sandboxing — limit what the model can access and do.

The diagram: User Input → Input Guardrails → LLM → Output Guardrails → Safe Output. Guardrails include: toxicity filter, PII detector, hallucination checker, format validator.

---

## Q9: SYSTEM DESIGN (11:00–12:30)

"Design a GenAI system for a customer support chatbot."

This is the system design question. Here's the architecture.

Frontend: Chat interface → API Gateway → Load Balancer.

Backend services: Session Manager (maintains conversation state), RAG Service (retrieves relevant knowledge), Agent Service (decides when to take actions like looking up orders), Response Generator (produces the final answer).

Data layer: Vector Database (company knowledge base), Conversation Store (chat history), Analytics (tracks metrics).

The flow: User sends message → Session Manager loads context → Query goes to RAG Service → Retrieves relevant docs → Agent Service checks if action needed (order lookup, refund) → If yes, execute tool → LLM generates response using context + tool results → Output Guardrails validate → Response returned.

Key design decisions to discuss:
- Streaming responses for better UX
- Caching frequent queries to reduce latency and cost
- Fallback to human agent when confidence is low
- A/B testing different models and prompts
- Monitoring hallucination rate, response time, and user satisfaction

---

## Q10: ALIGNMENT AND SAFETY (12:30–13:30)

"How do you ensure your GenAI system is safe and aligned?"

Three key techniques:

RLHF — Reinforcement Learning from Human Feedback. Train a reward model on human preferences, then use it to fine-tune the LLM. This aligns the model's outputs with human values.

Constitutional AI — Instead of human feedback, use a set of principles (a constitution) to guide the model. The model critiques and revises its own outputs based on these principles. This scales better than RLHF.

Red teaming — Adversarial testing where you deliberately try to break the system. Prompt injection attacks, jailbreak attempts, edge cases. You test, find vulnerabilities, fix them, and repeat.

The alignment diagram: Base Model → RLHF/DPO Training → Constitutional AI Refinement → Red Team Testing → Deployment with Guardrails.

---

## CONCLUSION (13:30–14:00)

Those are the ten questions that cover 90 percent of GenAI interviews. Transformers. RAG. Fine-tuning. Agents. Evaluation. System design. And safety.

The key to answering well isn't memorizing definitions. It's understanding the architecture — knowing how the pieces connect and why each design choice matters. Draw the diagrams. Explain the flow. Show that you've built things, not just read about them.

Good luck with your interview. If this helped, subscribe — I'll be covering more advanced topics like multi-agent orchestration and production deployment in future videos.

I'll see you in the next one.

---

**Word count:** ~2,200
**Estimated duration:** ~14 minutes at natural speaking pace
