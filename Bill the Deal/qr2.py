from employee import bill_window

# Create an instance of the Bill_Window class
bill_window_instance = bill_window()

# Call the total_bill method to calculate qr_total
bill_window_instance.total_bill()

# Now you can use bill_window_instance.qr_total directly
print("QR Total value:", bill_window_instance.qr_total)
