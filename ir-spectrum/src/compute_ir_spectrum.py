import numpy as np
import matplotlib.pyplot as plt

def autocorrelation(x):
    x = x - np.mean(x)
    corr = np.correlate(x, x, mode="full")
    corr = corr[corr.size // 2:]
    return corr / corr[0]

data = np.loadtxt("results/dipole_signal.dat", skiprows=1)

time = data[:, 0]
mu_x = data[:, 1]
mu_y = data[:, 2]
mu_z = data[:, 3]

dt = time[1] - time[0]  # fs

acf_x = autocorrelation(mu_x)
acf_y = autocorrelation(mu_y)
acf_z = autocorrelation(mu_z)

acf_total = (acf_x + acf_y + acf_z) / 3.0

# FFT of autocorrelation
fft_vals = np.fft.rfft(acf_total)
freq = np.fft.rfftfreq(len(acf_total), d=dt)

intensity = np.abs(fft_vals)

# Save numeric data
out = np.column_stack([freq, intensity])
np.savetxt("results/ir_spectrum.dat", out, header="frequency_arb intensity")

# Plot ACF
plt.figure(figsize=(6,4))
plt.plot(time[:len(acf_total)], acf_total)
plt.xlabel("Time lag (fs)")
plt.ylabel("Normalized autocorrelation")
plt.title("Dipole autocorrelation")
plt.tight_layout()
plt.savefig("results/dipole_acf.png", dpi=200)

# Plot IR-like spectrum
plt.figure(figsize=(6,4))
plt.plot(freq, intensity)
plt.xlim(0, 0.2)
plt.xlabel("Frequency (arb. units)")
plt.ylabel("Intensity")
plt.title("Toy IR-like spectrum")
plt.tight_layout()
plt.savefig("results/ir_spectrum.png", dpi=200)

print("Saved: results/ir_spectrum.dat")
print("Saved: results/dipole_acf.png")
print("Saved: results/ir_spectrum.png")
