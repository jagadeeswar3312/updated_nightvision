"""
Advanced Night Vision Enhancement with Real-Time Preview
Allows side-by-side comparison and parameter adjustment.
"""
import cv2
import numpy as np
import torch
from pathlib import Path
import sys
from processors.zero_dce_processor import ZeroDCEProcessor


class RealtimePreview:
    def __init__(self, video_path=None, weights_path='models/zero_dce/weights.pth'):
        """Initialize real-time preview."""
        self.video_path = video_path or Path('inputs/night.mp4')
        self.processor = ZeroDCEProcessor(
            weights_path=weights_path,
            scale_factor=0.5,  # Half resolution for real-time
            enable_sr=False,   # Disable SR for speed
            high_quality=True
        )
        self.processor.initialize()
        self.cap = None
        self.frame = None
        self.enhanced = None
        self.paused = False
        self.current_frame = 0
        
        # Adjustment parameters
        self.params = {
            'denoise_color': 75,
            'denoise_space': 75,
            'clahe_clip': 2.0,
            'sharpen_strength': 1.3,
            'brightness': 0,
            'contrast': 1.0,
        }
    
    def open_video(self):
        """Open video file."""
        if not self.video_path.exists():
            print(f"[ERROR] Video not found: {self.video_path}")
            return False
        
        self.cap = cv2.VideoCapture(str(self.video_path))
        if not self.cap.isOpened():
            print(f"[ERROR] Failed to open: {self.video_path}")
            return False
        
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30
        self.total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        print(f"[INFO] Video: {self.video_path.name}")
        print(f"[INFO] Resolution: {self.width}x{self.height} @ {self.fps}fps")
        return True
    
    def process_current_frame(self):
        """Process current frame with current parameters."""
        if self.frame is None:
            return
        
        # Create a copy for processing
        frame_copy = self.frame.copy()
        
        # Apply custom adjustments before enhancement
        if self.params['brightness'] != 0:
            frame_copy = cv2.convertScaleAbs(
                frame_copy,
                alpha=self.params['contrast'],
                beta=self.params['brightness']
            )
        
        # Apply Zero-DCE enhancement
        self.enhanced = self.processor.process_frame(frame_copy)
        
        # Additional denoising if needed
        if self.params['denoise_color'] > 50:
            self.enhanced = cv2.bilateralFilter(
                self.enhanced,
                d=9,
                sigmaColor=self.params['denoise_color'],
                sigmaSpace=self.params['denoise_space']
            )
    
    def get_display_image(self):
        """Get side-by-side original and enhanced frames."""
        if self.frame is None or self.enhanced is None:
            return None
        
        # Resize to half height for display
        h = 360
        w = int(h * 16 / 9)
        
        orig = cv2.resize(self.frame, (w, h))
        enh = cv2.resize(self.enhanced, (w, h))
        
        # Add labels
        cv2.putText(orig, 'Original', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(enh, 'Enhanced', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Combine horizontally
        combined = np.hstack([orig, enh])
        
        # Add frame info
        info = f"Frame: {self.current_frame}/{self.total_frames} | FPS: {self.fps:.1f}"
        cv2.putText(combined, info, (10, combined.shape[0] - 10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 1)
        
        return combined
    
    def print_controls(self):
        """Print keyboard controls."""
        print("\n" + "="*60)
        print("REAL-TIME PREVIEW CONTROLS")
        print("="*60)
        print("  SPACE      - Play/Pause")
        print("  LEFT/RIGHT - Previous/Next frame")
        print("  A/D        - Adjust denoise color")
        print("  W/S        - Adjust denoise space")
        print("  Q/E        - Adjust CLAHE clip limit")
        print("  Z/X        - Adjust sharpen strength")
        print("  R/T        - Adjust brightness")
        print("  F/G        - Adjust contrast")
        print("  ENTER      - Save enhanced frame")
        print("  ESC        - Exit")
        print("="*60 + "\n")
    
    def run(self):
        """Run real-time preview."""
        if not self.open_video():
            return
        
        self.print_controls()
        
        # Read first frame
        ret, self.frame = self.cap.read()
        if not ret:
            print("[ERROR] Failed to read first frame")
            return
        
        self.process_current_frame()
        
        window_name = 'Night Vision Enhancement - Real-Time Preview'
        cv2.namedWindow(window_name, cv2.WINDOW_AUTOSIZE)
        
        frame_count = 0
        
        while True:
            if not self.paused:
                ret, self.frame = self.cap.read()
                if not ret:
                    # Loop video
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    ret, self.frame = self.cap.read()
                    if not ret:
                        break
                
                self.current_frame = int(self.cap.get(cv2.CAP_PROP_POS_FRAMES))
                self.process_current_frame()
            
            display = self.get_display_image()
            if display is not None:
                cv2.imshow(window_name, display)
            
            key = cv2.waitKey(int(1000/self.fps)) & 0xFF
            
            if key == 27:  # ESC
                print("[INFO] Exiting...")
                break
            elif key == 32:  # SPACE
                self.paused = not self.paused
                status = "PAUSED" if self.paused else "PLAYING"
                print(f"[INFO] {status}")
            elif key == 81:  # LEFT
                self.current_frame = max(0, self.current_frame - 1)
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, self.current_frame)
                ret, self.frame = self.cap.read()
                if ret:
                    self.process_current_frame()
            elif key == 83:  # RIGHT
                self.current_frame = min(self.total_frames - 1, self.current_frame + 1)
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, self.current_frame)
                ret, self.frame = self.cap.read()
                if ret:
                    self.process_current_frame()
            elif key == ord('a'):  # Decrease denoise color
                self.params['denoise_color'] = max(0, self.params['denoise_color'] - 10)
                print(f"[INFO] Denoise color: {self.params['denoise_color']}")
                self.process_current_frame()
            elif key == ord('d'):  # Increase denoise color
                self.params['denoise_color'] = min(150, self.params['denoise_color'] + 10)
                print(f"[INFO] Denoise color: {self.params['denoise_color']}")
                self.process_current_frame()
            elif key == ord('w'):  # Decrease denoise space
                self.params['denoise_space'] = max(0, self.params['denoise_space'] - 10)
                print(f"[INFO] Denoise space: {self.params['denoise_space']}")
                self.process_current_frame()
            elif key == ord('s'):  # Increase denoise space
                self.params['denoise_space'] = min(150, self.params['denoise_space'] + 10)
                print(f"[INFO] Denoise space: {self.params['denoise_space']}")
                self.process_current_frame()
            elif key == ord('q'):  # Decrease CLAHE
                self.params['clahe_clip'] = max(1.0, self.params['clahe_clip'] - 0.5)
                print(f"[INFO] CLAHE clip: {self.params['clahe_clip']:.1f}")
                self.process_current_frame()
            elif key == ord('e'):  # Increase CLAHE
                self.params['clahe_clip'] = min(5.0, self.params['clahe_clip'] + 0.5)
                print(f"[INFO] CLAHE clip: {self.params['clahe_clip']:.1f}")
                self.process_current_frame()
            elif key == ord('z'):  # Decrease sharpen
                self.params['sharpen_strength'] = max(0.5, self.params['sharpen_strength'] - 0.1)
                print(f"[INFO] Sharpen: {self.params['sharpen_strength']:.1f}x")
                self.process_current_frame()
            elif key == ord('x'):  # Increase sharpen
                self.params['sharpen_strength'] = min(2.5, self.params['sharpen_strength'] + 0.1)
                print(f"[INFO] Sharpen: {self.params['sharpen_strength']:.1f}x")
                self.process_current_frame()
            elif key == ord('r'):  # Decrease brightness
                self.params['brightness'] = max(-50, self.params['brightness'] - 10)
                print(f"[INFO] Brightness: {self.params['brightness']}")
                self.process_current_frame()
            elif key == ord('t'):  # Increase brightness
                self.params['brightness'] = min(50, self.params['brightness'] + 10)
                print(f"[INFO] Brightness: {self.params['brightness']}")
                self.process_current_frame()
            elif key == ord('f'):  # Decrease contrast
                self.params['contrast'] = max(0.5, self.params['contrast'] - 0.1)
                print(f"[INFO] Contrast: {self.params['contrast']:.1f}x")
                self.process_current_frame()
            elif key == ord('g'):  # Increase contrast
                self.params['contrast'] = min(2.0, self.params['contrast'] + 0.1)
                print(f"[INFO] Contrast: {self.params['contrast']:.1f}x")
                self.process_current_frame()
            elif key == 13:  # ENTER - Save frame
                output_path = Path('outputs') / f'frame_{self.current_frame:05d}_enhanced.jpg'
                cv2.imwrite(str(output_path), self.enhanced)
                print(f"[INFO] Saved: {output_path}")
        
        self.cap.release()
        cv2.destroyAllWindows()
        print("[INFO] Preview closed")


def main():
    preview = RealtimePreview()
    preview.run()


if __name__ == '__main__':
    main()
