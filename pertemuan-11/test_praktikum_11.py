
import unittest

from praktikum_11 import GraphMatrix, GraphList


class TestGraphImplementations(unittest.TestCase):

    def test_adjacency_matrix_undirected(self):
        gm = GraphMatrix(4, directed=False)

        gm.add_edge(0, 1)
        gm.add_edge(1, 2)

        self.assertTrue(gm.is_adjacent(0, 1))
        self.assertTrue(gm.is_adjacent(1, 0))
        self.assertFalse(gm.is_adjacent(0, 3))

        gm.remove_edge(0, 1)

        self.assertFalse(gm.is_adjacent(0, 1))
        self.assertFalse(gm.is_adjacent(1, 0))

    def test_adjacency_matrix_directed(self):
        gm = GraphMatrix(3, directed=True)

        gm.add_edge(0, 1)

        self.assertTrue(gm.is_adjacent(0, 1))
        self.assertFalse(gm.is_adjacent(1, 0))

        gm.remove_edge(0, 1)

        self.assertFalse(gm.is_adjacent(0, 1))

    def test_graph_matrix_invalid_vertex(self):
        gm = GraphMatrix(3)

        with self.assertRaises(IndexError):
            gm.add_edge(0, 5)

        with self.assertRaises(IndexError):
            gm.is_adjacent(-1, 0)

    def test_graph_list_bfs_and_dfs(self):
        gl = GraphList(directed=False)

        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Gresik"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri")
        ]

        for u, v in edges:
            gl.add_edge(u, v)

        bfs_res = gl.bfs("Malang")
        dfs_res = gl.dfs("Malang")

        self.assertEqual(len(bfs_res), 6)
        self.assertEqual(len(dfs_res), 6)

        self.assertEqual(bfs_res[0], "Malang")
        self.assertEqual(dfs_res[0], "Malang")

        self.assertEqual(len(set(bfs_res)), 6)
        self.assertEqual(len(set(dfs_res)), 6)

    def test_bfs_invalid_start(self):
        gl = GraphList()
        gl.add_edge("A", "B")

        with self.assertRaises(ValueError):
            gl.bfs("Z")

    def test_dfs_invalid_start(self):
        gl = GraphList()
        gl.add_edge("A", "B")

        with self.assertRaises(ValueError):
            gl.dfs("Z")

    def test_cycle_detection(self):
        cyclic_graph = GraphList(directed=False)

        cyclic_graph.add_edge("A", "B")
        cyclic_graph.add_edge("B", "C")
        cyclic_graph.add_edge("C", "A")

        self.assertTrue(
            cyclic_graph.has_cycle_undirected()
        )

    def test_acyclic_graph(self):
        acyclic_graph = GraphList(directed=False)

        acyclic_graph.add_edge("A", "B")
        acyclic_graph.add_edge("B", "C")
        acyclic_graph.add_edge("C", "D")

        self.assertFalse(
            acyclic_graph.has_cycle_undirected()
        )

    def test_cycle_detection_disconnected_graph(self):
        gl = GraphList(directed=False)

        gl.add_edge("A", "B")
        gl.add_edge("C", "D")
        gl.add_edge("D", "E")
        gl.add_edge("E", "C")

        self.assertTrue(gl.has_cycle_undirected())

    def test_shortest_path_bfs(self):
        gl = GraphList(directed=False)

        gl.add_edge("A", "B")
        gl.add_edge("B", "C")
        gl.add_edge("C", "D")
        gl.add_edge("A", "D")

        result = gl.shortest_path_bfs("A", "D")

        self.assertEqual(result, ["A", "D"])

    def test_shortest_path_unreachable(self):
        gl = GraphList(directed=False)

        gl.add_edge("A", "B")
        gl.add_edge("C", "D")

        self.assertIsNone(
            gl.shortest_path_bfs("A", "D")
        )

    def test_shortest_path_same_vertex(self):
        gl = GraphList()
        gl.add_vertex("A")

        self.assertEqual(
            gl.shortest_path_bfs("A", "A"),
            ["A"]
        )

    def test_directed_graph(self):
        gl = GraphList(directed=True)

        gl.add_edge("A", "B")

        self.assertEqual(gl.bfs("A"), ["A", "B"])
        self.assertEqual(gl.bfs("B"), ["B"])

        with self.assertRaises(ValueError):
            gl.has_cycle_undirected()


if __name__ == "__main__":
    unittest.main()
