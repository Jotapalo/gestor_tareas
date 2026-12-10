import random
import time
import unittest
from Model.AVLTree import AVLTree
from Model.BinaryHeap import BinaryHeap
from Model.Task import Task
from Model.TaskManager import TaskManager


class TestGestorTareas(unittest.TestCase):
    """Suite de pruebas para el Sistema de Gestión de Tareas (Heap + AVL)."""

    def _verificar_invariante_heap(self, heap: BinaryHeap):
        """Verifica que todo nodo padre tenga prioridad >= a sus hijos y que task_indices sea consistente."""
        n = len(heap.heap)
        self.assertEqual(n, len(heap.task_indices), "Desincronización entre heap y task_indices")

        for i in range(n):
            prio, task_id, _ = heap.heap[i]
            self.assertEqual(heap.task_indices.get(task_id), i, f"Índice incorrecto para ID {task_id}")

            izq = 2 * i + 1
            der = 2 * i + 2
            if izq < n:
                self.assertGreaterEqual(prio, heap.heap[izq][0], f"Violación Max-Heap en hijo izq de {i}")
            if der < n:
                self.assertGreaterEqual(prio, heap.heap[der][0], f"Violación Max-Heap en hijo der de {i}")

    def _verificar_invariante_avl(self, avl: AVLTree, nodo=None, es_raiz=True):
        """Verifica orden BST, alturas exactas y factor de equilibrio en {-1, 0, 1}."""
        if es_raiz:
            nodo = avl.root
        if nodo is None:
            return 0

        if nodo.left:
            self.assertLess(nodo.left.task_id, nodo.task_id, "Violación BST a la izquierda")
        if nodo.right:
            self.assertGreater(nodo.right.task_id, nodo.task_id, "Violación BST a la derecha")

        alt_izq = self._verificar_invariante_avl(avl, nodo.left, False)
        alt_der = self._verificar_invariante_avl(avl, nodo.right, False)

        self.assertEqual(nodo.height, 1 + max(alt_izq, alt_der), f"Altura desactualizada en nodo {nodo.task_id}")
        fe = alt_izq - alt_der
        self.assertIn(fe, (-1, 0, 1), f"Árbol desbalanceado en nodo {nodo.task_id} con FE={fe}")

        return nodo.height

    # -------------------------------------------------------------------------
    # 1. PRUEBA DE INSERCIÓN Y ORDEN DE PRIORIDAD (HEAP)
    # -------------------------------------------------------------------------
    def test_1_insercion_y_orden_prioridad(self):
        """Ingresa múltiples tareas (incluyendo el ejemplo del PDF) y verifica el orden de extracción."""
        manager = TaskManager()

        # Caso de uso del PDF + tareas adicionales de distintas prioridades
        manager.insert_task(103, "Revisar correos electrónicos", "baja", "20/12/2026")
        manager.insert_task(102, "Comprar útiles escolares", "media", "18/12/2026")
        manager.insert_task(101, "Estudiar para el examen", "alta", "15/12/2026")
        manager.insert_task(104, "Hacer ejercicio", "baja", "21/12/2026")
        manager.insert_task(105, "Entregar proyecto ADA", "alta", "14/12/2026")

        self._verificar_invariante_heap(manager.heap)
        self._verificar_invariante_avl(manager.avl_index)

        # La cima sin extraer debe ser de prioridad 'alta'
        cima = manager.peek_max_priority_task()
        self.assertEqual(cima.priority, "alta")

        # Extraer todas y verificar orden estricto de prioridades: alta -> alta -> media -> baja -> baja
        prioridades_extraidas = []
        while not manager.heap.is_empty():
            tarea = manager.extract_max_priority_task()
            prioridades_extraidas.append(tarea.priority)
            self._verificar_invariante_heap(manager.heap)

        self.assertEqual(prioridades_extraidas, ["alta", "alta", "media", "baja", "baja"])

    # -------------------------------------------------------------------------
    # 2. PRUEBA DE ELIMINACIÓN Y SINCRONIZACIÓN (HEAP + AVL)
    # -------------------------------------------------------------------------
    def test_2_eliminacion_y_sincronizacion(self):
        """Extrae del montículo y elimina por ID verificando que ambas estructuras se mantengan íntegras."""
        manager = TaskManager()
        tareas = [
            (101, "Estudiar para el examen", "alta", "15/12/2026"),
            (102, "Comprar útiles escolares", "media", "18/12/2026"),
            (103, "Revisar correos electrónicos", "baja", "20/12/2026"),
            (104, "Preparar sustentación", "alta", "16/12/2026"),
            (105, "Ordenar escritorio", "media", "19/12/2026"),
        ]
        for t in tareas:
            manager.insert_task(*t)

        # 2a. Extraer la tarea más prioritaria (debe borrarse también del AVL)
        extraida = manager.extract_max_priority_task()
        self.assertEqual(extraida.priority, "alta")
        self.assertIsNone(manager.search_task(extraida.ID), "La tarea extraída no se eliminó del AVL")
        self.assertFalse(manager.heap.contains(extraida.ID), "La tarea extraída sigue en el Heap")
        self.assertEqual(manager.heap.size(), 4)
        self.assertEqual(manager.avl_index.size(), 4)
        self._verificar_invariante_heap(manager.heap)
        self._verificar_invariante_avl(manager.avl_index)

        # 2b. Eliminar una tarea intermedia por ID (ej. ID 102)
        eliminada = manager.delete_task(102)
        self.assertTrue(eliminada)
        self.assertIsNone(manager.search_task(102))
        self.assertFalse(manager.heap.contains(102))
        self.assertEqual(manager.heap.size(), 3)
        self.assertEqual(manager.avl_index.size(), 3)
        self._verificar_invariante_heap(manager.heap)
        self._verificar_invariante_avl(manager.avl_index)

        # 2c. Intentar eliminar un ID inexistente y vaciar el resto
        self.assertFalse(manager.delete_task(9999))
        while manager.extract_max_priority_task() is not None:
            pass
        self.assertIsNone(manager.extract_max_priority_task())
        self.assertEqual(manager.avl_index.size(), 0)

    # -------------------------------------------------------------------------
    # 3. PRUEBA DE INDEXACIÓN Y BÚSQUEDA EFICIENTE O(log n) (ÁRBOL AVL)
    # -------------------------------------------------------------------------
    def test_3_indexacion_y_busqueda_aleatoria(self):
        """Inserta 5,000 tareas aleatorias y comprueba búsquedas rápidas y precisas en el AVL."""
        manager = TaskManager()
        total_tareas = 5000
        ids = list(range(1, total_tareas + 1))
        random.seed(42)
        random.shuffle(ids)

        prioridades = ["baja", "media", "alta"]
        for tid in ids:
            manager.insert_task(tid, f"Tarea #{tid}", prioridades[tid % 3], "31/12/2026")

        self.assertEqual(manager.avl_index.size(), total_tareas)
        self._verificar_invariante_avl(manager.avl_index)

        # Buscar 500 IDs aleatorios y medir tiempo total
        muestra_ids = random.sample(ids, 500)
        inicio = time.perf_counter()
        for tid in muestra_ids:
            encontrada = manager.search_task(tid)
            self.assertIsNotNone(encontrada)
            self.assertEqual(encontrada.ID, tid)
            self.assertEqual(encontrada.description, f"Tarea #{tid}")
        duracion_ms = (time.perf_counter() - inicio) * 1000

        # Búsqueda de ID inexistente
        self.assertIsNone(manager.search_task(999999))

        # 500 búsquedas O(log n) en 5,000 nodos deben tomar apenas unos milisegundos (< 100 ms)
        self.assertLess(duracion_ms, 100.0, f"Búsqueda demasiado lenta: {duracion_ms:.2f} ms")
        print(f"\n[Info] 500 búsquedas en AVL de {total_tareas} nodos completadas en {duracion_ms:.3f} ms")

    # -------------------------------------------------------------------------
    # 4. PRUEBA DE EQUILIBRIO Y ROTACIONES (ÁRBOL AVL: LL, RR, LR, RL)
    # -------------------------------------------------------------------------
    def test_4_equilibrio_y_rotaciones_avl(self):
        """Inserta secuencias desbalanceadas (LL, RR, LR, RL y ascendente masiva) y verifica el reequilibrio."""
        # Caso RR (inserción ascendente: 10, 20, 30 -> raíz 20)
        avl_rr = AVLTree()
        for k in [10, 20, 30]:
            avl_rr.insert(k, Task(k, f"T{k}", "media", "10/10/2026"))
        self.assertEqual(avl_rr.root.task_id, 20)
        self.assertEqual(avl_rr.root.left.task_id, 10)
        self.assertEqual(avl_rr.root.right.task_id, 30)
        self._verificar_invariante_avl(avl_rr)

        # Caso LL (inserción descendente: 30, 20, 10 -> raíz 20)
        avl_ll = AVLTree()
        for k in [30, 20, 10]:
            avl_ll.insert(k, Task(k, f"T{k}", "media", "10/10/2026"))
        self.assertEqual(avl_ll.root.task_id, 20)
        self._verificar_invariante_avl(avl_ll)

        # Caso LR (30, 10, 20 -> raíz 20)
        avl_lr = AVLTree()
        for k in [30, 10, 20]:
            avl_lr.insert(k, Task(k, f"T{k}", "media", "10/10/2026"))
        self.assertEqual(avl_lr.root.task_id, 20)
        self._verificar_invariante_avl(avl_lr)

        # Caso RL (10, 30, 20 -> raíz 20)
        avl_rl = AVLTree()
        for k in [10, 30, 20]:
            avl_rl.insert(k, Task(k, f"T{k}", "media", "10/10/2026"))
        self.assertEqual(avl_rl.root.task_id, 20)
        self._verificar_invariante_avl(avl_rl)

        # Secuencia estrictamente creciente de 1 a 1023 (peor caso para un BST normal)
        # En un AVL equilibrado de 1023 nodos, la altura máxima teórica es <= 14 (ideal = 10)
        avl_masivo = AVLTree()
        for k in range(1, 1024):
            avl_masivo.insert(k, Task(k, f"T{k}", "alta", "10/10/2026"))
        self._verificar_invariante_avl(avl_masivo)
        self.assertLessEqual(avl_masivo.root.height, 14)

        # Eliminaciones en cadena que fuerzan reequilibrio al borrar
        for k in range(1, 500):
            self.assertTrue(avl_masivo.delete(k))
        self._verificar_invariante_avl(avl_masivo)

    # -------------------------------------------------------------------------
    # 5. PRUEBAS ADICIONALES DE ACTUALIZACIÓN Y VALIDACIONES
    # -------------------------------------------------------------------------
    def test_5_actualizacion_y_validaciones(self):
        """Verifica actualización de prioridad en caliente y validaciones de entrada."""
        manager = TaskManager()
        manager.insert_task(1, "Tarea baja", "baja", "10/12/2026")
        manager.insert_task(2, "Tarea media", "media", "10/12/2026")

        self.assertEqual(manager.peek_max_priority_task().ID, 2)

        # Subir tarea 1 a 'alta' debe moverla a la cima del heap
        manager.update_task(1, priority="alta")
        self.assertEqual(manager.peek_max_priority_task().ID, 1)
        self._verificar_invariante_heap(manager.heap)

        # ID duplicado y datos inválidos deben lanzar ValueError
        with self.assertRaises(ValueError):
            manager.insert_task(1, "Duplicada", "alta", "10/12/2026")
        with self.assertRaises(ValueError):
            manager.insert_task(3, "", "alta", "10/12/2026")
        with self.assertRaises(ValueError):
            manager.insert_task(3, "Mala fecha", "alta", "2026-12-10")


if __name__ == "__main__":
    unittest.main(verbosity=2)