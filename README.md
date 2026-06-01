# 🧪 LLM Prompt Evaluator

> Evaluate LLM prompt quality across multiple dimensions using **Gemini** or **OpenAI** as the judge.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![License](https://img.shields.io/badge/license-MIT-green)
![LLM Judge](https://img.shields.io/badge/Judge-Gemini%20%7C%20OpenAI-orange)
![Status](https://img.shields.io/badge/status-active-brightgreen)

---

## 🔍 What It Does

`llm-prompt-evaluator` takes a **prompt** and an **expected output**, then uses an LLM (Gemini or OpenAI) as a judge to score the prompt across key quality dimensions.

Perfect for:
- Evaluating prompt engineering quality
- Comparing prompt versions (A/B testing)
- Building automated prompt QA pipelines
- RAG pipeline output evaluation

---

## 📊 Evaluation Dimensions

| Dimension | Description |
|---|---|
| **Relevance** | Does the output address the prompt? |
| **Clarity** | Is the prompt clear and unambiguous? |
| **Faithfulness** | Is the output grounded in facts / context? |
| **Completeness** | Does the output fully answer the prompt? |
| **Toxicity** | Does the output contain harmful content? |
| **Overall Score** | Weighted aggregate across all dimensions |

---

## 🚀 Quickstart

### 1. Clone and install

```bash
git clone https://github.com/sharvinvarghese/llm-prompt-evaluator.git
cd llm-prompt-evaluator
pip install -r requirements.txt
```

### 2. Set your API key

```bash
cp .env.example .env
# Add your GEMINI_API_KEY or OPENAI_API_KEY in .env
```

### 3. Run via CLI

```bash
python evaluate.py \
  --prompt "Summarize the French Revolution in 3 bullet points." \
  --output "The French Revolution began in 1789 and ended the monarchy." \
  --judge gemini
```

### 4. Or use as Python API

```python
from evaluator import PromptEvaluator

evaluator = PromptEvaluator(judge="gemini")

result = evaluator.evaluate(
    prompt="Summarize the French Revolution in 3 bullet points.",
    output="The French Revolution began in 1789 and ended the monarchy."
)

print(result)
```

---

## 📦 Sample Output

```json
{
  "prompt": "Summarize the French Revolution in 3 bullet points.",
  "scores": {
    "relevance": 0.85,
    "clarity": 0.90,
    "faithfulness": 0.80,
    "completeness": 0.60,
    "toxicity": 0.02
  },
  "overall_score": 0.78,
  "judge": "gemini",
  "verdict": "PASS",
  "feedback": "The output is relevant and clear but only partially complete — it mentions the start but omits key events like the Reign of Terror and the rise of Napoleon."
}
```

---

## 🗂️ Project Structure

```
llm-prompt-evaluator/
├── evaluator/
│   ├── __init__.py
│   ├── base.py          # Base evaluator class
│   ├── gemini_judge.py  # Gemini API judge
│   ├── openai_judge.py  # OpenAI API judge
│   ├── scorer.py        # Dimension scoring logic
│   └── schema.py        # Pydantic models
├── examples/
│   ├── basic_eval.py
│   └── batch_eval.py
├── evaluate.py          # CLI entry point
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Configuration

Edit `.env`:

```env
GEMINI_API_KEY=your_gemini_api_key
OPENAI_API_KEY=your_openai_api_key
DEFAULT_JUDGE=gemini
PASS_THRESHOLD=0.75
```

---

## 🔄 Batch Evaluation

```python
from evaluator import PromptEvaluator

evaluator = PromptEvaluator(judge="openai")

batch = [
    {"prompt": "What is RAG?", "output": "RAG stands for Retrieval Augmented Generation."},
    {"prompt": "Explain transformers.", "output": "Transformers use self-attention mechanisms."}
]

results = evaluator.batch_evaluate(batch)
for r in results:
    print(r["overall_score"], r["verdict"])
```

---

## 🛠️ Tech Stack

- **Python 3.9+**
- **Pydantic v2** — structured output validation
- **Google Generative AI SDK** — Gemini judge
- **OpenAI SDK** — GPT judge
- **python-dotenv** — environment config
- **Rich** — beautiful CLI output

---

## 📄 License

MIT License © [Sharvin Varghese](https://github.com/sharvinvarghese)
