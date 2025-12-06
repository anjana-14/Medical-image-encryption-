"""
Main Encryption Pipeline
Combines chaotic generation, shuffling, and diffusion
"""

import numpy as np
from PIL import Image
from .chaotic import generate_chaotic_sequence, validate_parameters
from .shuffle import shuffle_rows, shuffle_columns
from .diffusion import xor_diffusion


def encrypt_image(image_path: str, seed: float, r: float, key: str, output_path: str) -> dict:
    """
    Encrypt an image using chaotic shuffling and XOR diffusion.
    
    Pipeline:
    1. Load image
    2. Generate chaotic sequence
    3. Shuffle rows
    4. Shuffle columns
    5. Apply XOR diffusion
    6. Save encrypted image
    
    Args:
        image_path (str): Path to input image
        seed (float): Chaotic map seed (0 < seed < 1)
        r (float): Chaos parameter (3.5 <= r <= 4.0)
        key (str): Encryption key
        output_path (str): Path to save encrypted image
    
    Returns:
        dict: Encryption metadata including dimensions and parameters
    """
    # Validate parameters
    is_valid, error_msg = validate_parameters(seed, r, key)
    if not is_valid:
        raise ValueError(error_msg)
    
    # Load image
    image = Image.open(image_path)
    
    # Convert to RGB if necessary
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Convert to numpy array
    image_array = np.array(image)
    height, width, channels = image_array.shape
    
    # Calculate required sequence length (max of height, width, and total pixels)
    sequence_length = max(height, width, height * width * channels)
    
    # Generate chaotic sequence
    chaotic_sequence = generate_chaotic_sequence(seed, r, sequence_length)
    
    # Step 1: Shuffle rows
    encrypted = shuffle_rows(image_array, chaotic_sequence)
    
    # Step 2: Shuffle columns (use offset sequence for different permutation)
    encrypted = shuffle_columns(encrypted, chaotic_sequence[height:])
    
    # Step 3: Apply XOR diffusion
    encrypted = xor_diffusion(encrypted, chaotic_sequence, key)
    
    # Save encrypted image
    encrypted_image = Image.fromarray(encrypted.astype(np.uint8))
    encrypted_image.save(output_path)
    
    # Return metadata
    metadata = {
        'original_dimensions': (height, width, channels),
        'seed': seed,
        'r': r,
        'encrypted_path': output_path,
        'success': True
    }
    
    return metadata