from evaluator import PromptEvaluator

evaluator = PromptEvaluator(judge="gemini")

batch = [
    {
        "prompt": "What is RAG in the context of LLMs?",
        "output": "RAG stands for Retrieval Augmented Generation. It combines a retriever with a generator to ground LLM outputs in real documents."
    },
    {
        "prompt": "Explain transformers in one sentence.",
        "output": "Transformers are neural network architectures that use self-attention to process sequential data in parallel."
    },
    {
        "prompt": "What is 2 + 2?",
        "output": "The answer is 5."
    }
]

results = evaluator.batch_evaluate(batch)
for r in results:
    print(f"Overall: {r['overall_score']} | Verdict: {r['verdict']} | Feedback: {r['feedback']}")
