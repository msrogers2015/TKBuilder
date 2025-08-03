import tkinter as tk
from widgets.create_label import CreateLabel

class UtilityPanel(tk.Toplevel):
    def __init__(self, app, base_dir, widgets, property_editor):
        super().__init__()
        self.app = app
        self.base_dir = base_dir
        self.widgets = widgets
        self.property_editor = property_editor
        self.create_pane()

    def create_pane(self):
        self.title('Widget Panel')
        width = 250
        height = 600
        x_pos = (self.winfo_screenwidth() // 2) - (width // 2) - 550
        y_pos = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x_pos}+{y_pos}")
        # New Widgets
        label = tk.Label(self, text="Create Label", borderwidth=1, relief="groove", font=(None, '14'))
        label.bind('<Button-1>', lambda e: CreateLabel(self.base_dir, self.widgets, self.app, self.property_editor))
        label.pack(fill='x', padx=10, ipady=10)
        # Prevent closing
        self.protocol('WM_DELETE_WINDOW', self.on_close)

    def on_close(self):
        pass