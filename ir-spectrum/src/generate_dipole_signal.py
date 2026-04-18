import numpy as np

np.random.seed(42)

n_steps = 5000
dt = 0.5  # fs

time = np.arange(n_steps) * dt

# Toy dipole components with vibrational frequencies + noise
mu_x = 0.8 * np.sin(2 * np.pi * time / 18.0) + 0.1 * np.random.randn(n_steps)
mu_y = 0.5 * np.sin(2 * np.pi * time / 32.0 + 0.7) + 0.1 * np.random.randn(n_steps)
mu_z = 0.3 * np.sin(2 * np.pi * time / 55.0 + 1.2) + 0.1 * np.random.randn(n_steps)

data = np.column_stack([time, mu_x, mu_y, mu_z])
np.savetxt("results/dipole_signal.dat", data, header="time_fs mu_x mu_y mu_z")

print("Saved: results/dipole_signal.dat")
