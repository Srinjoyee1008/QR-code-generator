import qrcode

website_link = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'

# Generate and save the QR code image in one step
img = qrcode.make(website_link)
img.save('youtube_qr_make.png')

print("QR code 'youtube_qr_make.png' has been generated.")
