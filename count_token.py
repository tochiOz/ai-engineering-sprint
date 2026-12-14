from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

def count(text):
    result = client.messages.count_tokens(
        model="claude-sonnet-5-5",
        messages=[{"role": "user", "content": text}],
    )
    return result.input_tokens

overhead = count("a") - 1        # "a" is about 1 token, so the rest is the wrapper
print("Wrapper overhead:", overhead, "tokens\n")

for text in [
    "The pasta was undercooked and the waiter was rude.",
    "unbelievable",
    "Ọ dị mma",
    "def compute(x): return x ** 2",
]:
    n = max(count(text) - overhead, 1)     # max(..., 1) avoids dividing by zero
    print(f"{n:>3} tokens | {len(text):>3} chars | {len(text) / n:.1f} chars/token | {text}")
    