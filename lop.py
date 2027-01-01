import tkinter as tk
from tkinter import ttk

def open_image_popup():
    popup = tk.Toplevel(root)
    popup.title("Image Viewer")

    # Create a Canvas widget
    canvas = tk.Canvas(popup)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # Add a scrollbar
    scrollbar = ttk.Scrollbar(popup, orient=tk.VERTICAL, command=canvas.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Configure the canvas to use the scrollbar
    canvas.configure(yscrollcommand=scrollbar.set)

    # Load image
    image_path = f"C:/Users/Dipanjan/Desktop/Bill the Deal/Bill the Deal/images/about.png"  # Replace "your_image_path.jpg" with the path to your image
    image = tk.PhotoImage(file=image_path)

    # Add image to canvas
    canvas.create_image(0, 0, anchor="nw", image=image)

    # Update canvas scroll region
    canvas.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

    popup.mainloop()

# Create main window
root = tk.Tk()
root.title("Image Popup")

# Create button to open image popup
button = tk.Button(root, text="Open Image Popup", command=open_image_popup)
button.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()
