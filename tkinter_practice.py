# Tkinter Practice

import tkinter as tk

# Create the main application window
root = tk.Tk()

# Set window title
root.title("Main Window")

# Set window size
root.geometry("400x300")

label = tk.Label(root, text = "SDIYBT!", command = lambda: label.config(text="Button clicked!"))
label.place(x = 150, y = 100)

# Start the GUI event loop
root.mainloop()