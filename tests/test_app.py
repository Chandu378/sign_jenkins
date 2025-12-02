import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def test_labels_exist():
    """Test that labels dictionary is properly defined"""
    from app import labels
    assert labels is not None
    assert len(labels) > 0
    assert isinstance(labels, dict)

def test_model_file_exists():
    """Test that model file exists"""
    model_path = 'final_sign_language_model_v3.h5'
    assert os.path.exists(model_path), f"Model file {model_path} not found"

# Add more tests as needed
