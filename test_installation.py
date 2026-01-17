#!/usr/bin/env python3
"""
Installation Verification Script
Tests if all required libraries are properly installed.
"""

import sys

def test_imports():
    """Test if all required packages can be imported."""
    
    print("=" * 60)
    print("Testing Facial Emotion Recognition Environment Setup")
    print("=" * 60)
    print()
    
    packages = {
        'Python': sys.version,
        'TensorFlow': None,
        'NumPy': None,
        'Pandas': None,
        'Matplotlib': None,
        'Seaborn': None,
        'scikit-learn': None,
        'OpenCV': None,
        'tqdm': None,
    }
    
    # Test TensorFlow
    try:
        import tensorflow as tf
        packages['TensorFlow'] = tf.__version__
        print(f"✅ TensorFlow {tf.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ TensorFlow import failed: {e}")
        return False
    
    # Test NumPy
    try:
        import numpy as np
        packages['NumPy'] = np.__version__
        print(f"✅ NumPy {np.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    # Test Pandas
    try:
        import pandas as pd
        packages['Pandas'] = pd.__version__
        print(f"✅ Pandas {pd.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ Pandas import failed: {e}")
        return False
    
    # Test Matplotlib
    try:
        import matplotlib
        packages['Matplotlib'] = matplotlib.__version__
        print(f"✅ Matplotlib {matplotlib.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ Matplotlib import failed: {e}")
        return False
    
    # Test Seaborn
    try:
        import seaborn as sns
        packages['Seaborn'] = sns.__version__
        print(f"✅ Seaborn {sns.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ Seaborn import failed: {e}")
        return False
    
    # Test scikit-learn
    try:
        import sklearn
        packages['scikit-learn'] = sklearn.__version__
        print(f"✅ scikit-learn {sklearn.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ scikit-learn import failed: {e}")
        return False
    
    # Test OpenCV
    try:
        import cv2
        packages['OpenCV'] = cv2.__version__
        print(f"✅ OpenCV {cv2.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        return False
    
    # Test tqdm
    try:
        import tqdm
        packages['tqdm'] = tqdm.__version__
        print(f"✅ tqdm {tqdm.__version__} imported successfully")
    except ImportError as e:
        print(f"❌ tqdm import failed: {e}")
        return False
    
    print()
    print("=" * 60)
    print("Environment Check Summary")
    print("=" * 60)
    for package, version in packages.items():
        print(f"{package:20} : {version}")
    
    print()
    print("=" * 60)
    print("✅ All packages installed successfully!")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = test_imports()
    sys.exit(0 if success else 1)
