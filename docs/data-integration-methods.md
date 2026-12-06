## Day 24: Facing the Train-Serve Skew Challenge

Today, according to the project routine, I was supposed to work on the data formatting and integration phase. I evaluated four main methods for this:
- `np.asarray()`: Converting to a NumPy array.
- `reshape()`: Changing the array shape without changing its data.
- `ravel()`: Flattening the array to one dimension.
- `astype()`: Changing the data type.

The goal was to inspect the data characteristics and select the best method. But then, I hit a significant roadblock that I hadn't paid close enough attention to before: 

**The Core Problem:**
- The CWRU dataset sampling rate is **12 kHz**.
- My embedded pipeline is designed for **1 kHz**.
- Moreover, I suspect the ADXL345 sensor (with our current SPI configuration) might not even support sampling at 12 kHz.

## Conclusion & Current Strategy
After evaluating the four methods, the integration pipeline will use a combination of them:
1. **`np.asarray()`**: To load the `.mat` signals into NumPy arrays.
2. **`ravel()`**: To flatten the signal into a continuous 1D stream.
3. **`reshape(-1, 128)`**: To segment the continuous stream into windows of 128 samples.
4. **`astype(np.float32)`**: To ensure compatibility with the TinyML framework.

This approach will be implemented after the Anti-Aliasing filter and the downsampling steps are completed.

This is a real engineering challenge. However, I will eventually solve it. This will be a valuable experience for me, and I hope others can learn from it too.

**Engineering Lesson:**
We must remember that encountering problems is a natural part of the design path. Not giving up and continuing forward is the key to success.

Just like right now: I was frustrated and upset, but I accepted that the problem exists, and I am determined to solve it.