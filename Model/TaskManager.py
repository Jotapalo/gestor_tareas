from Model.Task import Task
from Model.BinaryHeap import BinaryHeap
from Model.AVLTree import AVLTree


class TaskManager:
    """Manages tasks using both a binary heap priority queue and an AVL tree index."""

    def __init__(self):
        self.heap = BinaryHeap()
        self.avl_index = AVLTree()

    def insert_task(self, task_id, description, priority, expire_date):
        """Insert a new task into both data structures."""
        task_id = int(task_id)
        if self.contains(task_id):
            raise ValueError(f"Ya existe una tarea con el ID {task_id}.")

        task = Task(task_id, description, priority, expire_date)
        self.heap.insert(task_id, task.priority, task)
        self.avl_index.insert(task_id, task)
        return task

    def update_task(self, task_id, description=None, priority=None, expire_date=None):
        """Update an existing task's fields and re-balance the heap if priority changes."""
        task_id = int(task_id)
        task = self.avl_index.search(task_id)
        if task is None:
            raise ValueError(f"No se encontró ninguna tarea con el ID {task_id}.")

        new_desc = description if description is not None else task.description
        new_prio = priority if priority is not None else task.priority
        new_date = expire_date if expire_date is not None else task.expire_date

        # Validate new values using Task constructor
        validated = Task(task_id, new_desc, new_prio, new_date)

        old_priority = task.priority
        task.description = validated.description
        task.priority = validated.priority
        task.expire_date = validated.expire_date

        if old_priority != task.priority:
            self.heap.update_priority(task_id, task.priority)

        return task

    def extract_max_priority_task(self):
        """Extract the highest priority task from the heap and remove it from the AVL index."""
        if self.heap.is_empty():
            return None

        _, task_id, task = self.heap.extract_max()
        if task is not None:
            self.avl_index.delete(task_id)

        return task

    def peek_max_priority_task(self):
        """Return the highest priority task without removing it."""
        top = self.heap.peek_max()
        return top[2] if top else None

    def search_task(self, task_id):
        """Search for a task by its unique identifier in the AVL tree."""
        return self.avl_index.search(int(task_id))

    def delete_task(self, task_id):
        """Delete a task from both the binary heap and the AVL tree."""
        task_id = int(task_id)
        removed_from_heap = self.heap.delete_by_id(task_id)
        removed_from_avl = self.avl_index.delete(task_id)
        return removed_from_heap and removed_from_avl

    def list_all_tasks(self):
        """List all tasks from the AVL tree in sorted order by ID."""
        return [task for _, task in self.avl_index.inorder_traversal()]

    def list_by_priority(self):
        """List tasks ordered by priority without modifying the main heap."""
        temp_heap = BinaryHeap()
        for _, task in self.avl_index.inorder_traversal():
            temp_heap.insert(task.ID, task.priority, task)

        result = []
        while not temp_heap.is_empty():
            _, _, task = temp_heap.extract_max()
            if task is not None:
                result.append(task)
        return result

    def contains(self, task_id):
        """Check if a task with the given ID exists in the AVL index."""
        return self.avl_index.search(int(task_id)) is not None