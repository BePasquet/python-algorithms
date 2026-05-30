from typing import TypedDict

from double_ended_linked_list_node import DoubleEndedLinkedListNode
from double_ended_linked_list import DoubleEndedLinkedList


class ListData[T](TypedDict):
    key: str
    value: T


class LRUCache[T]:

    def __init__(self, max_size: int) -> None:
        self.hash_table: dict[str, DoubleEndedLinkedListNode[ListData[T]]] = {}
        self.list = DoubleEndedLinkedList[ListData[T]]()
        self.max_size = max_size

    def __get_and_refresh(self, key: str) -> T:
        node = self.hash_table.get(key)

        if not node:
            raise Exception(f"Node with key: {key} doesn't exist")

        self.list.move_to_head(node)

        result = node.data['value']

        return result

    def __evict(self) -> None:
        node = self.list.pop_tail()

        if not node:
            return

        self.hash_table.pop(node.data['key'])

    def get(self, key: str) -> T | None:
        if key in self.hash_table:
            result = self.__get_and_refresh(key)

            return result
        else:
            return None

    def set(self, key: str, value: T) -> None:
        node = self.hash_table.get(key)

        if node:

            node.data['value'] = value

            self.list.move_to_head(node)

            return

        if len(self.hash_table) >= self.max_size:
            self.__evict()

        data: ListData[T] = {'key': key, 'value': value}

        node = self.list.insert_head(data)

        self.hash_table[key] = node
