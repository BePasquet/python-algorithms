from random import randint
import time
from lru_cache import LRUCache


class PriceRequester:
    def __init__(self) -> None:
        self.cache = LRUCache(4)

    def request(self, product: str) -> float:
        price = self.cache.get(product)

        if price is not None:
            return price

        fetched_price = self.__get_price(product)

        self.cache.set(product, fetched_price)

        return fetched_price

    def __get_price(self, key: str) -> float:
        time.sleep(0.25)

        price = randint(1, 1000)

        return price
