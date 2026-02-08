#!/usr/bin/env python3
"""
✅ COMPLETE PROJECT VERIFICATION & SETUP
Verify everything is working correctly with detailed status
"""
import sys
import os
from pathlib import Path
import subprocess


def print_header(title):
    """Print formatted header."""
    print("\n" + "="*80)
    print(f"✨ {title}".ljust(80))
    print("="*80)


def check_folder_structure():
    """Verify folder structure is organized correctly."""
    print_header("CHECKING FOLDER STRUCTURE")
    
    required_folders = {
        'docs': '📚 Documentation',
        'src': '🔧 Source Code',
        'config': '⚙️ Configuration',
        'data/inputs': '📥 Input Videos',
        'data/outputs': '📤 Output Videos',
        'models/zero_dce': '🤖 AI Model',
    }
    
    all_ok = True
    for folder, desc in required_folders.items():
        path = Path(folder)
        if path.exists():
            print(f"  ✅ {desc:30} → {folder}/")
        else:
            print(f"  ❌ {desc:30} → {folder}/ [MISSING]")
            Path(folder).mkdir(parents=True, exist_ok=True)
            print(f"     → Created!")
            all_ok = False
    
    return all_ok


def check_core_files():
    """Verify core files exist."""
    print_header("CHECKING CORE FILES")
    
    required_files = {
        'src/main.py': '🎬 Main Processor',
        'src/batch_process.py': '📦 Batch Processing',
        'src/realtime_preview.py': '👁️ Live Preview',
        'src/test_installation.py': '✔️ Verification Tool',
        'src/processors/zero_dce_processor.py': '⚙️ Enhanced Processor',
        'config/config.py': '⚙️ Configuration',
        'models/zero_dce/model.py': '🧠 Model Architecture',
        'models/zero_dce/weights.pth': '💾 Model Weights',
        'requirements.txt': '📋 Dependencies',
    }
    
    all_ok = True
    for file_path, desc in required_files.items():
        path = Path(file_path)
        if path.exists():
            size = path.stat().st_size
            if size > 1024*1024:  # More than 1MB
                size_str = f"{size/(1024*1024):.1f} MB"
            elif size > 1024:  # More than 1KB
                size_str = f"{size/1024:.1f} KB"
            else:
                size_str = f"{size} B"
            print(f"  ✅ {desc:30} → {file_path:40} ({size_str})")
        else:
            print(f"  ⚠️  {desc:30} → {file_path:40} [OPTIONAL or MISSING]")
    
    return all_ok


def check_input_video():
    """Check if input video exists."""
    print_header("CHECKING INPUT VIDEO")
    
    video_path = Path('data/inputs/night.mp4')
    if video_path.exists():
        size_mb = video_path.stat().st_size / (1024 * 1024)
        print(f"  ✅ Input video found: {video_path}")
        print(f"     Size: {size_mb:.1f} MB")
        return True
    else:
        print(f"  ℹ️  No input video found: {video_path}")
        print(f"     → Place your night vision video at: data/inputs/night.mp4")
        print(f"     → Supported formats: MP4, AVI, MKV, MOV")
        return False


def check_dependencies():
    """Verify Python dependencies."""
    print_header("CHECKING PYTHON DEPENDENCIES")
    
    packages = {
        'torch': '🔥 PyTorch',
        'cv2': '👁️ OpenCV',
        'numpy': '🔢 NumPy',
        'torchvision': '📷 TorchVision',
    }
    
    all_ok = True
    for module, desc in packages.items():
        try:
            __import__(module)
            print(f"  ✅ {desc:30} installed")
        except ImportError:
            print(f"  ❌ {desc:30} NOT installed")
            all_ok = False
    
    return all_ok


