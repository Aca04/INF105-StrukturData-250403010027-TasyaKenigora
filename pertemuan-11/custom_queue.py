
class QueueNode:
    """Simpul internal untuk antrean BFS."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    """Implementasi Queue berbasis Linked List."""

    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self):
        """Memeriksa apakah antrean kosong."""
        return self._front is None

    def enqueue(self, data):
        """Menambahkan data ke bagian belakang antrean."""
        new_node = QueueNode(data)

        if self.is_empty():
            self._front = new_node
        else:
            self._rear.next = new_node

        self._rear = new_node
        self._size += 1

    def dequeue(self):
        """Mengambil data dari bagian depan antrean."""
        if self.is_empty():
            raise IndexError(
                "Queue Underflow: Antrean kosong!"
            )

        removed_data = self._front.data
        self._front = self._front.next

        if self._front is None:
            self._rear = None

        self._size -= 1
        return removed_data

    def peek(self):
        """Melihat data paling depan tanpa menghapusnya."""
        if self.is_empty():
            raise IndexError("Antrean kosong!")

        return self._front.data

    def size(self):
        """Mengembalikan jumlah data dalam antrean."""
        return self._size

    def __len__(self):
        return self._size
