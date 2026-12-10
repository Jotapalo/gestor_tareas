from Model.TaskManager import TaskManager


def test_implementation():
    manager = TaskManager()

    print("=== Insertando tareas ===")
    manager.insert_task(101, "Lavar ropa", "alta", "15/12/2026")
    manager.insert_task(102, "Estudiar algoritmos", "media", "20/12/2026")
    manager.insert_task(103, "Lavar loza", "baja", "10/12/2026")
    manager.insert_task(20, "Comprar alimentos", "alta", "12/12/2026")

    print("\n=== Listado ordenado por ID (AVL) ===")
    for task in manager.list_all_tasks():
        print(" ", task)

    print("\n=== Actualizando tarea 103 a prioridad alta ===")
    manager.update_task(103, priority="alta")
    print(" ", manager.search_task(103))

    print("\n=== Eliminando tarea 102 ===")
    print("Eliminada:", manager.delete_task(102))
    print("¿Existe 102 en el AVL?:", manager.contains(102))

    print("\n=== Extrayendo tarea más prioritaria ===")
    print("Extraída:", manager.extract_max_priority_task())


if __name__ == "__main__":
    test_implementation()