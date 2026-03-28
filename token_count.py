#!/usr/bin/env python3
"""Token/word counter for LLM context estimation."""
import sys, re, json

def count_tokens_approx(text):
    """Approximate GPT-style token count (chars/4 heuristic + word boundaries)."""
    words = len(text.split())
    chars = len(text)
    # ~1.3 tokens per word for English, ~4 chars per token
    by_words = int(words * 1.3)
    by_chars = chars // 4
    return max(by_words, by_chars)

def analyze(text):
    chars = len(text)
    words = len(text.split())
    lines = text.count('\n') + 1
    tokens_approx = count_tokens_approx(text)
    sentences = len(re.findall(r'[.!?]+', text))
    return {
        'characters': chars, 'words': words, 'lines': lines,
        'sentences': sentences, 'tokens_approx': tokens_approx,
        'context_4k': f"{tokens_approx/4096*100:.1f}%",
        'context_8k': f"{tokens_approx/8192*100:.1f}%",
        'context_128k': f"{tokens_approx/131072*100:.1f}%",
        'cost_gpt4_in': f"${tokens_approx/1000*0.03:.4f}",
        'cost_gpt4_out': f"${tokens_approx/1000*0.06:.4f}",
    }

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] != '-':
        text = open(sys.argv[1]).read()
    else:
        text = sys.stdin.read()
    stats = analyze(text)
    if '--json' in sys.argv:
        print(json.dumps(stats, indent=2))
    else:
        for k, v in stats.items():
            print(f"  {k.replace('_',' ').title():>20}: {v}")
