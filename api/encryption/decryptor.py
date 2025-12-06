"""
Main Decryption Pipeline
Reverses the encryption process
"""

import numpy as np
from PIL import Image
from .chaotic import generate_chaotic_sequence, validate_parameters
from .shuffle import unshuffle_rows, unshuffle_columns
from .diffusion import xor_reverse_diffusion


def decrypt_image(encrypted_image_path: str, seed: float, r: float, key: str, output_path: str) -> dict:
    """
    Decrypt an image by reversing the encryption pipeline.
    
    Pipeline (reverse order):
    1. Load encrypted image
    2. Generate same chaotic sequence
    3. Reverse XOR diffusion
    4. Unshuffle columns
    5. Unshuffle rows
    6. Save decrypted image
    
    Args:
        encrypted_image_path (str): Path to encrypted image
        seed (float): Same seed used for encryption
        r (float): Same chaos parameter used for encryption
        key (str): Same encryption key
        output_path (str): Path to save decrypted image
    
    Returns:
        dict: Decryption metadata
    """
    # Validate parameters
    is_valid, error_msg = validate_parameters(seed, r, key)
    if not is_valid:
        raise ValueError(error_msg)
    
    # Load encrypted image
    encrypted_image = Image.open(encrypted_image_path)
    
    # Convert to RGB if necessary
    if encrypted_image.mode != 'RGB':
        encrypted_image = encrypted_image.convert('RGB')
    
    # Convert to numpy array
    encrypted_array = np.array(encrypted_image)
    height, width, channels = encrypted_array.shape
    
    # Calculate required sequence length
    sequence_length = max(height, width, height * width * channels)
    
    # Generate the same chaotic sequence
    chaotic_sequence = generate_chaotic_sequence(seed, r, sequence_length)
    
    # Step 1: Reverse XOR diffusion
    decrypted = xor_reverse_diffusion(encrypted_array, chaotic_sequence, key)
    
    # Step 2: Unshuffle columns (reverse order from encryption)
    decrypted = unshuffle_columns(decrypted, chaotic_sequence[height:])
    
    # Step 3: Unshuffle rows
    decrypted = unshuffle_rows(decrypted, chaotic_sequence)
    
    # Save decrypted image
    decrypted_image = Image.fromarray(decrypted.astype(np.uint8))
    decrypted_image.save(output_path)
    
    # Return metadata
    metadata = {
        'decrypted_dimensions': (height, width, channels),
        'decrypted_path': output_path,
        'success': True
    }
    
    return metadata