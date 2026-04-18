# Astro Reaction Exploration with ML Potential (Toy Project)

This is a toy astrochemistry-inspired project for exploring grain-surface reactions with a simple machine-learned-style interatomic potential workflow.

## Motivation
Grain-surface reactions in astrochemistry often occur on complex silicate or icy surfaces, where direct DFT-based reaction exploration is expensive. This project demonstrates the logic of reaction exploration using a simplified potential.

## What this project does
- defines a toy H-H + surface interaction potential
- scans a reaction coordinate for H2 formation near a surface
- performs random exploration of configurations
- identifies low-energy candidate reactive structures

## Files
- `src/mock_potential.py` : toy potential
- `src/reaction_scan.py` : reaction coordinate scan
- `src/random_exploration.py` : random configuration exploration
- `src/analyze_low_energy.py` : analysis of low-energy structures

## Run
```bash
python3 src/reaction_scan.py
python3 src/random_exploration.py
python3 src/analyze_low_energy.py
