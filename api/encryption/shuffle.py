"""
Image Shuffling Module
Implements row and column shuffling using chaotic sequences
"""

import numpy as np
from .chaotic import generate_permutation_indices


def shuffle_rows(image_array: np.ndarray, chaotic_sequence: np.ndarray) -> np.ndarray:
    """
    Shuffle rows of an image using chaotic sequence.
    
    Args:
        image_array (np.ndarray): Input image array (height, width, channels)
        chaotic_sequence (np.ndarray): Chaotic sequence for permutation
    
    Returns:
        np.ndarray: Image with shuffled rows
    """
    height = image_array.shape[0]
    
    # Generate permutation indices for rows
    row_indices = generate_permutation_indices(chaotic_sequence, height)
    
    # Shuffle rows
    shuffled = image_array[row_indices, :, :]
    
    return shuffled


def shuffle_columns(image_array: np.ndarray, chaotic_sequence: np.ndarray) -> np.ndarray:
    """
    Shuffle columns of an image using chaotic sequence.
    
    Args:
        image_array (np.ndarray): Input image array (height, width, channels)
        chaotic_sequence (np.ndarray): Chaotic sequence for permutation
    
    Returns:
        np.ndarray: Image with shuffled columns
    """
    width = image_array.shape[1]
    
    # Generate permutation indices for columns
    col_indices = generate_permutation_indices(chaotic_sequence, width)
    
    # Shuffle columns
    shuffled = image_array[:, col_indices, :]
    
    return shuffled


def unshuffle_rows(image_array: np.ndarray, chaotic_sequence: np.ndarray) -> np.ndarray:
    """
    Reverse row shuffling using the same chaotic sequence.
    
    Args:
        image_array (np.ndarray): Shuffled image array
        chaotic_sequence (np.ndarray): Same chaotic sequence used for shuffling
    
    Returns:
        np.ndarray: Image with unshuffled rows
    """
    height = image_array.shape[0]
    
    # Generate the same permutation indices
    row_indices = generate_permutation_indices(chaotic_sequence, height)
    
    # Create inverse permutation
    inverse_indices = np.argsort(row_indices)
    
    # Unshuffle rows
    unshuffled = image_array[inverse_indices, :, :]
    
    return unshuffled


def unshuffle_columns(image_array: np.ndarray, chaotic_sequence: np.ndarray) -> np.ndarray:
    """
    Reverse column shuffling using the same chaotic sequence.
    
    Args:
        image_array (np.ndarray): Shuffled image array
        chaotic_sequence (np.ndarray): Same chaotic sequence used for shuffling
    
    Returns:
        np.ndarray: Image with unshuffled columns
    """
    width = image_array.shape[1]
    
    # Generate the same permutation indices
    col_indices = generate_permutation_indices(chaotic_sequence, width)
    
    # Create inverse permutation
    inverse_indices = np.argsort(col_indices)
    
    # Unshuffle columns
    unshuffled = image_array[:, inverse_indices, :]
    
    return unshuffled