from scipy.signal import butter, sosfilt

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

filtered_data = sosfilt(sos, data)