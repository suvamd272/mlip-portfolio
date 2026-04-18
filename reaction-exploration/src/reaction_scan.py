import numpy as np
import matplotlib.pyplot as plt
from mock_potential import total_energy

distances = np.linspace(0.4, 3.0, 200)
h1_z = 1.5
h2_z = 1.5

energies = [total_energy(d, h1_z, h2_z) for d in distances]

np.savetxt(
    "results/reaction_scan.dat",
    np.column_stack([distances, energies]),
    header="hh_distance energy",
)

plt.figure(figsize=(6,4))
plt.plot(distances, energies)
plt.xlabel("H-H distance")
plt.ylabel("Energy (arb. units)")
plt.title("Toy reaction coordinate scan: H + H -> H2 near surface")
plt.tight_layout()
plt.savefig("results/reaction_scan.png", dpi=200)
print("Saved: results/reaction_scan.dat")
print("Saved: results/reaction_scan.png")
