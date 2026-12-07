
import numpy as np

def major_chord(f, Fs):
    '''
    Generate a one-half-second major chord.
    '''
    t = np.arange(int(0.5 * Fs)) / Fs

    root = np.sin(2 * np.pi * f * t)

    third_frequency = f * (2 ** (4 / 12))
    third = np.sin(2 * np.pi * third_frequency * t)

    fifth_frequency = f * (2 ** (7 / 12))
    fifth = np.sin(2 * np.pi * fifth_frequency * t)

    x = root + third + fifth

    return x


def dft_matrix(N):
    '''
    Create a DFT transform matrix of size N.
    '''
    W = np.zeros((N, N), dtype=complex)

    for k in range(N):
        for n in range(N):
            W[k, n] = (
                np.cos(2 * np.pi * k * n / N)
                - 1j * np.sin(2 * np.pi * k * n / N)
            )

    return W


def spectral_analysis(x, Fs):
    '''
    Find the three loudest frequencies in x.
    '''
    N = len(x)

    spectrum = np.fft.rfft(x)
    frequencies = np.fft.rfftfreq(N, d=1/Fs)

    magnitude = np.abs(spectrum)

    # Ignore the zero frequency (DC component)
    magnitude[0] = 0

    # Find the three strongest frequency components
    indices = np.argpartition(magnitude, -3)[-3:]

    # Convert the selected indices into frequencies
    loudest_frequencies = frequencies[indices]

    # Sort frequencies from lowest to highest
    loudest_frequencies = np.sort(loudest_frequencies)

    f1, f2, f3 = loudest_frequencies

    return f1, f2, f3


# Test the functions

Fs = 8000
f = 440

x = major_chord(f, Fs)

print("Waveform length:", len(x))

W = dft_matrix(4)
print("DFT Matrix:")
print(W)

f1, f2, f3 = spectral_analysis(x, Fs)

print("Three loudest frequencies:")
print(f1, f2, f3)

