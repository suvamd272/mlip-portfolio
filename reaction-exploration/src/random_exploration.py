import numpy as np
import matplotlib.pyplot as plt
from mock_potential import total_energy

np.random.seed(42)

n_samples = 2000

hh_distances = np.random.uniform(0.5, 3.0, n_samples)
h1_z = np.random.uniform(0.8, 3.0, n_samples)
h2_z = np.random.uniform(0.8, 3.0, n_samples)

energies = np.array([
    total_energy(d, z1, z2)
    for d, z1, z2 in zip(hh_distances, h1_z, h2_z)
])

data = np.column_stack([hh_distances, h1_z, h2_z, energies])
np.savetxt(
    "results/random_samples.dat",
    data,
    header="hh_distance h1_z h2_z energy"
)

threshold = np.percentile(energies, 5)
low_idx = energies <= threshold
low_energy_data = data[low_idx]

np.savetxt(
    "results/low_energy_samples.dat",
    low_energy_data,
    header="hh_distance h1_z h2_z energy"
)

plt.figure(figsize=(6,4))
plt.scatter(hh_distances, energies, s=8, alpha=0.5)
plt.xlabel("H-H distance")
plt.ylabel("Energy (arb. units)")
plt.title("Random reaction exploration")
plt.tight_layout()
plt.savefig("results/random_exploration.png", dpi=200)

print(f"Saved all samples: results/random_samples.dat")
print(f"Saved low-energy samples: results/low_energy_samples.dat")
print(f"Low-energy threshold: {threshold:.4f}")
print("Saved: results/random_exploration.png")
