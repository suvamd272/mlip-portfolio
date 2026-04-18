# Astrochemical Reaction Exploration and IR Spectroscopy with ML-Inspired Potentials (Toy Model)

## Overview

In this project, I developed a simplified, ML-inspired workflow to explore reaction dynamics and compute IR-like spectra for systems relevant to astrochemical grain-surface chemistry.

The goal was to mimic, at a conceptual level, how machine learning interatomic potentials (MLIPs) can be used to study chemical reactions on complex surfaces such as silicate dust grains found in interstellar environments.

This repository combines:
- Reaction exploration using a toy interatomic potential
- Configuration sampling and identification of low-energy reactive structures
- IR spectrum estimation from time-dependent dipole signals

---

## Motivation

Grain-surface chemistry plays a crucial role in astrochemistry, especially in the formation of complex organic molecules in interstellar space. However:

- Realistic surfaces (e.g., amorphous silicates, water ice) are structurally complex
- First-principles methods like density functional theory (DFT) are computationally expensive for large systems
- Reaction exploration in such environments becomes extremely challenging

To address this, modern approaches use machine learning interatomic potentials (MLIPs) trained on DFT data to:
- Accelerate simulations
- Explore configurational space efficiently
- Identify reaction pathways and products

This project is a toy implementation of that philosophy, focusing on the workflow rather than high-fidelity physics.

---

## What I implemented

### 1. Toy Interatomic Potential

I implemented a simplified potential combining:
- A Morse-like potential for H–H interactions (bond formation and breaking)
- A weak attractive interaction with a model surface

This serves as a stand-in for a trained ML interatomic potential.

---

### 2. Reaction Coordinate Exploration

I performed a systematic scan of the H–H distance to:
- Evaluate the energy profile
- Identify the equilibrium bond distance
- Understand the qualitative reaction pathway for H₂ formation near a surface

This mimics how reaction coordinates are analyzed using MLIPs.

---

### 3. Random Configuration Sampling

To emulate reaction exploration:

- Random configurations of atoms near a surface were generated
- Energies were evaluated using the toy potential
- Low-energy configurations were identified as candidates for reactive events

This demonstrates the concept of exploring configurational space to discover possible reactions without explicitly defining reaction pathways.

---

### 4. Identification of Reactive Structures

Using simple geometric criteria (e.g., bond distance thresholds), I:
- Detected likely bond formation events
- Quantified the number of reactive configurations
- Analyzed structural features of low-energy states

---

### 5. IR-like Spectrum Calculation

I implemented a basic spectroscopy workflow:

1. Generated a time-dependent dipole signal (synthetic MD-like trajectory)
2. Computed the dipole autocorrelation function
3. Applied Fourier transform to obtain an IR-like spectrum

This reflects how vibrational spectra are computed from molecular dynamics simulations using ML potentials.

---

## Project Structure

astro_project/
├── src/
│   ├── mock_potential.py
│   ├── reaction_scan.py
│   ├── random_exploration.py
│   ├── analyze_low_energy.py
│   ├── generate_dipole_signal.py
│   └── compute_ir_spectrum.py
│
├── results/
│   ├── reaction_scan.png
│   ├── random_exploration.png
│   ├── ir_spectrum.png
│   └── data files
│
└── README.md

---

## How to run

# Reaction exploration
python src/reaction_scan.py
python src/random_exploration.py
python src/analyze_low_energy.py

# IR spectrum workflow
python src/generate_dipole_signal.py
python src/compute_ir_spectrum.py

---

## Key Results

- Energy profiles for H₂ formation near a surface
- Identification of low-energy configurations from random sampling
- Detection of likely reactive (bond-forming) structures
- IR-like spectrum obtained from dipole autocorrelation

---

## Key Takeaways

- Reaction exploration can be performed without predefined pathways by sampling configuration space
- Even simple potentials can capture qualitative chemical behavior
- ML-inspired workflows enable efficient exploration of complex systems
- Spectroscopic observables (IR spectra) can be derived from atomistic simulations

---

## Limitations

This is a toy model, and several approximations are made:

- No real DFT data is used
- The interatomic potential is not learned (hand-crafted)
- No true molecular dynamics integration is performed
- Dipole signals are synthetic, not computed from atomic charges
- Units are not physically calibrated

---

## Future Improvements

This workflow can be extended into a realistic research pipeline by:

- Training a GNN-based MLIP (e.g., NequIP) on DFT data
- Using realistic silicate or ice surfaces
- Implementing automated reaction discovery methods
- Running actual molecular dynamics simulations
- Computing physically accurate IR spectra and comparing with experiments

---

## Relevance to Astrochemistry

This project demonstrates the conceptual workflow required to:

- Study grain-surface reactions in interstellar environments
- Model formation pathways of complex organic molecules
- Connect atomistic simulations with spectroscopic observables

---

## Author

Suvam Kumar Das 

University of Zurich  

Focus: Machine Learning Interatomic Potentials, Atomistic Simulations, Reaction Dynamics
