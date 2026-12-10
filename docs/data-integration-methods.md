# Data Integration Strategy

## Objective
To integrate and format the CWRU dataset into a unified structure for the upcoming preprocessing and TinyML phases. 

## Core Methods Evaluated
To format the data correctly, I evaluated four main methods:
- **`np.asarray()`**: Converts lists or structures into NumPy arrays.
- **`reshape()`**: Changes the shape of the array without altering the data.
- **`ravel()`**: Flattens a multi-dimensional array into a continuous 1D stream.
- **`astype()`**: Casts the array elements to a specific data type.

## The Train-Serve Skew Challenge
While planning the integration, I discovered a significant roadblock: the CWRU dataset is sampled at **12 kHz**, while our embedded pipeline is designed for **1 kHz**. Using raw data directly would cause a frequency mismatch, confusing the AI model.

## Final Architecture
The data integration phase is almost done. We calculated and designed the system architecture, and based on that, we defined the functions for loading and processing the data.

To make sure the system works continuously, we didn't just call the filter from outside. Instead, we defined it and applied it directly to the raw signal during the loading process. 

We also used `ravel` (flatten) and `reshape` (create_windows) to segment the data, labeled each window, and finally built the `X` and `y` arrays for training.

## Implementation
All the required parameters for this process have been defined and documented in the code:
- [Data Integration Code (Python)](../python/data_integration.py)