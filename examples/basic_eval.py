from evaluator import PromptEvaluator

evaluator = PromptEvaluator(judge="gemini")

result = evaluator.evaluate(
    prompt="Summarize the French Revolution in 3 bullet points.",
    output="The French Revolution began in 1789 and led to the fall of the monarchy."
)

print(result.model_dump_json(indent=2))
