def count_words(text: str) -> int:
    words = text.split()
    return len(words)

def main():
    text_line = "Neovim makes editing text fast and precise"
    count = count_words(text_line)
    print(f"Total words: {count}")

if __name__ == "__main__":
    main()
