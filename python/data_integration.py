import numpy as np
import scipy.io as sio
from scipy.signal import butter, sosfilt

FILE_FORMAT = ".mat"
DATA_KEY = "DE_time"

SOURCE_FS = 12000
TARGET_FS = 1000
DOWNSAMPLE_FACTOR = 12

WINDOW_SIZE = 128
STEP_SIZE = 128

ARRAY_TYPE = np.ndarray
DATA_TYPE = np.float32

LABELS = {
    "normal": 0,
    "inner-race": 1,
    "outer-race": 2,
    "ball": 3
}

FILTER_TYPE = "Low-Pass"
FILTER_STRUCTURE = "IIR"
FILTER_ORDER = 4
CUTOFF_FREQUENCY = 450
TRANSITION_BANDWIDTH = 50
FS = 12000

sos = butter(
    N=FILTER_ORDER,
    Wn=CUTOFF_FREQUENCY,
    btype='lowpass',
    fs=FS,
    output='sos'
)

def load_single_data(file_path):
    mat_data = sio.loadmat(file_path)
    data = mat_data[DATA_KEY].flatten()
    data = data.astype(DATA_TYPE)
    filtered_data = sosfilt(sos, data)
    return filtered_data.astype(DATA_TYPE)

def downsample_data(data):
    return data[::DOWNSAMPLE_FACTOR].astype(DATA_TYPE)

def create_windows(data):
    windows = []
    for start in range(0, len(data) - WINDOW_SIZE + 1, STEP_SIZE):
        windows.append(data[start:start + WINDOW_SIZE])
    return np.array(windows, dtype=DATA_TYPE)

def load_dataset(file_paths):
    X = []
    y = []

    for file_path, (class_name, label) in zip(file_paths, LABELS.items()):
        data = load_single_data(file_path)
        data = downsample_data(data)
        windows = create_windows(data)

        X.extend(windows)
        y.extend([label] * len(windows))

    X = np.array(X, dtype=DATA_TYPE)
    y = np.array(y, dtype=np.int64)

    return X, y

if __name__ == "__main__":
    
    file_paths = [
        "normal/97.mat",
        "inner-race/105.mat",
        "outer-race/130.mat",
        "ball/118.mat"
    ]

    X, y = load_dataset(file_paths)

    print("X shape:", X.shape)
    print("y shape:", y.shape)