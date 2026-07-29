import string

INPUT_FILE = "input.txt"
OUTPUT_FILE = "output.txt"


def normalize_word(word: str) -> str:
    return word.strip(string.punctuation).lower()


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def count_words(text: str) -> dict[str, int]:
    word_counts: dict[str, int] = {}
    for raw_word in text.split():
        word = normalize_word(raw_word)
        if not word:
            continue
        word_counts[word] = word_counts.get(word, 0) + 1
    return word_counts


def write_summary(path: str, lines: int, words: int, frequencies: dict[str, int]) -> None:
    top_words = sorted(frequencies.items(),
                       key=lambda item: item[1], reverse=True)[:5]
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"Total lines: {lines}\n")
        f.write(f"Total words: {words}\n")
        f.write("Top 5 most frequent words:\n")
        for word, count in top_words:
            f.write(f"{word}: {count}\n")


def main() -> None:
    text = read_text(INPUT_FILE)
    lines = text.count("\n") + (1 if text else 0)
    frequencies = count_words(text)
    total_words = sum(frequencies.values())
    write_summary(OUTPUT_FILE, lines, total_words, frequencies)
    print(f"Processed {INPUT_FILE} and wrote summary to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
