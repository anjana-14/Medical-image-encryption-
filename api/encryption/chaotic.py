"""
Chaotic Logistic Map Generator
Implements the logistic map equation: x(n+1) = r * x(n) * (1 - x(n))
Used for generating chaotic sequences for encryption
"""

import numpy as np


def generate_chaotic_sequence(seed: float, r: float, length: int) -> np.ndarray:
    """
    Generate a chaotic sequence using the logistic map.
    
    Args:
        seed (float): Initial value x(0), should be in range (0, 1)
        r (float): Chaos parameter, typically in range [3.57, 4.0] for chaotic behavior
        length (int): Length of the sequence to generate
    
    Returns:
        np.ndarray: Array of chaotic values in range (0, 1)
    
    Mathematical Formula:
        x(n+1) = r * x(n) * (1 - x(n))
    
    Example:
        >>> seq = generate_chaotic_sequence(0.5, 3.9, 1000)
        >>> print(seq.shape)
        (1000,)
    """
    if not 0 < seed < 1:
        raise ValueError("Seed must be in range (0, 1)")
    
    if not 3.5 <= r <= 4.0:
        raise ValueError("Parameter r should be in range [3.5, 4.0] for chaotic behavior")
    
    if length <= 0:
        raise ValueError("Length must be positive")
    
    sequence = np.zeros(length)
    sequence[0] = seed
    
    # Generate chaotic sequence using logistic map
    for i in range(1, length):
        sequence[i] = r * sequence[i-1] * (1 - sequence[i-1])
    
    return sequence


def generate_permutation_indices(chaotic_sequence: np.ndarray, size: int) -> np.ndarray:
    """
    Generate permutation indices from a chaotic sequence.
    
    Args:
        chaotic_sequence (np.ndarray): Chaotic sequence values
        size (int): Size of the permutation array needed
    
    Returns:
        np.ndarray: Array of permutation indices
    """
    # Use chaotic values to create sorted indices
    # This creates a deterministic permutation based on the chaotic sequence
    indices = np.argsort(chaotic_sequence[:size])
    return indices


def validate_parameters(seed: float, r: float, key: str) -> tuple[bool, str]:
    """
    Validate encryption parameters.
    
    Args:
        seed (float): Initial seed value
        r (float): Chaos parameter
        key (str): Encryption key
    
    Returns:
        tuple[bool, str]: (is_valid, error_message)
    """
    if not 0 < seed < 1:
        return False, "Seed must be between 0 and 1 (exclusive)"
    
    if not 3.5 <= r <= 4.0:
        return False, "Chaos parameter r must be between 3.5 and 4.0"
    
    if not key or len(key) < 4:
        return False, "Encryption key must be at least 4 characters long"
    
    return True, ""