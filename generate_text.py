from ollama import generate
from time import perf_counter

MODELS = ["llama3.1:8b", "mistral:7b"]
prompt = "Why is the sky blue? Explain in 5-7 sentences."

for model in MODELS:
    t0 = perf_counter()
    response = generate(model, prompt)
    dt = perf_counter() - t0

    text = response["response"]

    out_path = f"results_generate_{model.replace(':', '_')}.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"MODEL: {model}\n")
        f.write(f"TIME_SEC: {dt:.3f}\n\n")
        f.write(text.strip() + "\n")

    print(f"[generate] saved -> {out_path}")
