from ollama import chat
from time import perf_counter

MODELS = ["llama3.1:8b", "mistral:7b"]

messages = [
    {"role": "user", "content": "Why is the sky blue?"},
]

for model in MODELS:
    t0 = perf_counter()
    response = chat(model, messages=messages)
    dt = perf_counter() - t0

    text = response["message"]["content"]

    out_path = f"results_chat_{model.replace(':', '_')}.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"MODEL: {model}\n")
        f.write(f"TIME_SEC: {dt:.3f}\n\n")
        f.write(text.strip() + "\n")

    print(f"[chat] saved -> {out_path}")
