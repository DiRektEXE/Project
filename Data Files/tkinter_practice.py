# Tkinter Practice

import tkinter as tk

# Create the main application window
root = tk.Tk()

# Set window title
root.title("Main Window")

# Set window size
root.geometry("800x600")

label = tk.Label(root, text = "SDIYBT!")
label.place(x = 150, y = 100)

button = tk.Button(root, text = "Click Me", command = lambda: label.config(text = "Button Clicked!"))
button.place(x = 150, y = 150)

# Start the GUI event loop
root.mainloop()