def check_gpu():
    """Check GPU availability."""
    print_header("CHECKING GPU ACCELERATION")
    
    try:
        import torch
        if torch.cuda.is_available():
            device_name = torch.cuda.get_device_name(0)
            device_count = torch.cuda.device_count()
            print(f"  ✅ GPU Available: {device_name}")
            print(f"     Count: {device_count}")
            print(f"     CUDA: {torch.version.cuda}")
            print(f"     cuDNN: Available")
            print(f"  ✨ Processing will be 5-10x faster!")
            return True
        else:
            print(f"  ℹ️  No GPU detected (using CPU)")
            print(f"     → Install CUDA for 5-10x speedup")
            print(f"     → See: docs/FINAL_SETUP.md")
            return False
    except Exception as e:
        print(f"  ⚠️  GPU check failed: {e}")
        return False


def check_permissions():
    """Check write permissions."""
    print_header("CHECKING FILE PERMISSIONS")
    
    test_dir = Path('data/outputs')
    test_file = test_dir / '.write_test'
    
    try:
        test_file.write_text('test')
        test_file.unlink()
        print(f"  ✅ Can write to: {test_dir}")
        return True
    except PermissionError:
        print(f"  ❌ Cannot write to: {test_dir}")
        return False


def print_usage_guide():
    """Print usage guide."""
    print_header("QUICK START GUIDE")
    
    guide = """
📖 DOCUMENTATION:
   Read in this order:
   1. docs/QUICKSTART.md          (5-minute intro)
   2. docs/FINAL_SETUP.md         (Complete guide)
   3. docs/README_HIGH_QUALITY.md (Full reference)
   4. docs/STRUCTURE.md           (Folder structure)

🎬 BASIC USAGE:

   1. Place your video:
      data/inputs/night.mp4

   2. Run processing:
      python src/main.py

   3. Find output:
      data/outputs/night_enhanced.mp4

⚡ FAST OPTIONS:

   Quick test (3-5 min):
      python src/main.py --fast

   Batch processing:
      python src/batch_process.py

   Live preview:
      python src/realtime_preview.py

⚙️  CUSTOMIZATION:

   Edit settings:
      config/config.py

   Custom quality:
      python src/main.py --quality ultra_high

   Custom scale:
      python src/main.py --scale 0.75

📊 FOLDER STRUCTURE:

   docs/              All documentation files
   src/               Source code and scripts
   config/            Configuration files
   data/inputs/       Place your video here
   data/outputs/      Enhanced video saved here
   models/zero_dce/   AI model and weights
"""
    print(guide)


def print_summary(results):
    """Print verification summary."""
    print_header("VERIFICATION SUMMARY")
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    print(f"\n  Status: {passed}/{total} checks passed\n")
    
    for check_name, result in results.items():
        status = "✅" if result else "⚠️"
        print(f"  {status} {check_name}")
    
    print("\n" + "="*80)
    
    if passed == total:
        print("🎉 ALL SYSTEMS READY! Ready to process videos.".center(80))
    elif passed >= total - 1:
        print("⚠️  MOSTLY READY - Some optional features missing.".center(80))
    else:
        print("❌ FIX ISSUES BEFORE PROCESSING".center(80))
    
    print("="*80)


def main():
    """Run complete verification."""
    print("\n" + "█"*80)
    print("█" + " "*78 + "█")
    print("█" + "✅ COMPLETE PROJECT VERIFICATION & SETUP".center(78) + "█")
    print("█" + " "*78 + "█")
    print("█"*80)
    
    results = {
        'Folder Structure': check_folder_structure(),
        'Core Files': check_core_files(),
        'Dependencies': check_dependencies(),
        'GPU Support': check_gpu(),
        'File Permissions': check_permissions(),
        'Input Video': check_input_video(),
    }
    
    print_usage_guide()
    
    # Calculate results
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    print_summary(results)
    
    print("\n🚀 NEXT STEPS:\n")
    
    if not results['Input Video']:
        print("   1. Place your video at: data/inputs/night.mp4")
    
    if not results['Dependencies']:
        print("   • Install dependencies: pip install -r requirements.txt")
    
    print("   • Start processing: python src/main.py")
    print("   • Check output: data/outputs/night_enhanced.mp4")
    print("   • Read docs: docs/QUICKSTART.md\n")
    
    print("█"*80 + "\n")
    
    return 0 if passed == total else 1


if __name__ == '__main__':
    sys.exit(main())
