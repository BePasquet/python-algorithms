

class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}


def collect_all_words(node: TrieNode, words: list[str] = [], word: str = '') -> list[str]:
    for key, value in node.children.items():
        if key == '*':
            words.append(word)
        else:
            new_word = word + key
            collect_all_words(value, words, new_word)

    return words


class Trie:
    def __init__(self) -> None:
        self.__root = TrieNode()

    def insert(self, text: str) -> None:
        current_node = self.__root

        for char in text:
            child = current_node.children.get(char)

            if not child:
                current_node.children[char] = TrieNode()

            current_node = current_node.children[char]

        current_node.children['*'] = TrieNode()

    def search(self, text: str) -> TrieNode | None:
        current_node = self.__root

        for char in text:
            child = current_node.children.get(char)

            if child:
                current_node = child
            else:
                return None

        return current_node

    def collect_all_words(self) -> list[str]:
        result = collect_all_words(self.__root, [], '')

        return result

    def autocomplete(self, prefix: str) -> list[str]:
        node = self.search(prefix)

        result = collect_all_words(node) if node else []

        return result
