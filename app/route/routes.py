from flask import Blueprint, render_template
from app import form  # Import your form class from the app package
import qrcode        # Import qrcode library to generate QR codes
from io import BytesIO  # Import BytesIO to handle in-memory byte streams
import base64        # Import base64 to encode image bytes into text format

# Create a Blueprint named 'main_bp' for grouping related routes
main_bp = Blueprint("main_bp", __name__)

# Define route '/' which accepts both GET and POST requests
@main_bp.route("/", methods=['GET', 'POST'])
def home():
    # Instantiate the form object to handle user input and validation
    data_from = form.DataFrom()  # Note: 'DataFrom' might be a typo for 'DataForm'

    # Create an in-memory bytes buffer to temporarily hold the QR code image
    img_buffer = BytesIO()

    # Initialize variable to hold the base64 string of the QR image; default is None
    qr_code_image = None

    # Check if form is submitted and the input data is valid
    if data_from.validate_on_submit():
        # Extract the text input from the form field named 'text'
        text = data_from.text.data

        # Create a new QR code instance with specified configurations
        qr = qrcode.QRCode(
            version=1,  # Size of the QR code; 1 is the smallest
            error_correction=qrcode.constants.ERROR_CORRECT_L,  # Low error correction level
            box_size=10,  # Size of each QR box in pixels
            border=4      # Width of the border (minimum is 4 for scanners)
        )

        # Add the input text data to the QR code object
        qr.add_data(text)

        # Generate the QR code matrix fitting the data size
        qr.make(fit=True)

        # Create a PIL image of the QR code with black on white colors
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image into the in-memory byte buffer as a PNG
        img.save(img_buffer, "PNG")

        # Move the buffer cursor to the beginning to prepare for reading
        img_buffer.seek(0)

        # Read image data from buffer and encode it into base64 string for embedding
        img_base64 = base64.b64encode(img_buffer.read()).decode('utf-8')

        # Format the base64 string as a data URI to embed directly in HTML <img> tag
        qr_code_image = f"data:image/png;base64,{img_base64}"
        
    # Render the HTML template 'a.html', passing the form and the QR image data URI
    return render_template("a.html", form=data_from, image=qr_code_image)
