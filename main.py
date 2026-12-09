import os

setup = "I still flinch at the phantom buzz in my left thigh"
payoff_open = "three years after I stopped carrying"
payoff_close = "my phone there"
entry = f"{setup} {payoff_open} {payoff_close}."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
