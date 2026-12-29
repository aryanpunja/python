def count_letters(text):
    letters = [ch for ch in text.lower() if ch.isalpha()]
    vowels = sum(ch in "aeiou" for ch in letters)
    print("Vowels:", vowels)
    print("Consonants:", len(letters) - vowels)


count_letters(input("String: "))
