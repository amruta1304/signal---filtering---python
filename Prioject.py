import numpy as np
import matplotlib.pyplot as plt

# Step 1: Generate time axis
t = np.linspace(0, 1, 500)

# Step 2: Generate clean signal (sine wave)
frequency = 5  # Hz
signal = np.sin(2 * np.pi * frequency * t)

# Step 3: Add noise
noise = np.random.normal(0, 0.5, signal.shape)
noisy_signal = signal + noise

# Step 4: Simple moving average filter
def moving_average(x, window_size):
    return np.convolve(x, np.ones(window_size)/window_size, mode='same')

filtered_signal = moving_average(noisy_signal, 20)

# Step 5: Plot results
plt.figure(figsize=(10,6))

plt.plot(t, signal, label='Original Signal')
plt.plot(t, noisy_signal, label='Noisy Signal', alpha=0.5)
plt.plot(t, filtered_signal, label='Filtered Signal', linewidth=2)

plt.title("Signal Processing: Noise Filtering")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()

plt.show()