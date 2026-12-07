
import numpy as np

def VAD(waveform, Fs):
    '''
    Extract the segments that have energy greater than 10% of maximum.
    '''
    frame_length = int(0.025 * Fs)
    step = int(0.010 * Fs)

    frames = np.array([
        waveform[m:m+frame_length]
        for m in range(0, len(waveform)-frame_length+1, step)
    ])

    energy = np.sum(frames**2, axis=1)

    threshold = 0.1 * np.amax(energy)

    active = energy > threshold

    changes = np.diff(np.concatenate(([False], active, [False])).astype(int))

    starts = np.where(changes == 1)[0]
    ends = np.where(changes == -1)[0]

    segments = [
        waveform[start*step:min((end-1)*step+frame_length, len(waveform))]
        for start, end in zip(starts, ends)
    ]

    return segments


def segments_to_models(segments, Fs):
    '''
    Create a model spectrum from each segment.
    '''
    models = []

    frame_length = int(0.004 * Fs)
    step = int(0.002 * Fs)

    for segment in segments:

        preemphasized = segment[1:] - segment[:-1]

        frames = np.array([
            preemphasized[m:m+frame_length]
            for m in range(0, len(preemphasized)-frame_length+1, step)
        ])

        dft = np.fft.fft(frames, axis=1)

        mstft = np.abs(dft)

        low_frequency = mstft[:, :frame_length//2]

        clipped_mstft = np.maximum(
            0.001 * np.amax(low_frequency),
            low_frequency
        )

        spectrogram = 20 * np.log10(clipped_mstft)

        model = np.mean(spectrogram, axis=0)

        models.append(model)

    return models


def recognize_speech(testspeech, Fs, models, labels):
    '''
    Recognize speech by comparing cosine similarity.
    '''
    segments = VAD(testspeech, Fs)

    test_models = segments_to_models(segments, Fs)

    sims = np.zeros((len(models), len(test_models)))

    for i in range(len(models)):
        for j in range(len(test_models)):

            sims[i, j] = np.dot(models[i], test_models[j]) / (
                np.linalg.norm(models[i]) *
                np.linalg.norm(test_models[j])
            )

    test_outputs = [
        labels[np.argmax(sims[:, j])]
        for j in range(len(test_models))
    ]

    return sims, test_outputs

import numpy as np

def VAD(waveform, Fs):
    '''
    Extract the segments that have energy greater than 10% of maximum.
    '''
    frame_length = int(0.025 * Fs)
    step = int(0.010 * Fs)

    frames = np.array([
        waveform[m:m+frame_length]
        for m in range(0, len(waveform)-frame_length+1, step)
    ])

    energy = np.sum(frames**2, axis=1)

    threshold = 0.1 * np.amax(energy)

    active = energy > threshold

    changes = np.diff(np.concatenate(([False], active, [False])).astype(int))

    starts = np.where(changes == 1)[0]
    ends = np.where(changes == -1)[0]

    segments = [
        waveform[start*step:min((end-1)*step+frame_length, len(waveform))]
        for start, end in zip(starts, ends)
    ]

    return segments


def segments_to_models(segments, Fs):
    '''
    Create a model spectrum from each segment.
    '''
    models = []

    frame_length = int(0.004 * Fs)
    step = int(0.002 * Fs)

    for segment in segments:

        preemphasized = segment[1:] - segment[:-1]

        frames = np.array([
            preemphasized[m:m+frame_length]
            for m in range(0, len(preemphasized)-frame_length+1, step)
        ])

        dft = np.fft.fft(frames, axis=1)

        mstft = np.abs(dft)

        low_frequency = mstft[:, :frame_length//2]

        clipped_mstft = np.maximum(
            0.001 * np.amax(low_frequency),
            low_frequency
        )

        spectrogram = 20 * np.log10(clipped_mstft)

        model = np.mean(spectrogram, axis=0)

        models.append(model)

    return models


def recognize_speech(testspeech, Fs, models, labels):
    '''
    Recognize speech by comparing cosine similarity.
    '''
    segments = VAD(testspeech, Fs)

    test_models = segments_to_models(segments, Fs)

    sims = np.zeros((len(models), len(test_models)))

    for i in range(len(models)):
        for j in range(len(test_models)):

            sims[i, j] = np.dot(models[i], test_models[j]) / (
                np.linalg.norm(models[i]) *
                np.linalg.norm(test_models[j])
            )

    test_outputs = [
        labels[np.argmax(sims[:, j])]
        for j in range(len(test_models))
    ]

    return sims, test_outputs
