FILE_FORMAT = "mat"
DATA_KEY = "DE_time"

SOURCE_FS = 12000
TARGET_FS = 1000
DOWNSAMPLE_FACTOR = 12

WINDOW_SIZE = 128
STEP_SIZE = 128

ARRAY_TYPE = np.ndarray
DATA_TYPE = np.float32

LABELS = {
    "Normal": 0,
    "Inner_race": 1,
    "Outer_race": 2,
    "Ball": 3
}