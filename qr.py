import qrcode
import os

from employee import Cart

cart_instance = Cart()
total_value = cart_instance.total()

#upi = employee.Cart()


def generate_upi_qr(upi_id, amount, save_path="upi_qr.png"):
    # UPI QR code string format
    # Example: upi://pay?pa=dipanjanbanik45193p@oksbi&am=100
    upi_qr_string = f"upi://pay?pa={upi_id}&am={amount}"

    # Create a QR code object and add the data
    qr = qrcode.QRCode(
        version=1,  # Controls the size of the QR code
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,  # Size of each square in the QR code
        border=4,  # Border around the QR code
    )
    qr.add_data(upi_qr_string)  # Add the UPI string to the QR code
    qr.make(fit=True)  # Generate the QR code to fit the data

    # Generate the QR code image
    qr_image = qr.make_image(fill_color="black", back_color="white")

    # Save the QR code to the specified location
    qr_image.save(save_path)

    return save_path


# Example usage with the updated UPI ID and a custom save path
upi_id = "dipanjanbanik45193p@oksbi"  # Updated UPI ID
amount = ("Total: {}".format(total_value))
#amount = upi  # Example amount

# Let's save the QR code in a specific folder
save_folder = "qr_codes"  # Name of the folder to save QR codes
os.makedirs(save_folder, exist_ok=True)  # Create the folder if it doesn't exist

save_path = os.path.join(save_folder, "upi_qr.png")  # Full path to save the QR code
qr_image_path = generate_upi_qr(upi_id, amount, save_path)

print(f"QR code saved at: {qr_image_path}")
print("Total: {}".format(total_value))
