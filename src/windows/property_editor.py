import tkinter as tk


class PropertyEditor(tk.Toplevel):
    def __init__(self, parent, base_dir, widgets):
        super().__init__()
        self.parent = parent
        self.base_dir = base_dir
        self.widgets = widgets
        self.showing = False
        self.create_pane()

    def create_pane(self):
        self.title("Property Editor")
        width = 250
        height = 600
        x_pos = (self.parent.winfo_screenwidth() // 2) - (width // 2) + 550
        y_pos = (self.parent.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x_pos}+{y_pos}")
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.withdraw()

    def update_window(self, widget):
        if not self.showing:
            self.deiconify()
        print(widget)

    def on_close(self):
        self.withdraw()
