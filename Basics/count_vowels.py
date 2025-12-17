def count_vowels(text:str) -> int:
    text_lower = text.lower()
    i = 0
    count = 0
    vowels = ["a", "e", "i", "o", "u"]

    while i < len(text_lower):
        if text_lower[i] in vowels:
            count += 1
        i += 1

    return count

def main():
    sentence = "Neovim is fast"
    total = count_vowels(sentence)
    print(f"Number of vowels: {total}")

if __name__ == "__main__":
    main()
