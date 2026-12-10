class Task:

    _priority_items = ["baja", "media", "alta"]

    def __init__(self, ID:str, description:str, priority:str, expire_date:str):
        self.ID = ID # unique ID per task
        self.description = description
        self.priority = priority # only values of _priority_items
        self.expire_date = expire_date # in format: dd/mm/yyyy

    def __str__(self):
        return f"{self.ID=}; {self.description=}; {self.priority=}; {self.expire_date=}"