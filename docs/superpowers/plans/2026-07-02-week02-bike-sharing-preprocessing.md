# Week02 Bike Sharing Preprocessing Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the week-2 required outputs for a UCI Bike Sharing Dataset project: preprocessing code, cleaned/normalized/anonymized data, 7:2:1 train/validation/test splits, and documentation for Git iteration screenshots.

**Architecture:** Create an isolated project folder matching the Gitee repository name. Keep data preprocessing in `src/preprocess.py`, test behavior in `tests/test_preprocess.py`, and store generated CSV outputs under `data/processed` and `data/splits`.

**Tech Stack:** Python, pandas, numpy, unittest, Git/Gitee.

---

### Task 1: Project Skeleton

**Files:**
- Create: `week02-bike-sharing-data-analysis/README.md`
- Create: `week02-bike-sharing-data-analysis/.gitignore`
- Create: `week02-bike-sharing-data-analysis/requirements.txt`
- Create: `week02-bike-sharing-data-analysis/src/__init__.py`
- Create: `week02-bike-sharing-data-analysis/tests/__init__.py`

- [ ] **Step 1: Create a Python-oriented project skeleton**

Create folders for source, tests, raw data, processed data, split data, and docs.

- [ ] **Step 2: Add dependency list**

`requirements.txt` contains `pandas`, `numpy`, and `pytest`.

### Task 2: Preprocessing Tests

**Files:**
- Create: `week02-bike-sharing-data-analysis/tests/test_preprocess.py`
- Create: `week02-bike-sharing-data-analysis/src/preprocess.py`

- [ ] **Step 1: Write failing tests first**

Tests must cover: removing leakage columns, clipping outliers, min-max normalization, anonymizing date values, and producing 7:2:1 chronological splits.

- [ ] **Step 2: Run tests to verify failure**

Run: `python -m unittest discover -s tests`

Expected: tests fail because `src.preprocess` behavior is not implemented yet.

### Task 3: Preprocessing Pipeline

**Files:**
- Modify: `week02-bike-sharing-data-analysis/src/preprocess.py`

- [ ] **Step 1: Implement minimal code to pass tests**

Implement reusable functions for loading the selected hourly dataset, cleaning, normalization, anonymization, chronological splitting, and writing outputs.

- [ ] **Step 2: Run tests to verify success**

Run: `python -m unittest discover -s tests`

Expected: all tests pass.

### Task 4: Generate Required Data Outputs

**Files:**
- Generate: `week02-bike-sharing-data-analysis/data/processed/hour_cleaned.csv`
- Generate: `week02-bike-sharing-data-analysis/data/splits/train.csv`
- Generate: `week02-bike-sharing-data-analysis/data/splits/val.csv`
- Generate: `week02-bike-sharing-data-analysis/data/splits/test.csv`

- [ ] **Step 1: Copy raw dataset into project**

Copy `hour.csv`, `day.csv`, and `Readme.txt` from the downloaded UCI folder into `data/raw`.

- [ ] **Step 2: Run preprocessing script**

Run: `python src/preprocess.py`

Expected: processed and split CSV files are created.

### Task 5: Documentation

**Files:**
- Create: `week02-bike-sharing-data-analysis/README.md`
- Create: `week02-bike-sharing-data-analysis/docs/git_iteration_notes.md`

- [ ] **Step 1: Document project purpose and commands**

README explains dataset source, why `hour.csv` is used, preprocessing steps, output files, and run commands.

- [ ] **Step 2: Document Git screenshot requirements**

Git notes explain which commits and Gitee pages to screenshot for the hard deliverable.

### Task 6: Verification

**Files:**
- Verify all project files.

- [ ] **Step 1: Run tests**

Run: `python -m unittest discover -s tests`

Expected: all tests pass.

- [ ] **Step 2: Run preprocessing**

Run: `python src/preprocess.py`

Expected: the script completes and prints output paths plus split sizes.

- [ ] **Step 3: Check generated outputs**

Confirm `data/processed/hour_cleaned.csv`, `data/splits/train.csv`, `data/splits/val.csv`, and `data/splits/test.csv` exist.
