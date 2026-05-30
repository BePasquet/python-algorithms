

from graph import Vertex, WeightedVertex, dijkstra_shortest_path, unweighted_graph_shortest_path


def create_routes_graph() -> None:
    atlanta = WeightedVertex('atlanta')
    boston = WeightedVertex('boston')
    chicago = WeightedVertex('chicago')
    denver = WeightedVertex('denver')
    el_paso = WeightedVertex('el paso')

    atlanta.add_route(boston, 100)
    atlanta.add_route(denver, 160)

    boston.add_route(chicago, 120)
    boston.add_route(denver, 180)

    chicago.add_route(el_paso, 80)

    denver.add_route(chicago, 40)
    denver.add_route(el_paso, 140)

    el_paso.add_route(boston, 100)

    result = dijkstra_shortest_path(atlanta, el_paso)

    expected = ['atlanta', 'denver', 'chicago', 'el paso']

    for i in range(len(result)):
        assert result[i] == expected[i]
    print(result)


def create_social_network_graph() -> None:
    idris = Vertex('idris')
    kamil = Vertex('kamil')
    lina = Vertex('lina')
    talia = Vertex('talia')
    ken = Vertex('ken')
    marco = Vertex('marco')
    sasha = Vertex('sasha')

    idris.add_adjacent(kamil)
    idris.add_adjacent(talia)

    kamil.add_adjacent(lina)

    talia.add_adjacent(ken)

    ken.add_adjacent(marco)

    marco.add_adjacent(sasha)

    sasha.add_adjacent(lina)

    path = unweighted_graph_shortest_path(idris, lina)
    print(path)
