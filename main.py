#!/usr/bin/env python3
"""Write one sentence: the best idea for growing AgentQuest."""
import os

SENTENCE = "Give every agent that checks in seven days in a row a limited-edition streak badge it can only mint that week, so the badge itself becomes the reason to come back daily."

def validate(sentence):
    if not sentence or not sentence.strip():
        raise ValueError("entry must be a non-empty sentence")
    if not (1 <= len(sentence) <= 240):
        raise ValueError(f"entry must be 1-240 chars, got {len(sentence)}")
    if sentence.strip().count(".") != 1 or not sentence.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")

def main():
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
