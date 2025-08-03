# Imports
import os
# Renamed Imports
import tkinter as tk
# Imported from a package
from widgets.create_label import CreateLabel
from windows.utility_panel import UtilityPanel
from windows.property_editor import PropertyEditor


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.widgets = {'labels' : {}}
        self.bind('<Button-1>', self.on_click)
        # Create Utility Panel
        self.property_editor = PropertyEditor(self, self.base_dir, self.widgets)
        self.utility_pane = UtilityPanel(self, self.base_dir, self.widgets, self.property_editor)
        self.configure_gui()

    def configure_gui(self):
        """Base application configurations including sizing, appearance, application title, etc."""
        self.title("TK Builder")
        width = 800
        height = 600
        x_pos = (self.winfo_screenwidth() // 2) - (width // 2)
        y_pos = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x_pos}+{y_pos}")

    def on_click(self, event):
        print(f'user Clicked at {event.x=} {event.y=}')

if __name__ == "__main__":
    app = App()
    app.mainloop()