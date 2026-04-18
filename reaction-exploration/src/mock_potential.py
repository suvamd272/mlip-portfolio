import numpy as np

def morse_potential(r, D_e=4.5, a=1.8, r_e=0.74):
    """
    Simple Morse potential for H-H bond (toy model).
    Returns energy in arbitrary units.
    """
    return D_e * (1 - np.exp(-a * (r - r_e)))**2 - D_e

def surface_interaction(z, strength=0.15, z0=1.5):
    """
    Weak attractive interaction with a toy surface.
    z = height above surface.
    """
    return -strength * np.exp(-((z - z0)**2) / 0.5)

def total_energy(hh_distance, h1_z, h2_z):
    """
    Total toy energy = H-H bond + two atom-surface interactions.
    """
    e_bond = morse_potential(hh_distance)
    e_surface = surface_interaction(h1_z) + surface_interaction(h2_z)
    return e_bond + e_surface
