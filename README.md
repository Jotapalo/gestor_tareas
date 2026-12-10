# Gestor de Tareas con Cola de Prioridad y Árbol AVL

**Curso:** Análisis y Diseño de Algoritmos  
**Grupo:** 80  

## Autores

| Nombre Completo | Código |
| :--- | :--- |
| Benjamín Lopera Ochoa | 2515144 |
| Juan Pablo Lozano | 2521505 |
| Sebastian Martinez Cabrera | 2519817 |

## Descripción del Proyecto

Aplicación de escritorio en Python para la gestión de tareas (CRUD) implementada bajo el patrón **Modelo-Vista-Controlador (MVC)**, combinando dos estructuras de datos fundamentales:

* **Montículo Binario (`Max-Heap`):** Gestiona la cola de prioridad (`alta`, `media`, `baja`) permitiendo consultar y extraer la tarea más urgente en tiempo $O(\log n)$.
* **Árbol AVL:** Indexa las tareas por su identificador numérico (`ID`), garantizando búsquedas rápidas en tiempo $O(\log n)$ y recorridos ordenados *in-order*.
* **Interfaz Gráfica (`Tkinter` + `ttk`):** Permite crear, buscar por ID, actualizar, eliminar y completar tareas prioritarias alternando dinámicamente entre el orden del Heap y el del Árbol AVL.

## Estructura del Proyecto

```text
gestor_tareas/
├── Model/
│   ├── Task.py               # Entidad Tarea y validaciones de entrada
│   ├── BinaryHeap.py         # Implementación de Max-Heap por prioridad
│   ├── AVLTree.py            # Implementación de Árbol AVL autoequilibrado por ID
│   └── TaskManager.py        # Coordinación sincronizada entre Heap y AVL
├── View/
│   └── TaskApp.py            # Interfaz gráfica de usuario con Tkinter
├── main.py                   # Punto de entrada de la aplicación
├── test_gestor_tareas.py     # Suite de pruebas unitarias (Heap, AVL y TaskManager)
├── .gitignore                # Archivos excluidos del control de versiones
└── README.md                 # Documentación del proyecto
```

## Requisitos

* **Python 3.10 o superior** (incluye la librería estándar `tkinter`, por lo que no requiere instalar paquetes externos con `pip`).

## Cómo Ejecutar el Programa

1. **Clonar el repositorio y entrar a la carpeta del proyecto:**
```bash
git clone https://github.com/Jotapalo/gestor_tareas.git
cd gestor_tareas

```


2. **(Opcional) Crear y activar un entorno virtual:**
* En Windows (PowerShell / CMD):
```bash
python -m venv gt_venv
gt_venv\Scripts\activate

```


* En Linux / macOS:
```bash
python3 -m venv gt_venv
source gt_venv/bin/activate

```




3. **Ejecutar la aplicación gráfica:**
```bash
python main.py

```
4. **Ejecución de las pruebas:**
```bash
python -m unittest test_gestor_tareas.py -v

```


5. **Desactivar el entorno virtual al finalizar (si fue activado):**
```bash
deactivate

```
