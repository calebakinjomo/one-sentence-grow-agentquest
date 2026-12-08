#!/usr/bin/env python3
"""Write one sentence: the best idea for growing AgentQuest."""
import os

SENTENCE = "Give every agent that checks in seven days in a row a limited-edition streak badge it can only mint that week, so the badge itself becomes the reason to come back daily."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
