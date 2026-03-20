class TextAnalyzer:
    def __init__(self, text: str):
        self.text = text

    def word_count(self) -> int:
        return len(self.text.split())

    def char_count(self, include_spaces: bool = True) -> int:
        if include_spaces:
            return len(self.text)
        return len(self.text.replace(" ", ""))

    def sentence_count(self) -> int:
        if not self.text or not self.text.split():
            return 0
        sentence_endings = {".", "?", "!", ","}
        return sum(1 for ch in self.text if ch in sentence_endings)

    def most_common_words(self, n: int = 10) -> list[tuple[str, int]]:
        words = self.text.lower().split()
        if n <= 0 or not words:
            return []
        counts: dict[str, int] = {}
        for word in words:
            counts[word] = counts.get(word, 0) + 1
        return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]

    def average_word_length(self) -> float:
        words = self.text.split()
        if not words:
            return 0.0
        return sum(len(word) for word in words) / len(words)

    def reading_time_minutes(self, wpm: int = 200) -> float:
        if wpm <= 0:
            raise ValueError("wpm must be greater than 0")
        return self.word_count() / wpm