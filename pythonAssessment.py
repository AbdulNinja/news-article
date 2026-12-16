
import re
from collections import Counter


# 1. Count occurrences of a specific word
def count_specific_word(text, word):
    words = re.findall(r"\b[\w']+\b", text.lower())

    count = 0
    index = 0

    while index < len(words):
        if words[index] == word.lower():
            count += 1
        else:
            pass

        index += 1

    return count


# 2. Identify the most common word
def identify_most_common_word(text):
    if not text.strip():
        return None
    else:
        words = re.findall(r"\b[\w']+\b", text.lower())

        word_counts = Counter(words)
        most_common = word_counts.most_common(1)

        if most_common:
            return most_common[0][0]
        else:
            return None


# 3. Calculate average word length
def calculate_average_word_length(text):
    words = re.findall(r"[^\W_]+", text)

    if not words:
        return 0
    else:
        total_length = 0

        for word in words:
            total_length += len(word)

        average_length = total_length / len(words)

        return float(average_length)


# 4. Count paragraphs
def count_paragraphs(text):
    if not text.strip():
        return 1
    else:
        paragraphs = re.split(r"\n\s*\n", text.strip())
        return len(paragraphs)


# 5. Count sentences
def count_sentences(text):
    if not text.strip():
        return 1
    else:
        sentences = re.findall(r"[.!?]+", text)
        return len(sentences)


# Main program
def main():
    with open("news_article.txt", "r", encoding="utf-8") as file:
        article = file.read()

    search_word = "technology"

    print("\nNEWS ARTICLE ANALYSIS")
    print("=" * 30)

    print("Specific word:", search_word)
    print("Word occurrences:", count_specific_word(article, search_word))
    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", calculate_average_word_length(article))
    print("Number of paragraphs:", count_paragraphs(article))
    print("Number of sentences:", count_sentences(article))


if __name__ == "__main__":
    main()
