import tkinter as tk
from tkinter import ttk, messagebox
from Model.TaskManager import TaskManager


class TaskApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gestor de Tareas - Cola de Prioridad (Heap) y Árbol AVL")
        self.root.geometry("860x580")
        self.root.resizable(False, False)

        # Instancia del backend
        self.manager = TaskManager()

        # Estilos básicos
        style = ttk.Style()
        style.theme_use("clam")

        self._build_ui()
        self._load_sample_tasks()
        self.refresh_table()

    def _build_ui(self):
        # --- 1. PANEL SUPERIOR: Formulario de tarea ---
        form_frame = ttk.LabelFrame(self.root, text="Datos de la Tarea", padding=12)
        form_frame.pack(fill="x", padx=15, pady=(10, 6))

        ttk.Label(form_frame, text="ID (Número):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.entry_id = ttk.Entry(form_frame, width=15)
        self.entry_id.grid(row=0, column=1, sticky="w", padx=5, pady=5)

        ttk.Label(form_frame, text="Prioridad:").grid(row=0, column=2, sticky="w", padx=5, pady=5)
        self.combo_priority = ttk.Combobox(
            form_frame, values=["alta", "media", "baja"], state="readonly", width=15
        )
        self.combo_priority.current(0)
        self.combo_priority.grid(row=0, column=3, sticky="w", padx=5, pady=5)

        ttk.Label(form_frame, text="Vencimiento (dd/mm/yyyy):").grid(row=0, column=4, sticky="w", padx=5, pady=5)
        self.entry_date = ttk.Entry(form_frame, width=16)
        self.entry_date.grid(row=0, column=5, sticky="w", padx=5, pady=5)

        ttk.Label(form_frame, text="Descripción:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.entry_desc = ttk.Entry(form_frame, width=76)
        self.entry_desc.grid(row=1, column=1, columnspan=5, sticky="we", padx=5, pady=5)

        # Botones del formulario (Crear, Actualizar, Limpiar)
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=6, pady=(8, 0))

        ttk.Button(btn_frame, text="Agregar Tarea", command=self.add_task).pack(side="left", padx=6)
        ttk.Button(btn_frame, text="Actualizar Seleccionada", command=self.update_task).pack(side="left", padx=6)
        ttk.Button(btn_frame, text="Limpiar Campos", command=self.clear_fields).pack(side="left", padx=6)

        # --- 2. PANEL DE BÚSQUEDA (Árbol AVL) Y ORDENAMIENTO ---
        control_frame = ttk.Frame(self.root)
        control_frame.pack(fill="x", padx=15, pady=6)

        # Búsqueda por ID usando AVL
        ttk.Label(control_frame, text="Buscar por ID (AVL):").pack(side="left", padx=(0, 5))
        self.entry_search = ttk.Entry(control_frame, width=12)
        self.entry_search.pack(side="left", padx=(0, 5))
        ttk.Button(control_frame, text="Buscar", command=self.search_task).pack(side="left", padx=(0, 20))

        # Selector de vista (Heap vs AVL)
        ttk.Label(control_frame, text="Ordenar tabla por:").pack(side="left", padx=(10, 6))
        self.view_mode = tk.StringVar(value="priority")
        ttk.Radiobutton(
            control_frame, text="Prioridad (Max-Heap)", variable=self.view_mode,
            value="priority", command=self.refresh_table
        ).pack(side="left", padx=5)
        ttk.Radiobutton(
            control_frame, text="ID Ordenado (Árbol AVL)", variable=self.view_mode,
            value="avl", command=self.refresh_table
        ).pack(side="left", padx=5)

        # --- 3. PANEL CENTRAL: Tabla de tareas (Treeview) ---
        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=15, pady=6)

        columns = ("id", "description", "priority", "expire_date")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=11, selectmode="browse")

        self.tree.heading("id", text="ID")
        self.tree.heading("description", text="Descripción")
        self.tree.heading("priority", text="Prioridad")
        self.tree.heading("expire_date", text="Fecha de Vencimiento")

        self.tree.column("id", width=80, anchor="center")
        self.tree.column("description", width=430, anchor="w")
        self.tree.column("priority", width=120, anchor="center")
        self.tree.column("expire_date", width=170, anchor="center")

        # Evento al seleccionar una fila de la tabla
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # --- 4. PANEL INFERIOR: Acciones de extracción y eliminación ---
        action_frame = ttk.Frame(self.root)
        action_frame.pack(fill="x", padx=15, pady=(6, 12))

        ttk.Button(
            action_frame,
            text="Completar Tarea Más Prioritaria (Extraer del Heap)",
            command=self.complete_highest_priority
        ).pack(side="left", padx=(0, 10))

        ttk.Button(
            action_frame,
            text="Eliminar Tarea Seleccionada",
            command=self.delete_selected_task
        ).pack(side="right")

    def _load_sample_tasks(self):
        """Carga las 3 tareas de ejemplo del enunciado."""
        self.manager.insert_task(101, "Estudiar para el examen", "alta", "15/12/2026")
        self.manager.insert_task(102, "Comprar útiles escolares", "media", "20/12/2026")
        self.manager.insert_task(103, "Revisar correos electrónicos", "baja", "10/12/2026")

    def on_row_select(self, event):
        """Carga los datos de la fila seleccionada en el formulario."""
        selected = self.tree.selection()
        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        self.entry_id.delete(0, tk.END)
        self.entry_id.insert(0, values[0])

        self.entry_desc.delete(0, tk.END)
        self.entry_desc.insert(0, values[1])

        self.combo_priority.set(values[2].lower())

        self.entry_date.delete(0, tk.END)
        self.entry_date.insert(0, values[3])

    def add_task(self):
        try:
            raw_id = self.entry_id.get().strip()
            if not raw_id:
                raise ValueError("Debes ingresar un ID numérico.")
            task_id = int(raw_id)
            desc = self.entry_desc.get()
            prio = self.combo_priority.get()
            date = self.entry_date.get()

            self.manager.insert_task(task_id, desc, prio, date)
            self.refresh_table()
            self.clear_fields()
            messagebox.showinfo("Éxito", f"Tarea {task_id} agregada al Heap y al Árbol AVL.")
        except ValueError as e:
            messagebox.showerror("Error de validación", str(e))

    def update_task(self):
        try:
            raw_id = self.entry_id.get().strip()
            if not raw_id:
                raise ValueError("Selecciona una tarea de la tabla o escribe su ID para actualizar.")
            task_id = int(raw_id)
            desc = self.entry_desc.get()
            prio = self.combo_priority.get()
            date = self.entry_date.get()

            self.manager.update_task(task_id, description=desc, priority=prio, expire_date=date)
            self.refresh_table()
            self.clear_fields()
            messagebox.showinfo("Actualizada", f"Tarea {task_id} actualizada correctamente.")
        except ValueError as e:
            messagebox.showerror("Error al actualizar", str(e))

    def search_task(self):
        raw_id = self.entry_search.get().strip()
        if not raw_id:
            messagebox.showwarning("Búsqueda", "Ingresa un ID numérico para buscar en el Árbol AVL.")
            return

        try:
            task_id = int(raw_id)
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser un número entero.")
            return

        task = self.manager.search_task(task_id)
        if task is None:
            messagebox.showinfo("Sin resultados", f"No se encontró ninguna tarea con el ID {task_id} en el Árbol AVL.")
            return

        # Seleccionar y enfocar la fila en la tabla
        for item in self.tree.get_children():
            row_values = self.tree.item(item, "values")
            if int(row_values[0]) == task.ID:
                self.tree.selection_set(item)
                self.tree.focus(item)
                self.tree.see(item)
                break

        messagebox.showinfo(
            "Tarea Encontrada (Árbol AVL)",
            f"ID: {task.ID}\nDescripción: {task.description}\nPrioridad: {task.priority.upper()}\nVencimiento: {task.expire_date}"
        )

    def complete_highest_priority(self):
        task = self.manager.extract_max_priority_task()
        if task is None:
            messagebox.showinfo("Cola vacía", "No hay tareas pendientes en el montículo.")
            return

        self.refresh_table()
        self.clear_fields()
        messagebox.showinfo(
            "Tarea Completada (Extraída del Max-Heap)",
            f"Se completó y eliminó la tarea más prioritaria:\n\n"
            f"ID: {task.ID} - {task.description}\nPrioridad: {task.priority.upper()}"
        )

    def delete_selected_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selección requerida", "Haz clic sobre una tarea de la tabla para eliminarla.")
            return

        values = self.tree.item(selected[0], "values")
        task_id = int(values[0])

        confirm = messagebox.askyesno("Confirmar eliminación", f"¿Eliminar la tarea {task_id} ('{values[1]}')?")
        if confirm:
            self.manager.delete_task(task_id)
            self.refresh_table()
            self.clear_fields()

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        if self.view_mode.get() == "priority":
            tasks = self.manager.list_by_priority()
        else:
            tasks = self.manager.list_all_tasks()

        for task in tasks:
            self.tree.insert("", "end", values=(task.ID, task.description, task.priority.upper(), task.expire_date))

    def clear_fields(self):
        self.entry_id.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)
        self.entry_date.delete(0, tk.END)
        self.combo_priority.current(0)
        for item in self.tree.selection():
            self.tree.selection_remove(item)