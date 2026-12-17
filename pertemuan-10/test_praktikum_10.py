
"""Pengujian otomatis Praktikum 10 menggunakan unittest."""

import unittest

from praktikum_10 import (
    BSTNode,
    BinarySearchTree,
    left_rotate,
    right_rotate
)


class TestBSTAndAVL(unittest.TestCase):
    """Pengujian Binary Search Tree dan rotasi AVL."""

    def setUp(self):
        """Menyiapkan BST sebelum setiap pengujian."""
        self.bst = BinarySearchTree()

        for value in [50, 30, 70, 20, 40, 60, 80]:
            self.bst.insert(value)

    def test_insert_and_inorder(self):
        """Menguji insert dan hasil In-Order."""
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    def test_search(self):
        """Menguji pencarian data."""
        self.assertTrue(self.bst.search(40))
        self.assertTrue(self.bst.search(80))
        self.assertFalse(self.bst.search(99))

    def test_delete_all_cases(self):
        """Menguji penghapusan tiga kasus BST."""

        # Kasus 1: Menghapus leaf node (20).
        self.bst.delete(20)

        self.assertEqual(
            self.bst.inorder_traversal(),
            [30, 40, 50, 60, 70, 80]
        )

        # Kasus 2: Menghapus node satu anak (30).
        self.bst.delete(30)

        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 50, 60, 70, 80]
        )

        # Kasus 3: Menghapus node dua anak (50).
        self.bst.delete(50)

        self.assertEqual(self.bst.root.key, 60)

        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 60, 70, 80]
        )

    def test_delete_missing_key(self):
        """Menguji penghapusan kunci yang tidak tersedia."""
        original = self.bst.inorder_traversal()

        self.bst.delete(999)

        self.assertEqual(
            self.bst.inorder_traversal(),
            original
        )

    def test_delete_root_only_node(self):
        """Menguji penghapusan root pada pohon satu simpul."""
        bst = BinarySearchTree()
        bst.insert(10)
        bst.delete(10)

        self.assertIsNone(bst.root)
        self.assertEqual(bst.inorder_traversal(), [])

    def test_skewed_vs_balanced_height(self):
        """Menguji tinggi dan Balance Factor BST."""

        skewed = BinarySearchTree()

        for value in [10, 20, 30, 40]:
            skewed.insert(value)

        self.assertEqual(
            skewed.get_height(skewed.root),
            3
        )

        self.assertEqual(
            skewed.get_balance_factor(skewed.root),
            -3
        )

        balanced = BinarySearchTree()

        for value in [40, 20, 60, 10, 30, 50, 70]:
            balanced.insert(value)

        self.assertEqual(
            balanced.get_height(balanced.root),
            2
        )

        self.assertEqual(
            balanced.get_balance_factor(balanced.root),
            0
        )

    def test_avl_right_rotation(self):
        """Menguji rotasi kanan untuk kasus LL."""

        root_ll = BSTNode(30)
        root_ll.left = BSTNode(20)
        root_ll.left.left = BSTNode(10)

        new_root = right_rotate(root_ll)

        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)

    def test_avl_left_rotation(self):
        """Menguji rotasi kiri untuk kasus RR."""

        root_rr = BSTNode(10)
        root_rr.right = BSTNode(20)
        root_rr.right.right = BSTNode(30)

        new_root = left_rotate(root_rr)

        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)

    def test_rotation_preserves_subtree(self):
        """Menguji agar subtree tidak hilang saat rotasi."""

        root = BSTNode(30)
        root.left = BSTNode(20)
        root.right = BSTNode(40)
        root.left.left = BSTNode(10)
        root.left.right = BSTNode(25)

        new_root = right_rotate(root)

        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)
        self.assertEqual(new_root.right.left.key, 25)
        self.assertEqual(new_root.right.right.key, 40)


if __name__ == "__main__":
    unittest.main()
