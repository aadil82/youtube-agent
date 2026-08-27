# STAGE 7 — VISUAL PLAN (GenAI Interview)

## Design Principles
- **Diagram-first:** Every concept gets an animated architecture diagram
- **UI-style:** Clean, modern, dark theme with blue/green accents
- **Whiteboard feel:** Diagrams appear as if drawn in real-time
- **Concept cards:** Q&A displayed as interview-style cards

## Color Palette
- Background: #0f172a (dark navy)
- Primary: #3b82f6 (blue)
- Secondary: #10b981 (emerald)
- Accent: #f59e0b (amber)
- Danger: #ef4444 (red)
- Text: #f8fafc (white)
- Muted: #94a3b8 (gray)

---

## Scene-by-Scene Breakdown

| Scene | Duration | Visual Type | Visual Description | Transition |
|-------|----------|-------------|-------------------|------------|
| 1 | 10s | Pain point | Stats: "90% of questions from 8 topics" with topic icons | Fade in |
| 2 | 15s | Architecture diagram | Transformer: tokens → embedding → attention → feed-forward → output | Build |
| 3 | 10s | Attention detail | Q, K, V matrices, attention formula, softmax visualization | Zoom in |
| 4 | 10s | Comparison cards | Base Model vs Instruction-Tuned side by side | Split |
| 5 | 20s | RAG pipeline | Full pipeline: docs → chunk → embed → vector DB → retrieve → rerank → LLM | Flow |
| 6 | 15s | RAG detail | Chunking strategies: fixed, semantic, recursive with examples | Cascade |
| 7 | 15s | Decision tree | RAG vs Fine-Tuning decision flowchart | Branch |
| 8 | 15s | LoRA diagram | Frozen weights + small adapter matrices A and B | Highlight |
| 9 | 15s | Agent loop | User → LLM → Tool? → Execute → Observe → Loop | Animate loop |
| 10 | 12s | Multi-agent | Orchestrator + specialized agents communicating | Network |
| 11 | 10s | Prompt techniques | 5 technique cards cascade in | Cascade |
| 12 | 15s | Evaluation layers | 3-layer pyramid: automated → LLM-judge → human | Build |
| 13 | 20s | System design | Full chatbot architecture: API → services → data layer | Blueprint |
| 14 | 12s | Alignment | RLHF → Constitutional AI → Red Team flow | Flow |
| 15 | 8s | CTA | Subscribe + next video preview | Fade |

## Diagram Styles

### Transformer Architecture
```
┌─────────────┐
│ Input Tokens │
└──────┬──────┘
       ▼
┌──────────────┐
│ Token Embed  │ + Positional Encoding
└──────┬───────┘
       ▼
┌──────────────────┐
│ Multi-Head       │ ◄── Q, K, V
│ Self-Attention   │
└──────┬───────────┘
       ▼
┌──────────────────┐
│ Add & Norm       │
└──────┬───────────┘
       ▼
┌──────────────────┐
│ Feed-Forward     │
│ Network          │
└──────┬───────────┘
       ▼
┌──────────────────┐
│ Add & Norm       │
└──────┬───────────┘
       ▼
┌──────────────────┐
│ Output Logits    │
└──────────────────┘
```

### RAG Pipeline
```
Documents → Chunking → Embedding → Vector DB
                                      ↑
User Query → Query Embed → Retriever ─┘
                              ↓
                          Reranker
                              ↓
                    LLM + Context → Answer
```

### Agent Loop
```
User → [LLM] → Decision? → Tool → Result → [LLM] → ...
              ↓
         Generate Answer → User
```

### LoRA
```
Input x → [Frozen W] ──────────────→ Wx + BAx → Output
              ↓
         [A: d×r] → [B: r×d]
         (trainable)
```
