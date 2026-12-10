from Model.Task import Task
from Model.BinaryHeap import BinaryHeap
from Model.AVLTree import AVLTree


class TaskManager:
    """Manages tasks using both a binary heap priority queue and an AVL tree index."""
    
    def __init__(self):
        self.heap = BinaryHeap()  # Priority queue for extracting highest priority task
        self.avl_index = AVLTree()  # AVL tree for O(log n) search by ID
        self.tasks = {}  # Dictionary to store task objects by ID
    
    def insert_task(self, task_id, description, priority, expire_date):
        """Insert a new task into both data structures."""

        if self.tasks.get(task_id, -1) != -1:
            print("La tarea ya esta registrada")
            return

        task = Task(task_id, description, priority, expire_date)
        
        # Insert into binary heap (priority queue)
        self.heap.insert(task_id, priority, task)
        
        # Insert into AVL tree (index by unique ID)
        self.avl_index.insert(task_id, task)
        
        # Store in dictionary for easy access
        self.tasks[task_id] = task
        
        return task
    
    def extract_max_priority_task(self):
        """Extract the task with highest priority from the heap and remove from AVL index."""
        if self.heap.is_empty():
            return None
        
        priority_val, task_id, task = self.heap.extract_max()
        
        if task is not None:
            # Remove from AVL tree index
            self.avl_index.delete(task_id)
            # Remove from dictionary
            if task_id in self.tasks:
                del self.tasks[task_id]
        
        return task
    
    def search_task(self, task_id):
        """Search for a task by its unique identifier in the AVL tree."""
        return self.avl_index.search(task_id)
    
    def get_task(self, task_id):
        """Get a task by ID from the dictionary."""
        return self.tasks.get(task_id)
    
    def list_all_tasks(self):
        """List all tasks from the AVL tree in sorted order by ID."""
        return self.avl_index.inorder_traversal()
    
    def list_by_priority(self):
        """List tasks ordered by priority (extract from heap without removing)."""
        tasks = []
        temp_heap = BinaryHeap()
        
        # Copy all tasks to temp heap
        for task_id, task in self.tasks.items():
            temp_heap.insert(task_id, task.priority, task)
        
        # Extract in priority order
        result = []
        while not temp_heap.is_empty():
            _, _, task = temp_heap.extract_max()
            if task is not None:
                result.append(task)
        return result
    
    def contains(self, task_id):
        """Check if a task with the given ID exists."""
        return self.avl_index.search(task_id) is not None

    def deleteTask(self, task_id):
        if self.heap.delete_by_id(task_id=task_id):
            print(f"Task: {task_id} deleted succesfully.")
        else:
           print(f"Problem deleting Task: {task_id}.")