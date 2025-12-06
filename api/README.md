# Medical Image Encryption - Backend API

Flask-based backend for medical image encryption using chaotic cryptography.

## 🏗️ Architecture

### Modules

#### `encryption/chaotic.py`
- **Logistic Map Generator**: Implements x(n+1) = r × x(n) × (1 - x(n))
- **Permutation Index Generator**: Creates shuffling indices from chaotic sequences
- **Parameter Validation**: Ensures seed, r, and key meet requirements

#### `encryption/shuffle.py`
- **Row Shuffling**: Permutes image rows using chaotic indices
- **Column Shuffling**: Permutes image columns using chaotic indices
- **Unshuffling**: Reverses permutations for decryption

#### `encryption/diffusion.py`
- **XOR Diffusion**: Applies XOR operation with chaotic sequence and key
- **Reverse Diffusion**: Reverses XOR (self-inverse operation)

#### `encryption/encryptor.py`
- **Main Encryption Pipeline**: Orchestrates the complete encryption process
- **Image Loading**: Handles various image formats
- **Metadata Generation**: Returns encryption parameters and results

#### `encryption/decryptor.py`
- **Main Decryption Pipeline**: Reverses the encryption process
- **Parameter Matching**: Ensures same parameters are used
- **Image Recovery**: Reconstructs original image

### API Endpoints

#### `GET /api/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "Medical Image Encryption API"
}
```

#### `POST /api/encrypt`
Encrypt an uploaded image.

**Request (multipart/form-data):**
- `image`: Image file (PNG, JPG, JPEG)
- `seed`: Float (0 < seed < 1)
- `r`: Float (3.5 ≤ r ≤ 4.0)
- `key`: String (min 4 characters)

**Response:**
```json
{
  "success": true,
  "encrypted_filename": "encrypted_abc123.png",
  "metadata": {
    "dimensions": [512, 512, 3],
    "seed": 0.5,
    "r": 3.9
  },
  "message": "Image encrypted successfully"
}
```

#### `POST /api/decrypt`
Decrypt an encrypted image.

**Request (multipart/form-data):**
- `image`: Encrypted image file
- `seed`: Same as encryption
- `r`: Same as encryption
- `key`: Same as encryption

**Response:**
```json
{
  "success": true,
  "decrypted_filename": "decrypted_abc123.png",
  "metadata": {
    "dimensions": [512, 512, 3]
  },
  "message": "Image decrypted successfully"
}
```

#### `GET /api/download/<folder>/<filename>`
Download a processed image.

**Parameters:**
- `folder`: "encrypted" or "decrypted"
- `filename`: Name of the file

#### `GET /api/preview/<folder>/<filename>`
Preview a processed image in browser.

**Parameters:**
- `folder`: "encrypted" or "decrypted"
- `filename`: Name of the file

## 🚀 Setup

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Development Server

```bash
python app.py
```

Server starts on `http://localhost:5000`

### Run Tests

```bash
python test_encryption.py
```

## 📊 Performance Characteristics

- **Time Complexity**: O(n) where n = number of pixels
- **Space Complexity**: O(n) for storing image arrays
- **Typical Processing Time**:
  - 256x256 image: ~0.2 seconds
  - 512x512 image: ~0.5 seconds
  - 1024x1024 image: ~2 seconds

## 🔐 Security Notes

1. **Chaotic Sensitivity**: Small changes in seed or r produce completely different encryption
2. **Key Security**: XOR key should be kept secret and secure
3. **Parameter Storage**: Store seed, r, and key securely for decryption
4. **File Cleanup**: Temporary files are automatically cleaned up
5. **CORS**: Configured for development; adjust for production

## 🛠️ Configuration

### File Size Limits
```python
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB
```

### Allowed Extensions
```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
```

### Folder Structure
- `uploads/` - Temporary storage for uploaded files
- `encrypted/` - Encrypted image storage
- `decrypted/` - Decrypted image storage

## 🧪 Testing

The test suite includes:

1. **Chaotic Sequence Tests**: Validates logistic map generation
2. **Parameter Validation Tests**: Ensures input validation works
3. **Shuffle Tests**: Verifies reversibility of shuffling
4. **XOR Diffusion Tests**: Confirms XOR operations are reversible
5. **Full Pipeline Tests**: End-to-end encryption/decryption
6. **Sensitivity Tests**: Confirms different parameters produce different results

Run with:
```bash
python test_encryption.py
```

Expected output:
```
============================================================
Running Medical Image Encryption Tests
============================================================

Testing chaotic sequence generation...
✓ Chaotic sequence generation passed
Testing parameter validation...
✓ Parameter validation passed
Testing shuffle operations...
✓ Shuffle operations passed
Testing XOR diffusion...
✓ XOR diffusion passed
Testing full encryption/decryption pipeline...
✓ Full encryption/decryption pipeline passed
Testing parameter sensitivity...
✓ Parameter sensitivity passed

============================================================
✓ ALL TESTS PASSED
============================================================
```

## 📝 Error Handling

The API returns appropriate HTTP status codes:

- `200`: Success
- `400`: Bad request (invalid parameters, missing files)
- `404`: File not found
- `500`: Server error (encryption/decryption failure)

Error response format:
```json
{
  "error": "Description of the error"
}
```

## 🔄 Future Enhancements

Potential improvements:
- Add support for DICOM medical image format
- Implement batch processing
- Add encryption strength metrics
- Support for 16-bit medical images
- Database storage for metadata
- User authentication and authorization
- Encryption history tracking

## 📚 References

- Logistic Map: https://en.wikipedia.org/wiki/Logistic_map
- Chaotic Cryptography: Various academic papers on chaos-based encryption
- Medical Image Security: HIPAA compliance guidelines