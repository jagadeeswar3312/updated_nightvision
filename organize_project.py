#!/usr/bin/env python3
"""
🌙 SETUP & ORGANIZATION TOOL
Organize the night vision project structure
"""
import os
import shutil
from pathlib import Path


def organize_project():
    """Organize project files into proper structure."""
    print("\n" + "="*80)
    print("🌙 NIGHT VISION PROJECT ORGANIZATION TOOL".center(80))
    print("="*80 + "\n")
    
    base = Path('.')
    
    # Create directories if not exist
    dirs = [
        'docs',
        'src',
        'config',
        'data/inputs',
        'data/outputs',
        'models/zero_dce',
    ]
    
    print("📁 Creating directory structure...")
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        print(f"   ✓ {dir_path}/")
    
    print("\n📄 Current project structure:")
    print_tree()
    
    print("\n✅ Project is now well-organized!\n")


def print_tree(path='.', prefix='', max_depth=3, depth=0, ignore_patterns=['.git', '__pycache__', '.venv', 'venv', '.pytest', '.egg']):
    """Print directory tree structure."""
    if depth > max_depth:
        return
    
    try:
        items = sorted(Path(path).iterdir(), key=lambda x: (not x.is_dir(), x.name))
    except PermissionError:
        return
    
    for i, item in enumerate(items):
        # Skip ignored patterns
        if any(pattern in item.name for pattern in ignore_patterns):
            continue
        
        is_last = i == len(items) - 1
        current_prefix = "└── " if is_last else "├── "
        print(f"{prefix}{current_prefix}{item.name}{'/' if item.is_dir() else ''}")
        
        if item.is_dir() and depth < max_depth:
            next_prefix = prefix + ("    " if is_last else "│   ")
            print_tree(item, next_prefix, max_depth, depth + 1, ignore_patterns)


def print_instructions():
    """Print setup instructions."""
    print("\n" + "="*80)
    print("📋 SETUP INSTRUCTIONS".center(80))
    print("="*80 + "\n")
    
    instructions = """
1️⃣  INSTALL DEPENDENCIES
    pip install -r requirements.txt

2️⃣  VERIFY INSTALLATION
    python src/test_installation.py

3️⃣  PLACE YOUR VIDEO
    • Copy your night vision video to: data/inputs/night.mp4
    • Supported formats: MP4, AVI, MKV, MOV

4️⃣  RUN QUICK TEST (optional)
    python src/main.py --fast

5️⃣  PROCESS VIDEO
    python src/main.py

6️⃣  FIND OUTPUT
    • Check: data/outputs/night_enhanced.mp4
    • Your enhanced video is ready! ✨

ALTERNATIVE OPTIONS:

• Batch processing (multiple videos):
  python src/batch_process.py

• Real-time preview (adjust parameters):
  python src/realtime_preview.py

• Custom resolution scale:
  python src/main.py --scale 0.75

• Different quality preset:
  python src/main.py --quality ultra_high

HELP & DOCUMENTATION:

• Quick start:       docs/QUICKSTART.md
• Setup guide:       docs/FINAL_SETUP.md
• Full reference:    docs/README_HIGH_QUALITY.md
• Project structure: docs/STRUCTURE.md
• All docs index:    docs/INDEX.md
    """
    print(instructions)


if __name__ == '__main__':
    organize_project()
    print_instructions()
    
    print("\n" + "="*80)
    print("✨ READY TO USE! ✨".center(80))
    print("="*80 + "\n")
