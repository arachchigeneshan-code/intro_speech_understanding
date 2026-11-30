
import numpy as np

def waveform_to_frames(waveform, frame_length, step):
    '''
    Chop a waveform into overlapping frames.
    '''
    num_frames = 1 + (len(waveform) - frame_length) // step

    frames = np.zeros((num_frames, frame_length))

    for i in range(num_frames):
        start = i * step
        end = start + frame_length
        frames[i, :] = waveform[start:end]

    return frames


def frames_to_mstft(frames):
    '''
    Take the magnitude FFT of every row of the frames matrix.
    '''
    mstft = np.abs(np.fft.fft(frames, axis=1))

    return mstft


def mstft_to_spectrogram(mstft):
    '''
    Convert magnitude short-time Fourier transform to decibels.
    '''
    threshold = 0.001 * np.amax(mstft)

    mstft = np.maximum(threshold, mstft)

    spectrogram = 20 * np.log10(mstft)

    return spectrogram
