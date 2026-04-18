import numpy as np

data = np.loadtxt("results/ir_spectrum.dat", skiprows=1)
freq = data[:, 0]
inten = data[:, 1]

# simple top peaks
idx = np.argsort(inten)[-10:][::-1]

print("Top spectral peaks:")
for i in idx:
    print(f"freq = {freq[i]:.6f}, intensity = {inten[i]:.6f}")
