"""
High-Quality Enhancement Configuration
Adjust these parameters for different quality levels and use cases.
"""

# ============= ENHANCEMENT PARAMETERS =============

# Zero-DCE Model
ZERODCE_SCALE_FACTOR = 1.0  # 1.0 = full res, 0.5 = half res (faster)
ZERODCE_ENABLE_JIT = True    # Enable JIT compilation for ~20% speedup

# Denoising Parameters
DENOISE_BILATERAL_D = 9           # Diameter of pixel neighborhood
DENOISE_BILATERAL_COLOR = 75      # Filter sigma in color space
DENOISE_BILATERAL_SPACE = 75      # Filter sigma in coordinate space
DENOISE_MORPHOLOGY_ITERATIONS = 1 # Number of morphological operations

# Contrast Enhancement (CLAHE)
CLAHE_CLIP_LIMIT = 2.0            # Contrast limit (higher = more contrast)
CLAHE_TILE_GRID_SIZE = (8, 8)    # Grid size for CLAHE

# Sharpening (Unsharp Mask)
SHARPEN_STRENGTH = 1.3            # Sharpening strength (1.0 = no sharpen, 2.0 = very sharp)
SHARPEN_SIGMA = 2.0               # Gaussian blur sigma for unsharp mask

# Super-Resolution
ENABLE_SR = True                  # Enable super-resolution upscaling
SR_MODEL_PATH = 'models/ESPCN_x4.pb'
SR_SCALE = 4                      # 4x upscaling

# Video Output Codec
VIDEO_CODEC = 'mp4v'              # 'mp4v' (H.264), 'XVID', 'MJPG'
VIDEO_BITRATE = None              # None = automatic, or specify (e.g., 8000)

# ============= QUALITY PRESETS =============

PRESETS = {
    'ultra_high': {
        'description': 'Maximum quality (slowest)',
        'scale_factor': 1.0,
        'denoise': True,
        'contrast': True,
        'sharpen': True,
        'sharpen_strength': 1.5,
        'sr_enabled': True,
    },
    'high': {
        'description': 'High quality (balanced)',
        'scale_factor': 1.0,
        'denoise': True,
        'contrast': True,
        'sharpen': True,
        'sharpen_strength': 1.3,
        'sr_enabled': True,
    },
    'balanced': {
        'description': 'Balanced quality and speed',
        'scale_factor': 0.75,
        'denoise': True,
        'contrast': True,
        'sharpen': True,
        'sharpen_strength': 1.0,
        'sr_enabled': False,
    },
    'fast': {
        'description': 'Fast processing (lower quality)',
        'scale_factor': 0.5,
        'denoise': True,
        'contrast': True,
        'sharpen': False,
        'sharpen_strength': 0.8,
        'sr_enabled': False,
    },
    'preview': {
        'description': 'Quick preview (fastest)',
        'scale_factor': 0.33,
        'denoise': False,
        'contrast': False,
        'sharpen': False,
        'sharpen_strength': 0.0,
        'sr_enabled': False,
    }
}

# ============= DEVICE SETTINGS =============

# GPU/CPU Selection
AUTO_GPU_DETECTION = True     # Automatically use GPU if available
FORCE_CPU = False             # Force CPU only

# Memory Optimization
BATCH_SIZE = 1               # Frames per batch (always 1 for video)
PIN_MEMORY = True            # Pin GPU memory (faster transfer)

# ============= LOGGING =============

VERBOSE = True               # Show detailed progress
SAVE_INTERMEDIATE = False    # Save intermediate processing stages (for debugging)
LOG_FILE = None             # None = stdout only, or 'logs/processing.log'

# ============= ADVANCED =============

# Color Space Processing
USE_LAB_FOR_CONTRAST = True  # Use LAB color space for CLAHE
PRESERVE_COLOR_ACCURACY = True

# Edge Detection
DETECT_EDGES = False         # Detect and enhance edges (experimental)
EDGE_DETECTION_THRESHOLD = 50

# Temporal Processing (for video sequences)
USE_OPTICAL_FLOW = False    # Reduce flicker using optical flow (very slow)
TEMPORAL_SMOOTHING = False  # Smooth between frames

# ============= HELPER FUNCTIONS =============

def get_preset(preset_name: str) -> dict:
    """Get configuration for a quality preset."""
    if preset_name not in PRESETS:
        print(f"[WARNING] Unknown preset '{preset_name}', using 'high'")
        return PRESETS['high'].copy()
    return PRESETS[preset_name].copy()

def print_presets():
    """Print all available presets."""
    print("\nAvailable Quality Presets:")
    print("-" * 60)
    for name, config in PRESETS.items():
        print(f"  {name:12} - {config['description']}")
        print(f"    Scale: {config['scale_factor']:.2f}, "
              f"Denoise: {config['denoise']}, "
              f"Sharpen: {config['sharpen']:.1f}x, "
              f"SR: {config['sr_enabled']}")
    print("-" * 60)

if __name__ == '__main__':
    print_presets()
