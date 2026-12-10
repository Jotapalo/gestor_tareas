import tkinter as tk
from View.TaskApp import TaskApp


def main():
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()