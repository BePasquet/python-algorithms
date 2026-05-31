from random import randint
from typing import TypedDict

from lru_cache import LRUCache


class ListData[T](TypedDict):
    key: str
    value: T


class LRURandomizedCache[T](LRUCache[T]):

    def _evict(self) -> None:
        index_a = randint(0, self.max_size - 1)
        index_b = randint(0, self.max_size - 1)

        lru_index = max(index_a, index_b)

        node = self.list.pop_index(lru_index)

        self.hash_table.pop(node.data['key'])
