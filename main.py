"""
🌙 HIGH-QUALITY NIGHT VISION VIDEO ENHANCEMENT
AI-Powered Low-Light Enhancement with Advanced Post-Processing

Features:
  - Zero-DCE AI Enhancement
  - Advanced Multi-Stage Denoising
  - CLAHE Contrast Enhancement
  - Unsharp Mask Sharpening
  - 4x Super-Resolution Upscaling
  - GPU Acceleration (CUDA)
  - Real-time Progress Tracking
  - Quality Presets (5 levels)

Usage:
  python main.py                    # High quality (default)
  python main.py --fast             # Fast test (50% resolution)
  python main.py --scale 0.75       # Custom scale
  python main.py --quality ultra_high  # Maximum quality
"""

from pathlib import Path
import cv2
import os
import time
import sys
from processors.zero_dce_processor import ZeroDCEProcessor


def ensure_dirs():
    """Create necessary directories if they don't exist."""
    Path('data/inputs').mkdir(parents=True, exist_ok=True)
    Path('data/outputs').mkdir(parents=True, exist_ok=True)


def find_input() -> Path:
    """Find input video file."""
    # Check new organized location first
    p = Path('data/inputs') / 'night.mp4'
    if p.exists():
        return p
    
    # Check old location for backward compatibility
    p_old = Path('inputs') / 'night.mp4'
    if p_old.exists():
        return p_old
    
    alt = Path('datasets') / 'night.mp4'
    if alt.exists():
        return alt
    
    raise FileNotFoundError('❌ Input video not found!\n'
                          '   Expected location: data/inputs/night.mp4\n'
                          '   Please place your video there and try again.')


def main():
    """Main processing function with progress tracking."""
    print("\n" + "="*80)
    print("🌙 NIGHT VISION VIDEO ENHANCEMENT - HIGH QUALITY v2.0 🌙".center(80))
    print("="*80 + "\n")
    
    # Parse command line arguments
    scale_factor = 1.0
    quality_preset = 'high'
    
    if '--fast' in sys.argv:
        scale_factor = 0.5
        quality_preset = 'fast'
        print("[⚡] Fast mode enabled (50% resolution, faster processing)")
    elif '--scale' in sys.argv:
        idx = sys.argv.index('--scale')
        if idx + 1 < len(sys.argv):
            try:
                scale_factor = float(sys.argv[idx + 1])
                print(f"[⚙️] Custom scale factor: {scale_factor:.2f}x")
            except:
                pass
    
    if '--quality' in sys.argv:
        idx = sys.argv.index('--quality')
        if idx + 1 < len(sys.argv):
            quality_preset = sys.argv[idx + 1].lower()
            print(f"[🎯] Quality preset: {quality_preset.upper()}")
    
    ensure_dirs()
    
    try:
        input_path = find_input()
    except FileNotFoundError as e:
        print(f"\n{e}\n")
        return False
    
    output_path = Path('data/outputs') / 'night_enhanced.mp4'

    # Open video file
    cap = cv2.VideoCapture(str(input_path))
    if not cap.isOpened():
        print(f"[❌] Failed to open video: {input_path}\n")
        return False

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    print(f"[📹] Input Video: {input_path.name}")
    print(f"[📊] Resolution: {width}x{height} pixels")
    print(f"[⏱️] Frame Rate: {fps:.1f} FPS")
    print(f"[📈] Total Frames: {total_frames}")
    duration_minutes = (total_frames / fps) / 60
    print(f"[⏰] Duration: {duration_minutes:.1f} minutes\n")
    
    print(f"[💾] Output: {output_path}")
    print(f"[🎯] Quality: {quality_preset.upper()}\n")

    # Setup video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
    
    if not writer.isOpened():
        print("[❌] Failed to initialize video writer\n")
        cap.release()
        return False

    # Initialize processor
    print("[🔧] Initializing Zero-DCE model with HIGH-QUALITY post-processing...")
    processor = ZeroDCEProcessor(
        weights_path='models/zero_dce/weights.pth',
        scale_factor=scale_factor,
        enable_sr=(quality_preset == 'high' or quality_preset == 'ultra_high'),
        high_quality=True
    )
    
    if not processor.initialize():
        print("[❌] Failed to initialize processor\n")
        cap.release()
        writer.release()
        return False
    
    print("[✅] Model loaded successfully!")
    print(f"[🚀] Device: {processor.device}")
    print("[▶️] Starting frame processing...\n")
    print("="*80)

    frame_idx = 0
    start_time = time.time()
    last_progress_time = start_time
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            enhanced = processor.process_frame(frame)
            writer.write(enhanced)

            frame_idx += 1
            current_time = time.time()
            elapsed = current_time - start_time
            
            # Show progress more frequently for better UX
            if (current_time - last_progress_time >= 0.3) or (frame_idx % 10 == 0) or (frame_idx == total_frames):
                fps_actual = frame_idx / elapsed if elapsed > 0 else 0
                eta_sec = (total_frames - frame_idx) / fps_actual if fps_actual > 0 else 0
                progress_pct = (frame_idx / total_frames * 100) if total_frames > 0 else 0
                
                # Create detailed progress bar
                bar_length = 50
                filled = int(bar_length * frame_idx / total_frames) if total_frames > 0 else 0
                bar = '█' * filled + '░' * (bar_length - filled)
                
                # Format time display
                elapsed_min = int(elapsed // 60)
                elapsed_sec = int(elapsed % 60)
                eta_min = int(eta_sec // 60)
                eta_sec_mod = int(eta_sec % 60)
                
                print(f"\r[{bar}] {progress_pct:5.1f}% | "
                      f"{frame_idx:5d}/{total_frames} | "
                      f"{fps_actual:6.2f} FPS | "
                      f"⏱️ {elapsed_min:02d}:{elapsed_sec:02d} | "
                      f"⏳ {eta_min:02d}:{eta_sec_mod:02d}", 
                      end='', flush=True)
                last_progress_time = current_time

    except KeyboardInterrupt:
        print("\n[⚠️] Processing interrupted by user!")
        cap.release()
        writer.release()
        return False
    except Exception as e:
        print(f"\n[❌] Error during processing: {e}")
        cap.release()
        writer.release()
        return False

    cap.release()
    writer.release()
    
    elapsed_total = time.time() - start_time
    elapsed_min = int(elapsed_total // 60)
    elapsed_sec = int(elapsed_total % 60)
    
    print("\n" + "="*80)
    print(f"[✅] PROCESSING COMPLETE! ({elapsed_min}:{elapsed_sec:02d})")
    print("="*80)
    print(f"[📁] Output saved: {output_path}")
    
    # Output file size
    output_size_mb = output_path.stat().st_size / (1024 * 1024)
    print(f"[💾] File size: {output_size_mb:.1f} MB")
    print(f"[🎬] Quality: {quality_preset.upper()}")
    print("[✨] Ready to view your enhanced video!\n")
    
    return True

if __name__ == '__main__':
    try:
        success = main()
        if success:
            sys.exit(0)
        else:
            sys.exit(1)
    except Exception as e:
        print(f"\n[❌] Unexpected error: {e}\n")
        sys.exit(1)