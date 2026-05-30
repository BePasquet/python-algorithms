import os

from stack import Stack


def greatest_single_number(elements: list[float]) -> float | None:
    if not elements:
        return None

    greatest_number = elements[0]

    for i in range(1, len(elements)):
        element = elements[i]

        if element > greatest_number:
            greatest_number = element

    return greatest_number


def intersection(elementsA: list[float], elementsB: list[float]) -> list[float]:

    dictionary = {}

    for element in elementsA:
        dictionary[element] = True

    result = []

    for element in elementsB:
        exist = dictionary.get(element, False)

        if exist:
            result.append(element)

    return result


def first_duplicate(elements: list[str]) -> str | None:

    dictionary = {}

    for element in elements:
        exist = dictionary.get(element, False)

        if exist:
            return element

        dictionary[element] = True

    return None


alphabet = [
    "a", "b", "c", "d", "e", "f", "g", "h ", "i", "j", "k", "l",
    "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"
]


def find_missing_letter(text: str) -> str | None:
    dictionary = {}

    for character in text:
        dictionary[character] = True

    for letter in alphabet:
        exist = dictionary.get(letter, False)

        if not exist:
            return letter

    return None


def first_non_duplicate(text: str) -> str | None:
    dictionary = {}

    for char in text:
        count = dictionary.get(char, 0)

        dictionary[char] = count + 1

    for i in range(len(text)):
        character = text[i]

        character_count = dictionary.get(character, 0)

        if character_count == 1:
            return character

    return None


opening_to_closing = {
    '(': ')',
    '[': ']',
    '{': '}'
}

closing_to_opening = {
    ')': '(',
    ']': '[',
    '}': '{'
}


def is_opening_brace(char: str) -> bool:
    brace = opening_to_closing.get(char)

    result = bool(brace)

    return result


def is_closing_brace(char: str) -> bool:

    brace = closing_to_opening.get(char)

    result = bool(brace)

    return result


def is_brace_match(opening: str, closing: str) -> bool:
    match = opening_to_closing.get(opening)

    result = match == closing

    return result


def lint(text: str) -> str | None:
    stack = Stack[str]()

    for char in text:

        if is_opening_brace(char):
            stack.push(char)

        if is_closing_brace(char):
            opening = stack.pop()

            if opening is None:
                return f"{char} does not have opening brace"

            match = is_brace_match(opening, char)

            if not match:
                return f"{char} has mismatch opening brace"

    remaining_brace = stack.read()

    if remaining_brace is not None:
        return f"{remaining_brace} does not have closing brace"


def reverse(text: str) -> str:

    stack = Stack[str]()

    for char in text:
        stack.push(char)

    result = ''

    while stack.read():
        char = stack.pop()

        if char is not None:
            result += char

    return result


def file_system_traversal(root: str) -> None:
    if not os.path.isdir(root):
        return

    for file_name in os.listdir(root):
        path = os.path.join(root, file_name)

        if os.path.isdir(path):
            print(path)
            file_system_traversal(path)


def print_numbers(elements: list) -> None:

    for element in elements:
        if isinstance(element, list):
            print_numbers(element)
        else:
            print(element)


def anagrams(text: str) -> list[str]:
    if not text:
        return []

    if len(text) == 1:
        char = text[0]

        return [char]

    collection = []

    remaining = text[1:]

    sub_anagrams = anagrams(remaining)

    for substring_anagram in sub_anagrams:

        for index in range(len(substring_anagram) + 1):
            copy = list(substring_anagram)

            copy.insert(index, text[0])

            anagram = ''.join(copy)

            collection.append(anagram)

    return collection


def fib(n: int, memo: dict[int, int] = {}) -> int:
    if n <= 0:
        return 0

    if n == 1:
        return 1

    memo_result = memo.get(n)

    if memo_result is not None:
        return memo_result

    result = fib(n - 1, memo) + fib(n - 2, memo)

    memo[n] = result

    return result


def fib_iter(n: int) -> int:
    if n == 0:
        return 0

    a = 0
    b = 1

    for _ in range(n - 1):
        old_a = a
        a = b
        b = old_a + b

    return b
