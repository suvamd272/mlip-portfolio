import numpy as np

data = np.loadtxt("results/low_energy_samples.dat", skiprows=1)

if data.ndim == 1:
    data = data.reshape(1, -1)

hh = data[:, 0]
h1z = data[:, 1]
h2z = data[:, 2]
e = data[:, 3]

print("Number of low-energy structures:", len(data))
print("Minimum energy:", np.min(e))
print("Average H-H distance:", np.mean(hh))
print("Average H1 z:", np.mean(h1z))
print("Average H2 z:", np.mean(h2z))

reactive = hh < 0.9
print("Likely H2-formed structures:", np.sum(reactive))
