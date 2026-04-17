import re
from collections import defaultdict, Counter
import heapq
from typing import List

# Basic stopwords list (can be expanded)
STOPWORDS = {
    "the", "is", "in", "and", "to", "of", "a", "an", "it", "on", "for", "with",
    "as", "by", "at", "from", "that", "this", "be", "are", "was", "were", "they",
    "than", "before", "has", "have", "had"
}


def summarize(text: str, num_sentences: int = 1) -> str:
    """Extractive summarizer: return the most important sentence(s) based on keyword frequency.

    Args:
        text: input document string.
        num_sentences: number of top sentences to return (default 1).

    Returns:
        A string containing the top sentence(s) in their original order joined by a space.
    """
    if not text or not text.strip():
        return ""

    # 1) Split into sentences (keeps punctuation)
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]
    if not sentences:
        return ""

    # 2) Compute word frequencies (exclude stopwords)
    word_freq = Counter()
    for sentence in sentences:
        words = re.findall(r"\w+", sentence.lower())
        for w in words:
            if w not in STOPWORDS:
                word_freq[w] += 1

    if not word_freq:
        # nothing useful
        return sentences[0]

    # 3) Score each sentence by summing frequencies of non-stopwords it contains
    sentence_scores = []  # list of tuples (score, index, sentence)
    for i, sentence in enumerate(sentences):
        words = re.findall(r"\w+", sentence.lower())
        score = sum(word_freq.get(w, 0) for w in words if w not in STOPWORDS)
        sentence_scores.append((score, i, sentence))

    # 4) Select top N sentences by score
    top_n = heapq.nlargest(min(num_sentences, len(sentence_scores)), sentence_scores, key=lambda x: (x[0], -x[1]))

    # 5) Return the selected sentences in original order
    top_n_sorted = sorted(top_n, key=lambda x: x[1])
    selected_sentences = [s for (_score, _i, s) in top_n_sorted]
    return " ".join(selected_sentences)


def _demo():
    text = (
        "Artificial intelligence is transforming industries. "
        "It enables machines to learn from data. "
        "Many companies are investing heavily in AI research. "
        "However, ethical concerns remain."
    )

    print("Original text:\n", text, "\n")
    print("Top sentence:")
    print(summarize(text, num_sentences=1))
    print("\nTop 2 sentences:")
    print(summarize(text, num_sentences=2))


if __name__ == "__main__":
    _demo()