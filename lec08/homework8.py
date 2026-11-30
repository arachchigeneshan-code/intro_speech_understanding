
import numpy as np

def waveform_to_frames(waveform, frame_length, step):
    '''
    Chop a waveform into overlapping frames.
    '''
    frames = np.array([
        waveform[m:m+frame_length]
        for m in range(0, len(waveform)-frame_length, step)
    ])

    return frames


def frames_to_mstft(frames):
    '''
    Take the magnitude FFT of every row of the frames matrix.
    '''
    dft = np.fft.fft(frames, axis=1)

    return np.abs(dft)


def mstft_to_spectrogram(mstft):
    '''
    Convert magnitude short-time Fourier transform to decibels.
    '''
    clipped_mstft = np.maximum(0.001*np.amax(mstft), mstft)

    spectrogram = 20 * np.log10(clipped_mstft)

    return spectrogram

import numpy as np

def waveform_to_frames(waveform, frame_length, step):
    '''
    Chop a waveform into overlapping frames.
    '''
    frames = np.array([
        waveform[m:m+frame_length]
        for m in range(0, len(waveform)-frame_length, step)
    ])

    return frames


def frames_to_mstft(frames):
    '''
    Take the magnitude FFT of every row of the frames matrix.
    '''
    dft = np.fft.fft(frames, axis=1)

    return np.abs(dft)


def mstft_to_spectrogram(mstft):
    '''
    Convert magnitude short-time Fourier transform to decibels.
    '''
    clipped_mstft = np.maximum(0.001*np.amax(mstft), mstft)

    spectrogram = 20 * np.log10(clipped_mstft)

    return spectrogram
