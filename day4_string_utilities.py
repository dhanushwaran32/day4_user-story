def is_palindrome(text):
    return text.lower() == text.lower()[::-1]


def count_words(sentence):
    return len(sentence.split())


def title_case(text):
    return text.title()


print(is_palindrome("madam"))
print(count_words("Python is easy to learn"))
print(title_case("python programming is interesting"))