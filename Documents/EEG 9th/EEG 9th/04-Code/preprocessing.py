"""EEG preprocessing pipeline: filter → re-reference → ICA → epoch."""

import mne
from mne.preprocessing import ICA, create_eog_epochs


def preprocess(raw_path, line_freq=60, output_path=None):
    raw = mne.io.read_raw(raw_path, preload=True)

    raw.filter(l_freq=0.5, h_freq=45.0, fir_design="firwin")
    raw.notch_filter(freqs=line_freq)

    raw.set_eeg_reference("average", projection=False)

    ica = ICA(n_components=20, method="fastica", random_state=97, max_iter="auto")
    ica.fit(raw)

    eog_indices, _ = ica.find_bads_eog(raw)
    muscle_indices, _ = ica.find_bads_muscle(raw)
    ica.exclude = list(set(eog_indices + muscle_indices))
    ica.apply(raw)

    epochs = mne.make_fixed_length_epochs(raw, duration=2.0, preload=True)

    if output_path:
        epochs.save(output_path, overwrite=True)

    return epochs


if __name__ == "__main__":
    import sys

    preprocess(sys.argv[1], output_path=sys.argv[2] if len(sys.argv) > 2 else None)
