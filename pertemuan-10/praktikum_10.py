
"""Praktikum 10: Binary Search Tree dan Simulasi Rotasi AVL."""


class BSTNode:
    """Representasi satu simpul pada Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) dari nol."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Menyisipkan kunci baru ke dalam BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        """Proses penyisipan secara rekursif."""
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    def search(self, key):
        """Mencari kunci dan mengembalikan True atau False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        """Proses pencarian secara rekursif."""
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan data secara terurut ascending."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        """Penelusuran In-Order: Left, Node, Right."""
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def find_min_node(self, node):
        """Mencari simpul dengan nilai terkecil pada subtree."""
        current = node

        while current is not None and current.left is not None:
            current = current.left

        return current

    def delete(self, key):
        """Menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        """Proses penghapusan simpul secara rekursif."""
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:
            # Kasus 1 dan 2: tidak memiliki anak kiri.
            if node.left is None:
                return node.right

            # Kasus 2: tidak memiliki anak kanan.
            elif node.right is None:
                return node.left

            # Kasus 3: memiliki dua anak.
            # Gunakan In-Order Successor.
            successor = self.find_min_node(node.right)
            node.key = successor.key

            node.right = self._delete_recursive(
                node.right,
                successor.key
            )

        return node

    def get_height(self, node):
        """Menghitung tinggi pohon. Pohon kosong memiliki tinggi -1."""
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def get_balance_factor(self, node):
        """Menghitung Balance Factor = tinggi kiri - tinggi kanan."""
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )


def right_rotate(z):
    """Simulasi Single Right Rotation untuk kasus Left-Left."""
    if z is None or z.left is None:
        return z

    y = z.left
    t3 = y.right

    # Melakukan rotasi pointer.
    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    """Simulasi Single Left Rotation untuk kasus Right-Right."""
    if z is None or z.right is None:
        return z

    y = z.right
    t2 = y.left

    # Melakukan rotasi pointer.
    y.left = z
    z.right = t2

    return y


def print_tree_info(title, bst):
    """Menampilkan informasi tinggi dan Balance Factor pohon."""
    print(f"\n{title}")
    print("In-Order       :", bst.inorder_traversal())
    print("Tinggi Pohon   :", bst.get_height(bst.root))
    print("Balance Factor :", bst.get_balance_factor(bst.root))


if __name__ == "__main__":

    # ==========================================
    # TUGAS 1: KONSTRUKSI DASAR BST
    # ==========================================

    print("=" * 50)
    print("TUGAS 1: KONSTRUKSI DASAR BINARY SEARCH TREE")
    print("=" * 50)

    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for value in data:
        bst.insert(value)

    print("Data awal       :", data)
    print("In-Order        :", bst.inorder_traversal())
    print("Cari 40         :", bst.search(40))
    print("Cari 99         :", bst.search(99))

    # ==========================================
    # TUGAS 2: PENGHAPUSAN TIGA KASUS
    # ==========================================

    print("\n" + "=" * 50)
    print("TUGAS 2: OPERASI DELETE BST")
    print("=" * 50)

    bst.delete(20)
    print("Setelah hapus 20:", bst.inorder_traversal())

    bst.delete(30)
    print("Setelah hapus 30:", bst.inorder_traversal())

    bst.delete(50)
    print("Setelah hapus 50:", bst.inorder_traversal())
    print("Root baru       :", bst.root.key)

    # ==========================================
    # TUGAS 3: PERBANDINGAN TINGGI POHON
    # ==========================================

    print("\n" + "=" * 50)
    print("TUGAS 3: BST BALANCED VS SKEWED")
    print("=" * 50)

    bst_balanced = BinarySearchTree()

    data_balanced = [40, 20, 60, 10, 30, 50, 70]

    for value in data_balanced:
        bst_balanced.insert(value)

    print_tree_info("BST BALANCED", bst_balanced)

    bst_skewed = BinarySearchTree()

    data_skewed = [10, 20, 30, 40, 50, 60, 70]

    for value in data_skewed:
        bst_skewed.insert(value)

    print_tree_info("BST SKEWED", bst_skewed)

    # ==========================================
    # SIMULASI ROTASI AVL
    # ==========================================

    print("\n" + "=" * 50)
    print("SIMULASI ROTASI AVL")
    print("=" * 50)

    # Kasus LL: 30 -> 20 -> 10
    root_ll = BSTNode(30)
    root_ll.left = BSTNode(20)
    root_ll.left.left = BSTNode(10)

    print("\nSebelum Right Rotation:")
    print("Root:", root_ll.key)

    new_root_ll = right_rotate(root_ll)

    print("Sesudah Right Rotation:")
    print("Root Baru:", new_root_ll.key)
    print("Anak Kiri:", new_root_ll.left.key)
    print("Anak Kanan:", new_root_ll.right.key)

    # Kasus RR: 10 -> 20 -> 30
    root_rr = BSTNode(10)
    root_rr.right = BSTNode(20)
    root_rr.right.right = BSTNode(30)

    print("\nSebelum Left Rotation:")
    print("Root:", root_rr.key)

    new_root_rr = left_rotate(root_rr)

    print("Sesudah Left Rotation:")
    print("Root Baru:", new_root_rr.key)
    print("Anak Kiri:", new_root_rr.left.key)
    print("Anak Kanan:", new_root_rr.right.key)

    print("\nPraktikum 10 selesai dijalankan.")
