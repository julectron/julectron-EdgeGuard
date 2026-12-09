# Data Integration Strategy

## Objective
To integrate and format the CWRU dataset into a unified structure for the upcoming preprocessing and TinyML phases. This phase is critical because the dataset's native sampling rate differs from our embedded hardware.

## Core Methods Evaluated
To format the data correctly, I evaluated four main methods:
1. **`np.asarray()`**: Converts lists or structures into NumPy arrays.
2. **`reshape()`**: Changes the shape of the array without altering the data.
3. **`ravel()`**: Flattens a multi-dimensional array into a continuous 1D stream.
4. **`astype()`**: Casts the array elements to a specific data type.

## The Train-Serve Skew Challenge
While planning the integration, I discovered a significant roadblock: the CWRU dataset is sampled at **12 kHz**, while our embedded pipeline is designed for **1 kHz**. Using raw data directly would cause a frequency mismatch (Train-Serve Skew), confusing the AI model.

## Final Strategy & Pipeline
To solve this, the integration pipeline will use a combination of methods after applying the Anti-Aliasing filter and downsampling the data to 1 kHz:
1. **`np.asarray()`**: To load the `.mat` signals.
2. **`ravel()`**: To flatten the signal into a continuous 1D stream.
3. **`reshape(-1, 128)`**: To segment the stream into windows of 128 samples.
4. **`astype(np.float32)`**: To ensure compatibility with the TinyML framework.

## Implementation
All the required parameters for this process (File Format, Data Key, Source/Target Sampling Rates, Downsample Factor, Window Size, Step Size, Data Types, and Class Labels) have been defined and documented in the code:
- [Data Integration Code (Python)](../python/data_integration.py)