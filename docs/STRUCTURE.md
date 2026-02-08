# 📁 PROJECT STRUCTURE GUIDE

## Well-Organized Folder Structure

```
nightvision/
│
├── 📚 docs/                              [ALL DOCUMENTATION]
│   ├── START_HERE.txt                   ← BEGIN HERE
│   ├── QUICKSTART.md                    ← 5-minute intro
│   ├── FINAL_SETUP.md                   ← Complete setup
│   ├── README_HIGH_QUALITY.md           ← Full reference
│   ├── UPGRADE_SUMMARY.md               ← What's new
│   ├── STRUCTURE.md                     ← This file
│   ├── INDEX.md                         ← Doc index
│   ├── UPGRADE_COMPLETE.txt             ← Summary
│   └── COMPLETION_REPORT.txt            ← Report
│
├── 🔧 src/                              [SOURCE CODE]
│   ├── main.py                          ← Main processor
│   ├── batch_process.py                 ← Batch processing
│   ├── realtime_preview.py              ← Live preview tool
│   ├── test_installation.py             ← Verification
│   └── processors/
│       └── zero_dce_processor.py        ← Enhanced processor
│
├── ⚙️  config/                          [CONFIGURATION]
│   ├── config.py                        ← Settings & presets
│   └── settings.yaml                    ← (Optional) YAML config
│
├── 🤖 models/                           [PRE-TRAINED MODELS]
│   └── zero_dce/
│       ├── model.py                     ← Network architecture
│       ├── weights.pth                  ← Pre-trained weights
│       ├── __init__.py
│       └── __pycache__/
│
├── 📊 data/                             [DATA DIRECTORIES]
│   ├── inputs/
│   │   └── night.mp4                    ← Place your video here
│   └── outputs/
│       └── night_enhanced.mp4           ← Enhanced output video
│
├── 📦 SETUP & DEPENDENCIES
│   ├── requirements.txt                 ← Python packages
│   ├── setup.py                         ← (Optional)
│   └── .gitignore
│
└── 📁 OTHER
    ├── expense.py                       ← (Previous project)
    ├── .git/                            ← Git repository
    └── venv/                            ← Virtual environment

```

---

## 📖 Folder Descriptions

### 📚 `/docs/` - DOCUMENTATION

All guides, tutorials, and references in one place.

**Files:**

- `START_HERE.txt` - Visual entry point with overview
- `QUICKSTART.md` - Fast 5-minute introduction
- `FINAL_SETUP.md` - Detailed setup and usage guide
- `README_HIGH_QUALITY.md` - Complete technical documentation
- `UPGRADE_SUMMARY.md` - What's new in v2.0
- `INDEX.md` - Index of all documentation
- `UPGRADE_COMPLETE.txt` - Visual summary
- `COMPLETION_REPORT.txt` - Detailed report

**When to use:**

- First time? → `START_HERE.txt`
- Quick intro? → `QUICKSTART.md`
- Having issues? → `FINAL_SETUP.md`
- Full details? → `README_HIGH_QUALITY.md`

---

### 🔧 `/src/` - SOURCE CODE

All Python scripts for processing videos.

**Files:**

- `main.py` - Main video processing script
  - Load video from `data/inputs/`
  - Process frames with AI enhancement
  - Save to `data/outputs/`
  - Display live progress with percentage

- `batch_process.py` - Process multiple videos
  - Auto-detect videos in `data/inputs/`
  - Apply same settings to all
  - Save results with logging

- `realtime_preview.py` - Interactive preview tool
  - See enhancement live
  - Adjust parameters in real-time
  - Save frames at any quality

- `test_installation.py` - Installation verification
  - Test all dependencies
  - Verify GPU support
  - Check model availability
  - Run quick processing test

- `processors/` - Processing modules
  - `zero_dce_processor.py` - Enhanced Zero-DCE processor

**When to use:**

- Normal processing: `python src/main.py`
- Batch videos: `python src/batch_process.py`
- Live preview: `python src/realtime_preview.py`
- Verify setup: `python src/test_installation.py`

---

### ⚙️ `/config/` - CONFIGURATION

Settings and customizable parameters.

**Files:**

- `config.py` - All tunable parameters
  - Denoising strength
  - Contrast levels
  - Sharpening amount
  - Quality presets
  - Device settings
  - Logging options

**When to use:**

- Adjust enhancement strength? → Edit `config.py`
- Create new preset? → Add to `PRESETS` dict
- Change output format? → Modify `VIDEO_CODEC`

---

### 🤖 `/models/` - PRE-TRAINED MODELS

Deep learning model files.

**Structure:**

```
models/
└── zero_dce/              (Zero-DCE night vision model)
    ├── model.py           (Neural network architecture)
    ├── weights.pth        (Pre-trained weights ~50MB)
    ├── __init__.py
    └── __pycache__/
```

**Note:** `weights.pth` is required for processing. This is the pre-trained AI model that learned from thousands of night vision images.

---

### 📊 `/data/` - DATA DIRECTORIES

Input and output video files.

**Structure:**

