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
        result = [{'id': self.id, 'name': self.name}]
        if self.left:
            result.extend(self.left.preorder())  # extend adds two lists together
        if self.right:
            result.extend(self.right.preorder())
        return result

    def inorder(self) -> list[dict]:
        """Return inorder traversal as list of dicts.

        Returns:
            List of {id, name} dicts in inorder (left, root, right)
        """
        # Replace this code with your implementation
        result = []
        if self.left:
            result.extend(self.left.preorder())
        result.append({'id': self.id, 'name': self.name})
        if self.right:
            result.extend(self.right.preorder())
        return result

    def postorder(self) -> list[dict]:
        """Return postorder traversal as list of dicts.

        Returns:
            List of {id, name} dicts in postorder (left, right, root)
        """
        # Replace this code with your implementation
        result = []
        if self.left:
            result.extend(self.left.preorder())
        if self.right:
            result.extend(self.right.preorder())
        result.append({'id': self.id, 'name': self.name})
        return result

# Helper functions for Tree.delete():
def delete_0_child_node(parent: Node, node: Node, side: str) -> None:
    """Delete a leaf node."""
    if side == "left":
        parent.left = None
    elif side == "right":
        parent.right = None

def delete_1_child_node(parent: Node, node: Node, side: str) -> None:
    """Delete a single-child node."""
    # Get a reference to node's child
    if node.left is not None:
        child = node.left
    elif node.right is not None:
        child = node.right
    # Unlink node
    if side == "left":
        parent.left = child
    elif side == "right":
        parent.right = child

def _get_adjacent_node(node: Node) -> tuple[Node, Node, str]:
    """Helper function that retrieves adjacent node of given node, along
    with its parent, and whether it is the left or right child.
    This implementation retrieves the next-larger node (smallest node of
    right subtree). You can also use the next-smaller node (largest node
    of left subtree).
    The node is assumed to have two child nodes, hence an adjacent node
    will exist.
    """
    parent = node
    node = node.right
    side = "right"
    while node.left is not None:
        parent = node
        node = node.left
        side = "left"
    return node, parent, side

def delete_2_child_node(parent: Node, node: Node, side: str) -> None:
    adjacent_node, adjacent_parent, adjacent_side = _get_adjacent_node(node)
    # Replace node data
    node.id, node.name = adjacent_node.id, adjacent_node.name
    # Remove adjacent_node
    if adjacent_node.left is None and adjacent_node.right is None:
        delete_0_child_node(adjacent_parent, adjacent_node, adjacent_side)
    elif adjacent_node.left is None or adjacent_node.right is None:
        delete_1_child_node(adjacent_parent, adjacent_node, adjacent_side)
    else:
        delete_2_child_node(adjacent_parent, adjacent_node, adjacent_side)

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

    def _find_with_parent(self, id: int) -> tuple[Node, Node, str] | None:
        """Helper function that returns the node with matching id, its
        parent, and whether it is the left or right child.
        If the node is not found, returns None.
        """
        parent = None
        node = self.root
        side = None
        while node is not None:
            if id == node.id:
                return node, parent, side
            elif id < node.id:
                if node.left is None:
                    return None
                else:
                    parent, node, side = node, node.left, "left"  # traverse left
            else:  # id > node.id
                if node.right is None:
                    return None
                else:
                    parent, node, side = node, node.right, "right"  # traverse right
        # if loop exits, node is not found
        return None

    def delete(self, id: int) -> bool:
        """Unlinks the node with matching id from the tree.
        Returns True if successful, False if unsuccessful.
        """
        # Handling of empty tree is not shown here for brevity
        # Use helper function to find matching node and its parent
        result = self._find_with_parent(id)
        if result is None:
            return False
        # Unpack for easier usage
        node, node_parent, side = result
        if node.left is None and node.right is None:
            delete_0_child_node(node_parent, node, side)
        elif node.left is None or node.right is None:
            delete_1_child_node(node_parent, node, side)
        else:
            delete_2_child_node(node_parent, node, side)
            

    def find_node(self, id: int) -> 'Node | None':
        """Find a student node by ID.

        Args:
            id: Student ID to search for

        Returns:
            Node object if found, None otherwise
        """
        # Replace this code with your implementation
        # 'Node | None' means the function returns either Node or None
        current_node = self.root
        while current_node != None:
            if id == current_node.id:
                return current_node
            if id > current_node.id:
                current_node = current_node.right
            else:
                current_node = current_node.left
        # function ends, effectively meaning "return None"

    def preorder(self) -> list[dict]:
        """Return preorder traversal of tree.

        Returns:
            List of {id, name} dicts in preorder (root, left, right)
        """
        # Replace this code with your implementation
        if self.root == None:
            return []
        return self.root.preorder()

        # Alternatively: (uses helper function, without the need for Node.preorder())
        # contents = []
        # def preorderhelper(node):
        #     if node is not None:
        #         contents.append({'id':node.id, 'name':node.name})
        #         preorderhelper(node.left)
        #         preorderhelper(node.right)
        #
        # preorderhelper(self.root)
        # return contents
    
    def inorder(self) -> list[dict]:
        """Return inorder traversal of tree.

        Returns:
            List of {id, name} dicts in inorder (left, root, right)
        """
        # Replace this code with your implementation
        if self.root == None:
            return []
        return self.root.inorder()

        # Alternatively: (uses helper function, without the need for Node.inorder())
        # contents = []
        # def inorderhelper(node):
        #     if node is not None:
        #         inorderhelper(node.left)
        #         contents.append({'id':node.id, 'name':node.name})
        #         inorderhelper(node.right)
        #
        # inorderhelper(self.root)
        # return contents

    def postorder(self) -> list[dict]:
        """Return postorder traversal of tree.

        Returns:
            List of {id, name} dicts in postorder (left, right, root)
        """
        # Replace this code with your implementation
        if self.root == None:
            return []
        return self.root.postorder()

        # Alternatively: (uses helper function, without the need for Node.postorder())
        # contents = []
        # def postorderhelper(node):
        #     if node is not None:
        #         postorderhelper(node.left)
        #         postorderhelper(node.right)
        #         contents.append({'id':node.id, 'name':node.name})
        #
        # postorderhelper(self.root)
        # return contents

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

    # Test delete node
    tree.delete(20)
    print("Tree created with sample data:")
    print(f"Preorder traversal: {tree.preorder()}")

    tree.delete(30)
    print("Tree created with sample data:")
    print(f"Preorder traversal: {tree.preorder()}")

    tree.delete(50)
    print("Tree created with sample data:")
    print(f"Preorder traversal: {tree.preorder()}")

    print("\nTest complete! Run 'python test_main.py' to run automated tests.")
