# Imports
import json
import os
# Renamed Imports
import tkinter as tk

class CreateLabel:
    def __init__(self, base_dir, widget_list, parent, property_editor):
        self.base_dir = base_dir
        self.widget_list = widget_list
        self.parent = parent
        self.property_editor = property_editor
        self.set_parameters()

    def set_parameters(self):
        json_path = os.path.join(self.base_dir, "widgets", "layout.json")
        parameters = {}
        with open(json_path, 'r') as file:
            json_data = json.load(file)
            parameters = json_data['label']
        self.generate_label(parameters)

    def generate_label(self, parameters):
        label_number = len(self.widget_list['labels'])
        label = tk.Label(self.parent, text=f'{parameters['text']['value']}{label_number}')
        label.place(x=parameters['x']['value'], y=parameters['y']['value'])
        label.bind('<Button-1>', lambda e: self.property_editor.update_window(label))
        self.widget_list['labels'][f'label{label_number}'] = label
        print(self.widget_list)
        # print __attr__ or __dir__ for more information

    def click_label(self, label):
        data_window = tk.Toplevel()
        data_window.geometry('200x600')
        data_window.title('Edit Label')
        width = 250
        height = 600
        x_pos = (self.parent.winfo_screenwidth() // 2) - (width // 2) + 550
        y_pos = (self.parent.winfo_screenheight() // 2) - (height // 2)
        data_window.geometry(f"{width}x{height}+{x_pos}+{y_pos}")
        # Update text
        text = tk.Label(data_window, text='Label Text')
        text.pack(fill='x')
        text_value = tk.Entry(data_window)
        text_value.insert(0, label['text'])
        text_value.pack(fill='x')
        # Update X location
        x = tk.Label(data_window, text='X Position')
        x.pack(fill='x')
        x_value = tk.Entry(data_window)
        x_value.insert(0, label.winfo_x())
        x_value.pack(fill='x')
        # Update Y location
        y = tk.Label(data_window, text='Y Position')
        y.pack(fill='x')
        y_value = tk.Entry(data_window)
        y_value.insert(0, label.winfo_y())
        y_value.pack(fill='x')
        # Update button
        btn = tk.Button(data_window, text='Update Label', command=lambda: self.update_label(label, text_value, x_value, y_value))
        btn.pack(fill='x', padx=20, ipady=10)
        print(label.keys())

    def update_label(self, label, text_value, x_value, y_value):
        label.configure(text=text_value.get())
        label.place(x=x_value.get(), y=y_value.get())




