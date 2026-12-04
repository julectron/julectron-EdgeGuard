# EDA Phase: Missing Values Analysis

## 1. Context & Personal Mental Model
During the EDA phase, I evaluated several standard missing value imputation methods (Mean, Median, ffill, bfill, Interpolation, KNN, Regression, Constant).

**Important Note:** The analysis below is based on my own mental model and physical reasoning. It is a theoretical analysis derived from studying the structural logic of the bearing, shaft, and motor, **NOT directly from standard BPFO/BPFI formulas.** I reached these calculations during my research on motor mechanics. 

Furthermore, the assumed vibration duration of 3 ms is a theoretical estimate, not a proven physical value. Ultimately, I just wanted to document the results of my own personal research and reasoning.

## 2. Physical Analysis & Sensitivity
Based on the actual CWRU motor specifications (approx. 1797 RPM):
- The shaft rotates at ~33.3 ms per revolution.
- **The ball set (cage) rotates at ~66.7 ms per revolution.** *(Important Note: This is the rotation of the ball set around the shaft, NOT the ball spinning around its own axis).*
- With 9 balls, the time between each ball passing a specific point on the outer race is ~7.4 ms.
- Assuming the fault impulse generates ~3 ms of vibration, there is still a ~4.4 ms gap before the next impulse.
- With our SPI sampling rate (1 ms), we capture multiple samples between each impulse, making 1 kHz perfectly suitable to capture the repeating pattern of the fault.

## 3. Engineering Conclusion
Missing data only critically affects the model if we lose more than a few consecutive samples. Since the CWRU dataset does not contain missing values, and we are not yet collecting live data, **I have decided to skip the missing value imputation step for now.** 

When live data is available, if imputation is ever needed, a forward-fill (using the last 4-6 samples) or mean imputation would be the most physically accurate approach based on this analysis.

## 4. Sampling Rate Justification
Based on Nyquist theorem and bearing fault frequencies, a 1 kHz sampling rate provides sufficient resolution to detect the required fault signatures for V1.0. Higher sampling rates (e.g., 12 kHz) will be considered for V2.0 with upgraded hardware.

**Note on V1.0 Constraints:** Choosing 1 kHz for V1.0 is a deliberate engineering decision driven by hardware limitations (specifically the ADXL345 SPI bandwidth). This pragmatic approach ensures the system functions reliably within its current constraints, while leaving room for future hardware upgrades.