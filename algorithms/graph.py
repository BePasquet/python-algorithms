from queues import Queue
from typing import Callable
from math import floor

# Example adjacent matrix
#       Alice Bob Cynthia
# Alice
# Bob
# Cynthia

# matrix = [
#     [0, 1, 1],
#     [1, 0, 1],
#     [1, 1, 0]
# ]


class Vertex[T]:

    def __init__(self, key: str, data: T | None = None) -> None:
        self.key = key
        self.data = data
        self.adjacent_vertices: dict[str, Vertex[T]] = {}

    def add_adjacent(self, vertex: Vertex[T]) -> None:
        self.adjacent_vertices[vertex.key] = vertex


class VertexWW[T]:

    def __init__(self, key: str, data: T | None = None) -> None:
        self.key = key
        self.data = data
        self.adjacent_vertices: dict[str, VertexWW[T]] = {}
        self.weights: dict[str, float] = {}

    def add_adjacent(self, vertex: VertexWW[T], weight: float = 0) -> None:

        adjacent_vertex = self.adjacent_vertices.get(vertex.key)

        if not adjacent_vertex:
            self.adjacent_vertices[vertex.key] = vertex
            self.weights[vertex.key] = weight


def depth_first_search[T](vertex: Vertex[T], fn: Callable[[Vertex[T]], None], visited: dict[str, bool] = {}) -> None:
    fn(vertex)

    visited[vertex.key] = True

    for adjacent_vertex in vertex.adjacent_vertices.values():

        if not visited.get(adjacent_vertex.key):
            depth_first_search(adjacent_vertex, fn, visited)


def depth_first_search_vertex[T](vertex: Vertex[T], key: str, visited: dict[str, bool] = {}) -> Vertex[T] | None:

    if vertex.key == key:
        return vertex

    visited[vertex.key] = True

    for adjacent_vertex in vertex.adjacent_vertices.values():

        if not visited.get(adjacent_vertex.key):
            searched_vertex = depth_first_search_vertex(
                adjacent_vertex, key, visited)

            if searched_vertex:
                return searched_vertex

    return None


def breadth_first_search[T](vertex: Vertex[T], fn: Callable[[Vertex[T]], None]) -> None:
    queue = Queue[Vertex[T]]()

    visited: dict[str, bool] = {}

    fn(vertex)

    visited[vertex.key] = True

    queue.enqueue(vertex)

    while queue.size:
        current_vertex = queue.dequeue()

        if current_vertex:

            for adjacent in current_vertex.adjacent_vertices.values():

                adjacent_visited = visited.get(adjacent.key, False)

                if not adjacent_visited:
                    fn(adjacent)
                    visited[adjacent.key] = True
                    queue.enqueue(adjacent)


class WeightedVertex:
    def __init__(self, key: str) -> None:
        self.key = key
        self.adjacent_vertices: dict[str, WeightedVertex] = {}
        self.vertices_weights: dict[str, float] = {}

    def add_route(self, vertex: WeightedVertex, weight: float) -> None:
        self.adjacent_vertices[vertex.key] = vertex
        self.vertices_weights[vertex.key] = weight


class PriorityQueueNode[T]:
    def __init__(self, data: T, priority: float) -> None:
        self.data = data
        self.priority = priority


