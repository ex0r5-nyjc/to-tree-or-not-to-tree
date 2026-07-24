class Node:
    """Node class for binary tree storing student records."""

    def __init__(self, id: int, name: str):
        """Initialize a new node with student record.

        Args:
            id: Student ID (used as sorting key)
            name: Student name
        """
        # Replace this code with your implementation
        self.id = id
        self.name = name
        self.left = None
        self.right = None

    def preorder(self) -> list[dict]:
        """Return preorder traversal as list of dicts.

        Returns:
            List of {id, name} dicts in preorder (root, left, right)
        """
        # Replace this code with your implementation
        root, left, right = [{"id": self.id, "name": self.name}], [], []
        if self.left != None:
            left = self.left.preorder()
        if self.right != None:
            right = self.right.preorder()

        return root + left + right


    def inorder(self) -> list[dict]:
        """Return inorder traversal as list of dicts.

        Returns:
            List of {id, name} dicts in inorder (left, root, right)
        """
        # Replace this code with your implementation
        root, left, right = [{"id": self.id, "name": self.name}], [], []
        if self.left != None:
            left = self.left.inorder()
        if self.right != None:
            right = self.right.inorder()

        return left + root + right

    def postorder(self) -> list[dict]:
        """Return postorder traversal as list of dicts.

        Returns:
            List of {id, name} dicts in postorder (left, right, root)
        """
        # Replace this code with your implementation
        root, left, right = [{"id": self.id, "name": self.name}], [], []
        if self.left != None:
            left = self.left.postorder()
        if self.right != None:
            right = self.right.postorder()

        return left + right + root


class Tree:
    """Binary search tree for storing and managing student records."""

    def __init__(self):
        """Initialize an empty tree."""
        self.root = None

    def add(self, id: int, name: str) -> None:
        """Add a new student record to the tree.

        Args:
            id: Student ID (used as sorting key)
            name: Student name

        Note:
            If id already exists, this operation should be ignored.
        """
        # Replace this code with your implementation
        if self.root == None:
            self.root = Node(id, name)
            return
        current_node = self.root
        while current_node != None:
            if id == current_node.id:
                return
            previous_node = current_node
            if id > current_node.id:
                current_node = current_node.right
            else:
                current_node = current_node.left
        if id > previous_node.id:
            previous_node.right = Node(id, name)
        else:
            previous_node.left = Node(id, name)

    def find_node(self, id: int):
        """Find a student node by ID.

        Args:
            id: Student ID to search for

        Returns:
            Node object if found, None otherwise
        """
        # Replace this code with your implementation
        current_node = self.root
        while current_node != None:
            if id == current_node.id:
                return current_node
            if id > current_node.id:
                current_node = current_node.right
            else:
                current_node = current_node.left

    def preorder(self) -> list[dict]:
        """Return preorder traversal of tree.

        Returns:
            List of {id, name} dicts in preorder (root, left, right)
        """
        # Replace this code with your implementation
        if self.root == None:
            return []
        return self.root.preorder()

    def inorder(self) -> list[dict]:
        """Return inorder traversal of tree.

        Returns:
            List of {id, name} dicts in inorder (left, root, right)
        """
        # Replace this code with your implementation
        if self.root == None:
            return []
        return self.root.inorder()

    def postorder(self) -> list[dict]:
        """Return postorder traversal of tree.

        Returns:
            List of {id, name} dicts in postorder (left, right, root)
        """
        # Replace this code with your implementation
        if self.root == None:
            return []
        return self.root.postorder()


# Sample data for testing
if __name__ == "__main__":
    # Create a new tree
    tree = Tree()

    # Add sample student records
    # Format: tree.add(id, name)
    tree.add(50, "Alice")
    tree.add(30, "Bob")
    tree.add(70, "Charlie")
    tree.add(20, "Diana")
    tree.add(40, "Eve")
    tree.add(60, "Frank")
    tree.add(70, "Charlie")
    tree.add(80, "Grace")

    print("Tree created with sample data:")
    print(f"Inorder traversal (sorted by ID): {tree.inorder()}")
    print(f"Preorder traversal: {tree.preorder()}")
    print(f"Postorder traversal: {tree.postorder()}")

    # Test find_node
    print("\nTesting find_node:")
    node = tree.find_node(30)
    if node:
        print(f"Find ID 30: Found node with id={node.id}, name={node.name}")
    else:
        print("Find ID 30: Not found")

    node = tree.find_node(999)
    if node:
        print(f"Find ID 999: Found node with id={node.id}, name={node.name}")
    else:
        print("Find ID 999: Not found")

    print("\nTest complete! Run 'python test_main.py' to run automated tests.")
