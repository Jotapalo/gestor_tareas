from datetime import datetime


class Task:
    _priority_items = ["baja", "media", "alta"]

    def __init__(self, ID: int, description: str, priority: str, expire_date: str):
        if not description or not description.strip():
            raise ValueError("La descripción de la tarea no puede estar vacía.")

        normalized_priority = priority.strip().lower()
        if normalized_priority not in self._priority_items:
            raise ValueError(f"Prioridad inválida: '{priority}'. Debe ser baja, media o alta.")

        try:
            datetime.strptime(expire_date.strip(), "%d/%m/%Y")
        except ValueError:
            raise ValueError(f"Fecha inválida: '{expire_date}'. Usa el formato dd/mm/yyyy.")

        self.ID = int(ID)
        self.description = description.strip()
        self.priority = normalized_priority
        self.expire_date = expire_date.strip()

    def __str__(self):
        return f"ID: {self.ID} | {self.description} | Prioridad: {self.priority} | Vence: {self.expire_date}"