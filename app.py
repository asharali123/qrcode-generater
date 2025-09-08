import qrcode

email_id=input("your email = ")

#create a qrcode
email_qrcode=qrcode.make(email_id)

#sava the qrcode to image file
email_qrcode.save('email_qrcode.png')

#show the image qrcode