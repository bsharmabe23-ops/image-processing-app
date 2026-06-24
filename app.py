from flask import Flask, request, render_template, send_file
import cv2
import numpy as np
import os

# Create Flask app
# Think of this as starting your website
app = Flask(__name__)

# Folder to save uploaded and processed images
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# This is the HOME page
# When someone opens your website, they see this
@app.route('/')
def home():
    return render_template('index.html')

# This runs when user uploads an image and clicks process
@app.route('/process', methods=['POST'])
def process_image():
    # Get the uploaded image file
    file = request.files['image']
    
    # Get which filter the user selected
    filter_type = request.form['filter']
    
    # Save the uploaded image to uploads folder
    input_path = os.path.join(UPLOAD_FOLDER, 'input.jpg')
    file.save(input_path)
    
    # Read the image using OpenCV
    # OpenCV reads image as numbers (pixels)
    img = cv2.imread(input_path)
    
    # Apply the filter based on user's choice
    if filter_type == 'grayscale':
        # Convert color image to black & white
        processed = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
    elif filter_type == 'blur':
        # Make image blurry (15,15 = how much blur)
        processed = cv2.GaussianBlur(img, (15, 15), 0)
        
    elif filter_type == 'edge':
        # Detect edges in the image
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        processed = cv2.Canny(gray, 100, 200)
        
    elif filter_type == 'sharpen':
        # Make image sharper and clearer
        kernel = np.array([[0, -1, 0],
                          [-1, 5, -1],
                          [0, -1, 0]])
        processed = cv2.filter2D(img, -1, kernel)
    
    # Save the processed image
    output_path = os.path.join(UPLOAD_FOLDER, 'output.jpg')
    cv2.imwrite(output_path, processed)
    
    # Send the processed image back to user
    return send_file(output_path, mimetype='image/jpeg')

# Start the app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)