import tkinter as tk
from PIL import Image, ImageTk
import PIL.Image



# Global variable to store the image object
popup_image = None


def about():
    global popup_image

    # Path to the specific image file
    image_path = "./images/about.png"

    # Open the image file
    image = PIL.Image.open(image_path)

    # Get the dimensions of the image
    image_width, image_height = image.size

    # Create a popup window
    popup = tk.Toplevel()
    popup.title("Image Popup")
    popup.state("zoomed")

    # Set the dimensions of the popup window
    popup_width = min(image_width, 1900)  # Limit width to 600 pixels
    popup_height = min(image_height, 1060)  # Limit height to 400 pixels
    popup.geometry(f"{popup_width}x{popup_height}+200+200")  # Set the popup window size and position
    popup.grab_set()  # Grab focus to the popup window

    # Resize the image to fit within the dimensions of the popup window
    image = image.resize((popup_width, popup_height), Image.LANCZOS)

    # Convert the resized image to a Tkinter-compatible format
    popup_image = ImageTk.PhotoImage(image)

    # Display the image in the popup window
    img_label = tk.Label(popup, image=popup_image)
    img_label.pack()


#"./images/about.png"