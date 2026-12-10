from Model.Task import Task
from Model.TaskManager import TaskManager


def test_implementation():
    """Test the priority queue with heap and AVL tree indexing."""
    manager = TaskManager()
    
    # Insert tasks
    print("=== Inserting tasks ===")
    t1 = manager.insert_task("101", "Lavar ropa", "alta", "15/12/2026")
    t2 = manager.insert_task("102", "Estudiar algoritmos", "media", "20/12/2026")
    t3 = manager.insert_task("103", "Lavar Loza", "baja", "10/12/2026")
    t4 = manager.insert_task("104", "Comprar alimentos", "alta", "12/12/2026")
    t5 = manager.insert_task("105", "Entregar proyecto", "alta", "18/12/2026")
    
    print(f"Inserted: {t1}, {t2}, {t3}, {t4}, {t5}")
    
    # Test search by ID (AVL tree) - Operaciones basicas Agregar tarea
    print("\n=== Searching tasks by ID ===")
    found = manager.search_task("103")
    print(f"Search ID 103: {found}")
    
    found = manager.search_task("999")
    print(f"Search ID 999 (not found): {found}")
    
    # Test extract max priority (heap)
    print("\n=== Extracting max priority task ===")
    max_task = manager.extract_max_priority_task()
    print(f"Extracted highest priority task: {max_task}")
    
    # Search after extraction
    print("\n=== After extraction ===")
    found = manager.search_task("104")
    print(f"Search ID 104 (should still exist): {found}")
    
    # List all tasks by ID (sorted from AVL)
    print("\n=== All tasks (sorted by ID) ===")
    all_tasks = manager.list_all_tasks()
    for task_id, task in all_tasks:
        print(f"  {task_id}: {task.description} - {task.priority}")
    
    # Check if task was removed
    print(f"\nTask 104 in manager: {manager.contains('104')}")
    
    # List by priority
    print("\n=== Tasks by priority order ===")
    priority_tasks = manager.list_by_priority()
    for task in priority_tasks:
        print(f"  {task.ID}: {task.description} - {task.priority}")

    print("\n=== Attempt to delete task 103 ===")
    manager.deleteTask("103")



if __name__ == "__main__":
    test_implementation()
