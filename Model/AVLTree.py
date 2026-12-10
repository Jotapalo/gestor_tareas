class AVLTreeNode:
    """Node for AVL tree storing tasks keyed by unique ID."""
    
    def __init__(self, task_id, task_obj):
        self.task_id = task_id
        self.task = task_obj
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """Self-balancing AVL tree for O(log n) search by task ID."""
    
    def __init__(self):
        self.root = None
    
    def _height(self, node):
        if node is None:
            return 0
        return node.height
    
    def _balance_factor(self, node):
        if node is None:
            return 0
        return self._height(node.left) - self._height(node.right)
    
    def _update_height(self, node):
        if node is not None:
            node.height = 1 + max(self._height(node.left), self._height(node.right))
    
    def _rotate_left(self, z):
        y = z.right
        T2 = y.left
        
        y.left = z
        z.right = T2
        
        self._update_height(z)
        self._update_height(y)
        
        return y
    
    def _rotate_right(self, z):
        y = z.left
        T3 = y.right
        
        y.right = z
        z.left = T3
        
        self._update_height(z)
        self._update_height(y)
        
        return y
    
    def _balance(self, node):
        """Balance a node and return the new root of the subtree."""
        self._update_height(node)
        
        balance = self._balance_factor(node)
        
        # Left Heavy
        if balance > 1:
            if self._balance_factor(node.left) < 0:
                # LR case: left-right
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        
        # Right Heavy
        if balance < -1:
            if self._balance_factor(node.right) > 0:
                # RL case: right-left
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        
        return node
    
    def insert(self, task_id, task_obj):
        """Insert a task into the AVL tree by task ID."""
        self.root = self._insert_recursive(self.root, task_id, task_obj)
    
    def _insert_recursive(self, node, task_id, task_obj):
        if node is None:
            return AVLTreeNode(task_id, task_obj)
        
        if task_id < node.task_id:
            node.left = self._insert_recursive(node.left, task_id, task_obj)
        elif task_id > node.task_id:
            node.right = self._insert_recursive(node.right, task_id, task_obj)
        else:
            # Duplicate ID - update the task
            node.task = task_obj
            return node
        
        return self._balance(node)
    
    def search(self, task_id):
        """Search for a task by ID. Returns the task object or None."""
        return self._search_recursive(self.root, task_id)
    
    def _search_recursive(self, node, task_id):
        if node is None or node.task_id == task_id:
            return node.task if node else None
        
        if task_id < node.task_id:
            return self._search_recursive(node.left, task_id)
        else:
            return self._search_recursive(node.right, task_id)
    
    def delete(self, task_id):
        """Delete a task from the AVL tree by ID. Returns the deleted task or None."""
        self.root = self._delete_recursive(self.root, task_id)
    
    def _delete_recursive(self, node, task_id):
        if node is None:
            return None
        
        if task_id < node.task_id:
            node.left = self._delete_recursive(node.left, task_id)
        elif task_id > node.task_id:
            node.right = self._delete_recursive(node.right, task_id)
        else:
            # Found the node to delete
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                # Two children: get inorder successor (smallest in right subtree)
                temp = self._min_value_node(node.right)
                node.task_id = temp.task_id
                node.task = temp.task
                node.right = self._delete_recursive(node.right, temp.task_id)
        
        if node is None:
            return None
        
        self._update_height(node)
        return self._balance(node)
    
    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def inorder_traversal(self):
        """Return tasks in sorted order by ID."""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append((node.task_id, node.task))
            self._inorder_recursive(node.right, result)
    
    def size(self):
        return self._size_recursive(self.root)
    
    def _size_recursive(self, node):
        if node is None:
            return 0
        return 1 + self._size_recursive(node.left) + self._size_recursive(node.right)