```
data/
├── inputs/                (Place your videos here)
│   └── night.mp4          ← Your night vision video
│       └── (or any other video file)
│
└── outputs/               (Enhanced videos saved here)
    └── night_enhanced.mp4 ← AI-enhanced output
        └── (or batch results)
```

**Usage:**

1. Place your dark/night video in `data/inputs/night.mp4`
2. Run `python src/main.py`
3. Check result in `data/outputs/night_enhanced.mp4`

---

### 📦 ROOT FILES - SETUP & DEPENDENCIES

**Files:**

- `requirements.txt` - Python package dependencies
  - torch
  - torchvision
  - opencv-python
  - numpy

- `.gitignore` - Files to ignore in Git
- `.git/` - Git repository history

**Installation:**

```bash
pip install -r requirements.txt
```

---

## 🎯 QUICK FILE REFERENCE

| Need              | Location                          | Command                           |
| ----------------- | --------------------------------- | --------------------------------- |
| **Process video** | `src/main.py`                     | `python src/main.py`              |
| **Batch process** | `src/batch_process.py`            | `python src/batch_process.py`     |
| **Live preview**  | `src/realtime_preview.py`         | `python src/realtime_preview.py`  |
| **Verify setup**  | `src/test_installation.py`        | `python src/test_installation.py` |
| **Configuration** | `config/config.py`                | Edit in text editor               |
| **Documentation** | `docs/`                           | Read `.md` and `.txt` files       |
| **Input video**   | `data/inputs/night.mp4`           | Place video here                  |
| **Output video**  | `data/outputs/night_enhanced.mp4` | Check here after processing       |

---

## 🚀 TYPICAL WORKFLOW

```
1. Read documentation
   └─ docs/QUICKSTART.md

2. Place video
   └─ data/inputs/night.mp4

3. Verify installation
   └─ python src/test_installation.py

4. Process video
   └─ python src/main.py

5. Check output
   └─ data/outputs/night_enhanced.mp4
```

---

## 📊 DIRECTORY SIZE REFERENCE

| Folder           | Size        | Contents               |
| ---------------- | ----------- | ---------------------- |
| `/docs/`         | ~500 KB     | Documentation          |
| `/src/`          | ~100 KB     | Python scripts         |
| `/config/`       | ~50 KB      | Configuration          |
| `/models/`       | ~50-100 MB  | Zero-DCE model         |
| `/data/inputs/`  | Variable    | Your input video       |
| `/data/outputs/` | Variable    | Enhanced video         |
| **Total**        | ~100-200 MB | (Plus your video size) |

---

## 🔑 KEY FILES

### MOST IMPORTANT

- `src/main.py` - Main processing script
- `data/inputs/night.mp4` - Your video (must exist)
- `models/zero_dce/weights.pth` - AI model (must exist)
- `requirements.txt` - Dependencies

### IMPORTANT DOCS

- `docs/QUICKSTART.md` - Fast intro
- `docs/FINAL_SETUP.md` - Complete guide
- `config/config.py` - Settings

### USEFUL TOOLS

- `src/test_installation.py` - Verify setup
- `src/realtime_preview.py` - Live adjustment
- `src/batch_process.py` - Multiple videos

---

## ✅ SETUP CHECKLIST

- [ ] All folders exist
- [ ] `data/inputs/` is ready for video
- [ ] `models/zero_dce/weights.pth` exists
- [ ] `requirements.txt` exists
- [ ] `src/main.py` ready to run
- [ ] Documentation in `docs/`
- [ ] Configuration in `config/`

---

## 📝 NAMING CONVENTIONS

### Folders

- **Descriptive names** - `data/`, `src/`, `config/`, `models/`, `docs/`
- **Clear purposes** - Each folder has one main function
- **Organized structure** - Easy to find things

### Files

- **Main scripts** - `main.py`, `batch_process.py`, `realtime_preview.py`
- **Utilities** - `test_installation.py`
- **Documentation** - Clear `.md` and `.txt` files
- **Configuration** - `config.py`, `config.yaml`

---

## 🎓 BEST PRACTICES

✓ **DO:**

- Keep data separate from code (`/data/`)
- Keep docs organized (`/docs/`)
- Keep config in one place (`/config/`)
- Use descriptive names
- Follow the structure

✗ **DON'T:**

- Scatter files everywhere
- Mix data with code
- Use unclear names
- Create unnecessary folders
- Ignore the structure

---

## 🔍 FINDING THINGS

**Where is X?**

- Source code? → `/src/`
- Input video? → `/data/inputs/`
- Output video? → `/data/outputs/`
- Settings? → `/config/`
- Docs? → `/docs/`
- Model? → `/models/`

---

## 🚀 NEXT STEPS

1. **Understand structure**: Read this file
2. **Read docs**: Start with `docs/QUICKSTART.md`
3. **Place video**: Put in `data/inputs/night.mp4`
4. **Process**: Run `python src/main.py`
5. **Enjoy**: Check `data/outputs/night_enhanced.mp4`

---

**Version**: 2.0 (Well-Organized)
**Date**: February 2026
