import qrcode

# UPI id as a input
upi_id = input("Enter Your UPI ID : ")


# format

# upi://pay?pa=UPI_ID&apn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

#  Defining the payment URL based on the UPI ID and The payment app
# you can modifiy these URLs based on the payment apps you want to support

phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#  Create QR codes for each payment app

phonepe_QR = qrcode.make(phonepe_url)
paytm_QR = qrcode.make(paytm_url)
google_pay_QR = qrcode.make(google_pay_url)


# Save the QR Code to image file (optional)

phonepe_QR.save('phonepe_QR.png')
paytm_QR.save('paytm_QR.png')
google_pay_QR.save('google_pay_QR.png')

# Display the QR codes (you may need to install PIL/Pillow Library)

phonepe_QR.show()
paytm_QR.show()
google_pay_QR.show()
