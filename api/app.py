"""
Flask Backend API for Medical Image Encryption System
"""

import os
import uuid
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
from encryption.encryptor import encrypt_image
from encryption.decryptor import decrypt_image

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ENCRYPTED_FOLDER = 'encrypted'
DECRYPTED_FOLDER = 'decrypted'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

# Create necessary directories
for folder in [UPLOAD_FOLDER, ENCRYPTED_FOLDER, DECRYPTED_FOLDER]:
    os.makedirs(folder, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['ENCRYPTED_FOLDER'] = ENCRYPTED_FOLDER
app.config['DECRYPTED_FOLDER'] = DECRYPTED_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def generate_unique_filename(original_filename):
    """Generate a unique filename to avoid collisions."""
    ext = original_filename.rsplit('.', 1)[1].lower()
    unique_id = str(uuid.uuid4())
    return f"{unique_id}.{ext}"


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'Medical Image Encryption API'
    })


@app.route('/api/encrypt', methods=['POST'])
def encrypt():
    """
    Encrypt an uploaded image.
    
    Expected form data:
    - image: Image file
    - seed: Float (0 < seed < 1)
    - r: Float (3.5 <= r <= 4.0)
    - key: String (encryption key)
    
    Returns:
    - JSON with encrypted image filename and metadata
    """
    try:
        # Validate request
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG'}), 400
        
        # Get encryption parameters
        try:
            seed = float(request.form.get('seed', 0.5))
            r = float(request.form.get('r', 3.9))
            key = request.form.get('key', '')
        except ValueError:
            return jsonify({'error': 'Invalid parameter format'}), 400
        
        if not key:
            return jsonify({'error': 'Encryption key is required'}), 400
        
        # Save uploaded file
        original_filename = secure_filename(file.filename)
        unique_filename = generate_unique_filename(original_filename)
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(upload_path)
        
        # Generate encrypted filename
        encrypted_filename = f"encrypted_{unique_filename}"
        encrypted_path = os.path.join(app.config['ENCRYPTED_FOLDER'], encrypted_filename)
        
        # Perform encryption
        metadata = encrypt_image(upload_path, seed, r, key, encrypted_path)
        
        # Clean up uploaded file
        os.remove(upload_path)
        
        return jsonify({
            'success': True,
            'encrypted_filename': encrypted_filename,
            'metadata': {
                'dimensions': metadata['original_dimensions'],
                'seed': seed,
                'r': r
            },
            'message': 'Image encrypted successfully'
        })
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Encryption failed: {str(e)}'}), 500


@app.route('/api/decrypt', methods=['POST'])
def decrypt():
    """
    Decrypt an encrypted image.
    
    Expected form data:
    - image: Encrypted image file
    - seed: Float (same as encryption)
    - r: Float (same as encryption)
    - key: String (same as encryption)
    
    Returns:
    - JSON with decrypted image filename and metadata
    """
    try:
        # Validate request
        if 'image' not in request.files:
            return jsonify({'error': 'No encrypted image file provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG'}), 400
        
        # Get decryption parameters
        try:
            seed = float(request.form.get('seed', 0.5))
            r = float(request.form.get('r', 3.9))
            key = request.form.get('key', '')
        except ValueError:
            return jsonify({'error': 'Invalid parameter format'}), 400
        
        if not key:
            return jsonify({'error': 'Decryption key is required'}), 400
        
        # Save encrypted file temporarily
        encrypted_filename = secure_filename(file.filename)
        unique_filename = generate_unique_filename(encrypted_filename)
        temp_encrypted_path = os.path.join(app.config['ENCRYPTED_FOLDER'], unique_filename)
        file.save(temp_encrypted_path)
        
        # Generate decrypted filename
        decrypted_filename = f"decrypted_{unique_filename}"
        decrypted_path = os.path.join(app.config['DECRYPTED_FOLDER'], decrypted_filename)
        
        # Perform decryption
        metadata = decrypt_image(temp_encrypted_path, seed, r, key, decrypted_path)
        
        # Clean up temporary encrypted file
        os.remove(temp_encrypted_path)
        
        return jsonify({
            'success': True,
            'decrypted_filename': decrypted_filename,
            'metadata': {
                'dimensions': metadata['decrypted_dimensions']
            },
            'message': 'Image decrypted successfully'
        })
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Decryption failed: {str(e)}'}), 500


@app.route('/api/download/<folder>/<filename>', methods=['GET'])
def download_file(folder, filename):
    """
    Download a processed image file.
    
    Args:
        folder: 'encrypted' or 'decrypted'
        filename: Name of the file to download
    """
    try:
        if folder not in ['encrypted', 'decrypted']:
            return jsonify({'error': 'Invalid folder'}), 400
        
        folder_path = app.config['ENCRYPTED_FOLDER'] if folder == 'encrypted' else app.config['DECRYPTED_FOLDER']
        file_path = os.path.join(folder_path, secure_filename(filename))
        
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(file_path, as_attachment=True)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/preview/<folder>/<filename>', methods=['GET'])
def preview_file(folder, filename):
    """
    Preview a processed image file.
    
    Args:
        folder: 'encrypted' or 'decrypted'
        filename: Name of the file to preview
    """
    try:
        if folder not in ['encrypted', 'decrypted']:
            return jsonify({'error': 'Invalid folder'}), 400
        
        folder_path = app.config['ENCRYPTED_FOLDER'] if folder == 'encrypted' else app.config['DECRYPTED_FOLDER']
        file_path = os.path.join(folder_path, secure_filename(filename))
        
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(file_path, mimetype='image/jpeg')
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)