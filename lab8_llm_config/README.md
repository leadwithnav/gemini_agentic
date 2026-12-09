# Lab 8: Configuring LLM Parameters & Thought Tokens in Google ADK

> **Time:** ~10 minutes | **Interactive Guide:** Open [`Lab8_LLM_Config.html`](./Lab8_LLM_Config.html) in your browser.

## About This Lab

Every Gemini call has key configuration dials — **temperature**, **max_output_tokens**, and **thinking_config (thought tokens)** — that control whether your agent is **fast & deterministic**, **deeply analytical**, or **creative**.

Instead of a complex multi-agent pipeline, this lab uses **one clean ADK agent** (`llm_agent/agent.py`) so you can focus 100% on tweaking `types.GenerateContentConfig` and observing the immediate impact in `adk web`.

### What You Will Do
1. **Learn each LLM dial** — Understand `temperature`, `max_output_tokens`, and Gemini thought tokens (`thinking_budget`, `include_thoughts`).
2. **Launch `adk web`** with `llm_agent`.
3. **Run 3 quick hands-on experiments** by editing `LLM_CONFIG` in `llm_agent/agent.py` and observing thought summaries, token counts, latency, and creativity live in the ADK Web UI.

---

## Lab Files

| File | Purpose |
| :--- | :--- |
| `llm_agent/agent.py` | Single ADK `Agent` (`llm_config_agent`) with a clearly commented `LLM_CONFIG` block |
| `.example.env` | Minimal GCP / Vertex AI configuration |
| `requirements.txt` | Only `google-adk` and `python-dotenv` |
| `Lab8_LLM_Config.html` | Interactive browser guide with parameter cheat sheet, experiments, quiz & certificate |

---

## Parameter Cheat Sheet

| Parameter | Typical Values | What It Controls |
| :--- | :--- | :--- |
| `temperature` | `0.0` – `2.0` | Randomness. `0.0` = repeatable & factual; `0.2` = focused; `1.0+` = creative & varied. |
| `max_output_tokens` | e.g., `128`, `512`, `1024` | Hard cap on output length (controls latency & cost). |
| `thinking_budget` | `0`, `1024`, `2048`, `-1` | Max internal reasoning ("thought") tokens Gemini may spend (`0` = OFF for lowest latency; `-1` = dynamic). |
| `include_thoughts` | `True` / `False` | When `True`, streams reasoning summaries into ADK Web's Events/Trace view. |

---

## Quickstart

```bash
cd lab8_llm_config
pip install -r requirements.txt
cp .example.env .env   # set GOOGLE_CLOUD_PROJECT (or reuse root .env)
adk web
```

Select **`llm_agent`** in the ADK Web UI (`http://127.0.0.1:8000`) and run the 3 experiments below.

---

## 3 Hands-On Experiments

### Experiment 1 — Watch Thought Tokens Live (Default Config)
`llm_agent/agent.py` starts with `thinking_budget=2048` and `include_thoughts=True`.

- **Prompt:** *"A trading desk buys 3 batches of 15 contracts at \$210 each, then 2 batches are refunded at full price minus a \$45 fee per refunded batch. What is the net cost?"*
- **What to check:** Open the **Events** panel in ADK Web — you will see Gemini's internal thought summary and `thoughts_token_count` alongside the final answer.

### Experiment 2 — Deterministic & Fast (Turn Thinking OFF)
Edit `LLM_CONFIG` in `llm_agent/agent.py` to:
```python
temperature=0.0,
max_output_tokens=150,
thinking_config=types.ThinkingConfig(thinking_budget=0, include_thoughts=False),
```
Restart `adk web` and ask the same prompt **twice**:
- **Prompt:** *"Classify this ticket into one label (BILLING, OUTAGE, or ACCESS): 'Our trading dashboard returns HTTP 503 errors.'"*
- **What to check:** Notice faster response time, `0` thought tokens, and identical answers across both runs.

### Experiment 3 — Creative Brainstorming (High Temperature)
Edit `LLM_CONFIG` in `llm_agent/agent.py` to:
```python
temperature=1.2,
max_output_tokens=300,
thinking_config=types.ThinkingConfig(thinking_budget=0, include_thoughts=False),
```
Restart `adk web` and ask **twice**:
- **Prompt:** *"Write 3 catchy taglines for an AI trading copilot."*
- **What to check:** Each run produces fresh, noticeably different phrasing compared to `temperature=0.0`.
