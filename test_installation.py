#!/usr/bin/env python3
"""
Quick Test Script - Verify Installation and Run Sample Processing
Run this to test your enhanced night vision system
"""
import sys
import os
import subprocess
from pathlib import Path


def test_imports():
    """Test all required packages."""
    print("\n" + "="*70)
    print("TESTING IMPORTS")
    print("="*70)
    
    packages = [
        ('cv2', 'opencv-python'),
        ('torch', 'torch'),
        ('numpy', 'numpy'),
    ]
    
    all_ok = True
    for module, package in packages:
        try:
            __import__(module)
            print(f"✓ {module:15} installed")
        except ImportError:
            print(f"✗ {module:15} MISSING - install with: pip install {package}")
            all_ok = False
    
    return all_ok


def test_model():
    """Test if Zero-DCE model is available."""
    print("\n" + "="*70)
    print("TESTING MODEL")
    print("="*70)
    
    model_path = Path('models/zero_dce/weights.pth')
    if model_path.exists():
        size_mb = model_path.stat().st_size / (1024 * 1024)
        print(f"✓ Zero-DCE weights found ({size_mb:.1f} MB)")
        return True
    else:
        print(f"✗ Zero-DCE weights NOT found: {model_path}")
        print("  This file is required for processing")
        return False


def test_directories():
    """Test if required directories exist."""
    print("\n" + "="*70)
    print("TESTING DIRECTORIES")
    print("="*70)
    
    dirs = ['inputs', 'outputs', 'models/zero_dce', 'processors']
    all_ok = True
    
    for dir_path in dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"✓ {dir_path:30} exists")
        else:
            print(f"✗ {dir_path:30} MISSING")
            path.mkdir(parents=True, exist_ok=True)
            print(f"  → Created")
    
    return all_ok


def test_input_video():
    """Check if input video exists."""
    print("\n" + "="*70)
    print("TESTING INPUT VIDEO")
    print("="*70)
    
    video_path = Path('inputs/night.mp4')
    if video_path.exists():
        size_mb = video_path.stat().st_size / (1024 * 1024)
        print(f"✓ Input video found ({size_mb:.1f} MB)")
        return True
    else:
        print(f"✗ No input video found: {video_path}")
        print("  Place your video at: inputs/night.mp4")
        print("  Supported formats: .mp4, .avi, .mkv, .mov")
        return False


def test_gpu():
    """Test GPU availability."""
    print("\n" + "="*70)
    print("TESTING GPU ACCELERATION")
    print("="*70)
    
    try:
        import torch
        if torch.cuda.is_available():
            device_name = torch.cuda.get_device_name(0)
            device_count = torch.cuda.device_count()
            print(f"✓ GPU detected: {device_name}")
            print(f"  Count: {device_count}")
            print(f"  CUDA: {torch.version.cuda}")
            print(f"  → Processing will be 5-10x faster!")
            return True
        else:
            print("⚠ No GPU detected (using CPU)")
            print("  Processing will use CPU (slower)")
            print("  Install CUDA for 5-10x speedup")
            return False
    except Exception as e:
        print(f"⚠ GPU detection failed: {e}")
        return False


def test_processor():
    """Test if processor initializes correctly."""
    print("\n" + "="*70)
    print("TESTING PROCESSOR")
    print("="*70)
    
    try:
        from processors.zero_dce_processor import ZeroDCEProcessor
        print("✓ Processor module imported")
        
        processor = ZeroDCEProcessor(
            weights_path='models/zero_dce/weights.pth',
            scale_factor=1.0,
            enable_sr=True,
            high_quality=True
        )
        print("✓ Processor created")
        
        if processor.initialize():
            print("✓ Processor initialized successfully")
            return True
        else:
            print("✗ Processor initialization failed")
            return False
    except Exception as e:
        print(f"✗ Processor test failed: {e}")
        return False


def run_quick_test():
    """Run a quick test on a sample frame."""
    print("\n" + "="*70)
    print("RUNNING QUICK TEST")
    print("="*70)
    
    try:
        import cv2
        import numpy as np
        from processors.zero_dce_processor import ZeroDCEProcessor
        
        # Create a test dark image
        print("Creating test image...")
        test_image = np.zeros((256, 256, 3), dtype=np.uint8)
        test_image[50:200, 50:200] = [50, 50, 50]  # Dark gray region
        cv2.rectangle(test_image, (75, 75), (175, 175), (100, 100, 100), -1)
        
        # Process it
        print("Processing test image...")
        processor = ZeroDCEProcessor(
            weights_path='models/zero_dce/weights.pth',
            scale_factor=1.0,
            high_quality=False  # Faster for test
        )
        
        if not processor.initialize():
            print("✗ Failed to initialize processor")
            return False
        
        result = processor.process_frame(test_image)
        
        if result is not None and result.shape == test_image.shape:
            print("✓ Test processing successful")
            print(f"  Input mean: {test_image.mean():.1f}")
            print(f"  Output mean: {result.mean():.1f}")
            print(f"  Brightness improved: {result.mean() > test_image.mean()}")
            return True
        else:
            print("✗ Test processing failed")
            return False
    except Exception as e:
        print(f"✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def print_summary(results):
    """Print test summary."""
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    checks = [
        ("Imports", results['imports']),
        ("Model", results['model']),
        ("Directories", results['directories']),
        ("Input Video", results['video']),
        ("GPU", results['gpu']),
        ("Processor", results['processor']),
        ("Quick Test", results['quick_test']),
    ]
    
    passed = sum(1 for _, result in checks if result)
    total = len(checks)
    
    for name, result in checks:
        status = "✓" if result else "✗"
        print(f"{status} {name}")
    
    print(f"\nPassed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! You're ready to enhance videos!")
        return True
    elif passed >= 5:
        print("\n⚠️  Most tests passed. Some features may not work.")
        return True
    else:
        print("\n❌ Critical tests failed. Fix issues before processing.")
        return False


def suggest_next_steps(results):
    """Suggest next steps based on test results."""
    print("\n" + "="*70)
    print("NEXT STEPS")
    print("="*70)
    
    if results['video']:
        print("\n✓ You have an input video. Ready to process!")
        print("\nTry these commands:")
        print("  1. Quick test:     python main.py --fast")
        print("  2. High quality:   python main.py")
        print("  3. Custom scale:   python main.py --scale 0.75")
        print("  4. Real-time tool: python realtime_preview.py")
    else:
        print("\n⚠️  No input video found!")
        print("Steps:")
        print("  1. Place your night vision video at: inputs/night.mp4")
        print("  2. Supported formats: .mp4, .avi, .mkv, .mov")
        print("  3. Run test again: python test_installation.py")
        print("  4. Start processing: python main.py")
    
    if not results['gpu']:
        print("\n💡 GPU Not Available (Optional)")
        print("Install CUDA for 5-10x faster processing:")
        print("  https://developer.nvidia.com/cuda-downloads")


def main():
    """Run all tests."""
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + " NIGHT VISION ENHANCEMENT - INSTALLATION TEST ".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    results = {
        'imports': test_imports(),
        'model': test_model(),
        'directories': test_directories(),
        'video': test_input_video(),
        'gpu': test_gpu(),
        'processor': test_processor(),
        'quick_test': run_quick_test(),
    }
    
    success = print_summary(results)
    suggest_next_steps(results)
    
    print("\n" + "█"*70 + "\n")
    
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
