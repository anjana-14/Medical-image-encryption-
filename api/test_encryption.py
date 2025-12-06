"""
Unit tests for the encryption system
Run with: python test_encryption.py
"""

import numpy as np
from PIL import Image
import os
from encryption.chaotic import generate_chaotic_sequence, validate_parameters
from encryption.shuffle import shuffle_rows, shuffle_columns, unshuffle_rows, unshuffle_columns
from encryption.diffusion import xor_diffusion, xor_reverse_diffusion
from encryption.encryptor import encrypt_image
from encryption.decryptor import decrypt_image


def test_chaotic_sequence():
    """Test chaotic sequence generation."""
    print("Testing chaotic sequence generation...")
    
    seed = 0.5
    r = 3.9
    length = 1000
    
    sequence = generate_chaotic_sequence(seed, r, length)
    
    assert len(sequence) == length, "Sequence length mismatch"
    assert all(0 <= x <= 1 for x in sequence), "Sequence values out of range"
    assert sequence[0] == seed, "First value should be seed"
    
    # Test that sequence is deterministic
    sequence2 = generate_chaotic_sequence(seed, r, length)
    assert np.array_equal(sequence, sequence2), "Sequence should be deterministic"
    
    print("✓ Chaotic sequence generation passed")


def test_parameter_validation():
    """Test parameter validation."""
    print("Testing parameter validation...")
    
    # Valid parameters
    is_valid, msg = validate_parameters(0.5, 3.9, "test123")
    assert is_valid, "Valid parameters should pass"
    
    # Invalid seed
    is_valid, msg = validate_parameters(0, 3.9, "test123")
    assert not is_valid, "Seed = 0 should fail"
    
    is_valid, msg = validate_parameters(1, 3.9, "test123")
    assert not is_valid, "Seed = 1 should fail"
    
    # Invalid r
    is_valid, msg = validate_parameters(0.5, 3.0, "test123")
    assert not is_valid, "r < 3.5 should fail"
    
    is_valid, msg = validate_parameters(0.5, 4.5, "test123")
    assert not is_valid, "r > 4.0 should fail"
    
    # Invalid key
    is_valid, msg = validate_parameters(0.5, 3.9, "abc")
    assert not is_valid, "Short key should fail"
    
    print("✓ Parameter validation passed")


def test_shuffle_operations():
    """Test row and column shuffling."""
    print("Testing shuffle operations...")
    
    # Create a simple test image
    test_image = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
    
    # Generate chaotic sequence
    sequence = generate_chaotic_sequence(0.5, 3.9, 10000)
    
    # Test row shuffling
    shuffled = shuffle_rows(test_image, sequence)
    unshuffled = unshuffle_rows(shuffled, sequence)
    assert np.array_equal(test_image, unshuffled), "Row shuffle/unshuffle should be reversible"
    
    # Test column shuffling
    shuffled = shuffle_columns(test_image, sequence)
    unshuffled = unshuffle_columns(shuffled, sequence)
    assert np.array_equal(test_image, unshuffled), "Column shuffle/unshuffle should be reversible"
    
    print("✓ Shuffle operations passed")


def test_xor_diffusion():
    """Test XOR diffusion."""
    print("Testing XOR diffusion...")
    
    # Create a test image
    test_image = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
    
    # Generate chaotic sequence
    sequence = generate_chaotic_sequence(0.5, 3.9, 100 * 100 * 3)
    
    # Test XOR diffusion
    key = "test_key_123"
    encrypted = xor_diffusion(test_image, sequence, key)
    decrypted = xor_reverse_diffusion(encrypted, sequence, key)
    
    assert np.array_equal(test_image, decrypted), "XOR diffusion should be reversible"
    assert not np.array_equal(test_image, encrypted), "Encrypted image should be different"
    
    print("✓ XOR diffusion passed")


def test_full_encryption_pipeline():
    """Test complete encryption and decryption pipeline."""
    print("Testing full encryption/decryption pipeline...")
    
    # Create a test image
    test_image = np.random.randint(0, 256, (256, 256, 3), dtype=np.uint8)
    test_pil = Image.fromarray(test_image)
    
    # Save test image
    os.makedirs('test_temp', exist_ok=True)
    test_path = '/images/ImageEncryption.jpg'
    encrypted_path = '/images/photo1764958298.jpg'
    decrypted_path = '/images/photo1764958298.jpg'
    
    test_pil.save(test_path)
    
    # Encryption parameters
    seed = 0.7
    r = 3.95
    key = "secure_key_456"
    
    # Encrypt
    encrypt_metadata = encrypt_image(test_path, seed, r, key, encrypted_path)
    assert encrypt_metadata['success'], "Encryption should succeed"
    assert os.path.exists(encrypted_path), "Encrypted file should exist"
    
    # Decrypt
    decrypt_metadata = decrypt_image(encrypted_path, seed, r, key, decrypted_path)
    assert decrypt_metadata['success'], "Decryption should succeed"
    assert os.path.exists(decrypted_path), "Decrypted file should exist"
    
    # Compare original and decrypted
    original = np.array(Image.open(test_path))
    decrypted = np.array(Image.open(decrypted_path))
    
    assert np.array_equal(original, decrypted), "Decrypted image should match original exactly"
    
    # Cleanup
    os.remove(test_path)
    os.remove(encrypted_path)
    os.remove(decrypted_path)
    os.rmdir('test_temp')
    
    print("✓ Full encryption/decryption pipeline passed")


def test_different_parameters():
    """Test that different parameters produce different results."""
    print("Testing parameter sensitivity...")
    
    test_image = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
    test_pil = Image.fromarray(test_image)
    
    os.makedirs('test_temp', exist_ok=True)
    test_path = '/images/ImageEncryption.jpg'
    encrypted_path1 = '/images/ImageEncryption.jpg'
    encrypted_path2 = '/images/photo1764958298.jpg'
    
    test_pil.save(test_path)
    
    # Encrypt with different seeds
    encrypt_image(test_path, 0.5, 3.9, "key123", encrypted_path1)
    encrypt_image(test_path, 0.6, 3.9, "key123", encrypted_path2)
    
    encrypted1 = np.array(Image.open(encrypted_path1))
    encrypted2 = np.array(Image.open(encrypted_path2))
    
    assert not np.array_equal(encrypted1, encrypted2), "Different seeds should produce different encryption"
    
    # Cleanup
    os.remove(test_path)
    os.remove(encrypted_path1)
    os.remove(encrypted_path2)
    os.rmdir('test_temp')
    
    print("✓ Parameter sensitivity passed")


def run_all_tests():
    """Run all tests."""
    print("\n" + "="*60)
    print("Running Medical Image Encryption Tests")
    print("="*60 + "\n")
    
    try:
        test_chaotic_sequence()
        test_parameter_validation()
        test_shuffle_operations()
        test_xor_diffusion()
        test_full_encryption_pipeline()
        test_different_parameters()
        
        print("\n" + "="*60)
        print("✓ ALL TESTS PASSED")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}\n")
        raise
    except Exception as e:
        print(f"\n✗ ERROR: {e}\n")
        raise


if __name__ == "__main__":
    run_all_tests()