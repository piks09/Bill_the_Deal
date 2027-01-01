import tkinter as tk
from tkinter import ttk

def open_image_popup():
    popup = tk.Toplevel(root)
    popup.title("Image Viewer")

    # Load image
    image_path = "C:/Users/Dipanjan/Desktop/Bill the Deal/Bill the Deal/images/about.png"
    image = tk.PhotoImage(file=image_path)

    # Create a Canvas widget to display the image
    canvas = tk.Canvas(popup, bg="white", width=1080, height=1920)  # Set initial canvas dimensions
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def center_image(event=None):
        # Get the dimensions of the canvas and the image
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()
        image_width = image.width()
        image_height = image.height()

        # Calculate the position to center the image
        x_offset = (canvas_width - image_width) / 2
        y_offset = (canvas_height - image_height) / 2

        # Update the position of the image
        canvas.coords(image_id, x_offset, max(0, y_offset))  # Adjust y_offset to avoid negative values

    # Add a scrollbar
    scrollbar = ttk.Scrollbar(popup, orient=tk.VERTICAL, command=canvas.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Configure the Canvas widget to use the scrollbar
    canvas.configure(yscrollcommand=scrollbar.set)

    # Add the image to the canvas
    image_id = canvas.create_image(0, 0, anchor="nw", image=image)

    # Update canvas scroll region
    canvas.config(scrollregion=canvas.bbox(tk.ALL))

    # Center the image whenever the canvas or window size changes
    canvas.bind("<Configure>", center_image)

    popup.mainloop()

# Create main window
root = tk.Tk()
root.title("Image Popup")

# Create button to open image popup
button = tk.Button(root, text="Open Image Popup", command=open_image_popup)
button.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()
