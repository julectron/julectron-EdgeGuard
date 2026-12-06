# Filtering Strategy (Anti-Aliasing)

## Objective
The raw CWRU dataset is sampled at 12 kHz, but our embedded hardware pipeline operates at 1 kHz. To train the AI model on data that accurately represents the hardware, we need to downsample the data to 1 kHz. 

But to do this safely, we first need a **Low-Pass Anti-Aliasing Filter** to remove high-frequency noise and prevent aliasing.

## Filter Specifications
- **Structure:** IIR (Infinite Impulse Response)
- **Order:** 4 (Chosen as a balance to sufficiently attenuate the signal without causing numerical instability).
- **Response Type:** Butterworth (Default in the `butter` function).
- **Cutoff Frequency:** 450 Hz
- **Transition Bandwidth:** 50 Hz (Between the 450 Hz cutoff and the 500 Hz Nyquist limit).
- **Sampling Rate (fs):** 12000 Hz (Native CWRU rate).
- **Implementation Method:** `sosfilt` (One-directional filtering to mimic the real-time behavior of the STM32 hardware).

## Why is fs = 12 kHz in this filter?
Since we will define an Order-1 filter in the Python preprocessing phase (to match the embedded C++ pipeline for better quality), we don't want the system to suddenly jump and cause a frequency error. 

So, we do it in two steps:
1. **Anti-Aliasing (Now):** We keep `fs = 12 kHz`. Once the frequencies above 450 Hz are attenuated, we can safely reduce the rate.
2. **Preprocessing (Later):** We will downsample the rate to 1 kHz and apply the second filter (Order 1).

This way, before training the model, we have matched the 12 kHz to 1 kHz transition very smoothly.

## Final Review Note
Of course, when the project is finally complete and we do the final review, we will check the quality of these filters. If the results are not what we expect, this filter architecture might change.