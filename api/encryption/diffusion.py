"""
XOR Diffusion Module
Implements XOR-based pixel diffusion for encryption
"""

import numpy as np


def xor_diffusion(image_array: np.ndarray, chaotic_sequence: np.ndarray, key: str) -> np.ndarray:
    """
    Apply XOR diffusion to image pixels.
    
    Args:
        image_array (np.ndarray): Input image array (height, width, channels)
        chaotic_sequence (np.ndarray): Chaotic sequence for diffusion
        key (str): Encryption key
    
    Returns:
        np.ndarray: Encrypted image array
    """
    # Get image dimensions
    height, width, channels = image_array.shape
    total_pixels = height * width * channels
    
    # Convert key to byte array and extend it
    key_bytes = np.frombuffer(key.encode('utf-8'), dtype=np.uint8)
    extended_key = np.tile(key_bytes, (total_pixels // len(key_bytes)) + 1)[:total_pixels]
    
    # Convert chaotic sequence to byte range (0-255)
    chaotic_bytes = (chaotic_sequence[:total_pixels] * 255).astype(np.uint8)
    
    # Flatten image array
    flat_image = image_array.flatten()
    
    # Apply XOR operation: pixel XOR chaotic_byte XOR key_byte
    encrypted_flat = flat_image ^ chaotic_bytes ^ extended_key
    
    # Reshape back to original dimensions
    encrypted_image = encrypted_flat.reshape(height, width, channels)
    
    return encrypted_image


def xor_reverse_diffusion(image_array: np.ndarray, chaotic_sequence: np.ndarray, key: str) -> np.ndarray:
    """
    Reverse XOR diffusion to decrypt image pixels.
    
    Note: XOR is its own inverse, so this function is identical to xor_diffusion.
    This is kept as a separate function for clarity and symmetry.
    
    Args:
        image_array (np.ndarray): Encrypted image array
        chaotic_sequence (np.ndarray): Same chaotic sequence used for encryption
        key (str): Same encryption key
    
    Returns:
        np.ndarray: Decrypted image array
    """
    # XOR is self-inverse: (A XOR B) XOR B = A
    # So decryption is the same operation as encryption
    return xor_diffusion(image_array, chaotic_sequence, key)