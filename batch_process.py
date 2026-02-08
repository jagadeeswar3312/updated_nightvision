"""
Batch Processing Script for High-Quality Night Vision Enhancement
Process multiple videos with consistent settings.
"""
import os
import sys
import time
from pathlib import Path
import subprocess
import json


class BatchProcessor:
    def __init__(self, input_dir='inputs', output_dir='outputs'):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.log = []
        
    def find_videos(self, extensions=['.mp4', '.avi', '.mkv', '.mov']):
        """Find all video files in input directory."""
        videos = []
        for ext in extensions:
            videos.extend(self.input_dir.glob(f'*{ext}'))
            videos.extend(self.input_dir.glob(f'*{ext.upper()}'))
        return sorted(set(videos))
    
    def process_video(self, input_path, output_path, quality='high', scale=1.0):
        """Process a single video using main.py."""
        cmd = ['python', 'main.py', '--quality', quality, '--scale', str(scale)]
        
        # Create symlink or copy for input
        input_video = self.input_dir / 'night.mp4'
        if input_video.exists():
            input_video.unlink()
        
        # Handle Windows/Linux differences
        try:
            # Try symlink first (Unix)
            input_video.symlink_to(input_path.resolve())
        except:
            # Fallback to copy
            import shutil
            shutil.copy(input_path, input_video)
        
        print(f"\n{'='*70}")
        print(f"Processing: {input_path.name}")
        print(f"Quality: {quality.upper()}, Scale: {scale}")
        print(f"{'='*70}")
        
        start = time.time()
        try:
            result = subprocess.run(cmd, capture_output=False, text=True)
            elapsed = time.time() - start
            
            if result.returncode == 0:
                # Move output
                enhanced_path = self.output_dir / 'night_enhanced.mp4'
                final_path = self.output_dir / output_path.name
                if enhanced_path.exists():
                    enhanced_path.rename(final_path)
                    
                status = 'SUCCESS'
                print(f"\n✓ Completed in {elapsed:.1f}s → {final_path.name}")
                self.log.append({
                    'file': input_path.name,
                    'status': status,
                    'time': elapsed,
                    'output': str(final_path)
                })
            else:
                status = 'FAILED'
                print(f"\n✗ Processing failed")
                self.log.append({
                    'file': input_path.name,
                    'status': status,
                    'time': elapsed,
                })
        except Exception as e:
            print(f"\n✗ Error: {e}")
            self.log.append({
                'file': input_path.name,
                'status': 'ERROR',
                'error': str(e),
            })
    
    def process_batch(self, quality='high', scale=1.0, limit=None):
        """Process all videos in input directory."""
        videos = self.find_videos()
        
        if not videos:
            print(f"No videos found in {self.input_dir}")
            return
        
        if limit:
            videos = videos[:limit]
        
        print(f"\nFound {len(videos)} video(s)")
        print(f"Quality: {quality.upper()}, Scale: {scale}")
        print(f"Output: {self.output_dir}")
        
        total_start = time.time()
        
        for i, video_path in enumerate(videos, 1):
            print(f"\n[{i}/{len(videos)}]", end=' ')
            output_name = f"{video_path.stem}_enhanced.mp4"
            self.process_video(video_path, Path(output_name), quality, scale)
        
        total_time = time.time() - total_start
        self.print_summary(total_time)
        self.save_log()
    
    def print_summary(self, total_time):
        """Print processing summary."""
        successful = sum(1 for entry in self.log if entry['status'] == 'SUCCESS')
        failed = sum(1 for entry in self.log if entry['status'] != 'SUCCESS')
        
        print(f"\n{'='*70}")
        print(f"BATCH PROCESSING COMPLETE")
        print(f"{'='*70}")
        print(f"Total time: {total_time/60:.1f} minutes")
        print(f"Videos processed: {len(self.log)}")
        print(f"Successful: {successful}")
        print(f"Failed: {failed}")
        
        if successful > 0:
            avg_time = sum(e.get('time', 0) for e in self.log if e['status'] == 'SUCCESS') / successful
            print(f"Average processing time: {avg_time/60:.1f} minutes per video")
    
    def save_log(self):
        """Save processing log as JSON."""
        log_path = self.output_dir / 'processing_log.json'
        with open(log_path, 'w') as f:
            json.dump(self.log, f, indent=2)
        print(f"Log saved: {log_path}")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Batch process night vision videos'
    )
    parser.add_argument('--input', default='inputs', help='Input directory')
    parser.add_argument('--output', default='outputs', help='Output directory')
    parser.add_argument('--quality', default='high', help='Quality preset: ultra_high|high|balanced|fast|preview')
    parser.add_argument('--scale', type=float, default=1.0, help='Resolution scale factor')
    parser.add_argument('--limit', type=int, default=None, help='Limit number of videos to process')
    
    args = parser.parse_args()
    
    processor = BatchProcessor(args.input, args.output)
    processor.process_batch(args.quality, args.scale, args.limit)


if __name__ == '__main__':
    main()

# ============= USAGE EXAMPLES =============
# 
# Single video:
#   python main.py
#
# Batch processing (all videos in inputs/):
#   python batch_process.py --quality high --scale 1.0
#
# Fast batch processing:
#   python batch_process.py --quality fast --scale 0.75 --limit 5
#
# Custom directories:
#   python batch_process.py --input my_videos --output my_outputs --quality high
#