class MinPriorityQueue[T]:

    def __init__(self) -> None:
        self.__data: list[PriorityQueueNode[T]] = []

    def enqueue(self, item: T, priority: float):
        node = PriorityQueueNode[T](item, priority)

        self.__data.append(node)

        index = len(self.__data) - 1

        while index > 0 and self.__data[index].priority < self.__data[self.__parent_index(index)].priority:
            parent_index = self.__parent_index(index)

            temp = self.__data[index]

            self.__data[index] = self.__data[parent_index]

            self.__data[parent_index] = temp

            index = parent_index

    def dequeue(self) -> T | None:

        if not len(self.__data):
            return None

        result = self.__data[0].data

        if len(self.__data) == 1:
            self.__data.pop()
            return result

        self.__data[0] = self.__data.pop()

        index = 0

        while self.__has_smaller_child(index):

            min_index = self.__find_smaller_index(index)

            temp = self.__data[index]

            self.__data[index] = self.__data[min_index]

            self.__data[min_index] = temp

            index = min_index

        return result

    def __find_smaller_index(self, index: int) -> int:
        left_index = self.__left_child_index(index)

        right_index = self.__right_child_index(index)

        if right_index > len(self.__data) - 1:
            return left_index

        left = self.__data[left_index]

        right = self.__data[right_index]

        min_index = left_index if left.priority < right.priority else right_index

        return min_index

    def __has_smaller_child(self, index: int) -> bool:

        size = len(self.__data)

        left_child_index = self.__left_child_index(index)

        if left_child_index < size and self.__data[index].priority > self.__data[left_child_index].priority:
            return True

        right_child_index = self.__right_child_index(index)

        if right_child_index < size and self.__data[index].priority > self.__data[right_child_index].priority:
            return True

        return False

    def __left_child_index(self, index: int) -> int:
        return (index * 2) + 1

    def __right_child_index(self, index: int) -> int:
        return (index * 2) + 2

    def __parent_index(self, index: int) -> int:
        result_float = (index - 1) / 2

        result = floor(result_float)

        return result

    def __len__(self):
        result = len(self.__data)

        return result


def dijkstra_shortest_path(start: WeightedVertex, end: WeightedVertex) -> list[str]:
    distances = {}

    vertices_paths = {}

    visited_vertices = {}

    unvisited_vertices = MinPriorityQueue[WeightedVertex]()

    unvisited_vertices.enqueue(start, 0)

    distances[start.key] = 0

    while len(unvisited_vertices):
        current_vertex = unvisited_vertices.dequeue()

        if current_vertex and not visited_vertices.get(current_vertex.key, False):

            visited_vertices[current_vertex.key] = True

            for key, vertex in current_vertex.adjacent_vertices.items():
                is_visited = visited_vertices.get(key, False)

                if not is_visited:
                    current_distance = distances.get(key)

                    distance_to_current_vertex = distances.get(
                        current_vertex.key, 0)

                    route_distance = current_vertex.vertices_weights.get(
                        key, 0)

                    accumulated_distance = distance_to_current_vertex + route_distance

                    unvisited_vertices.enqueue(vertex, accumulated_distance)

                    if current_distance is None or accumulated_distance < current_distance:
                        distances[key] = accumulated_distance
                        vertices_paths[key] = current_vertex.key

    path_vertex_name = end.key

    shortest_path: list[str] = []

    shortest_path.append(path_vertex_name)

    while start.key != path_vertex_name:
        previous = vertices_paths[path_vertex_name]

        shortest_path.append(previous)

        path_vertex_name = previous

    shortest_path.reverse()

    return shortest_path


def unweighted_graph_shortest_path(start: Vertex, end: Vertex) -> list[str]:
    distances = {}

    vertices_paths = {}

    visited = {}

    queue = MinPriorityQueue[Vertex]()

    distances[start.key] = 0

    queue.enqueue(start, 0)

    while len(queue):
        current_vertex = queue.dequeue()

        if current_vertex and not visited.get(current_vertex.key):
            visited[current_vertex.key] = True

            for key, adjacent in current_vertex.adjacent_vertices.items():
                if not visited.get(key):

                    distance = distances.get(key)

                    accumulated_distance = distances.get(
                        current_vertex.key, 0) + 1

                    queue.enqueue(adjacent, accumulated_distance)

                    if not distance or accumulated_distance < distance:
                        distances[key] = accumulated_distance
                        vertices_paths[key] = current_vertex.key

    path = []

    current = end.key

    path.append(current)

    while start.key != current:
        previous = vertices_paths.get(current)
        path.append(previous)
        current = previous

    path.reverse()

    return path
