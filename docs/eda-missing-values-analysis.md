# EDA Phase: Missing Values Analysis

## 1. Context & Personal Mental Model
During the EDA phase, I evaluated several standard missing value imputation methods (Mean, Median, ffill, bfill, Interpolation, KNN, Regression, Constant).

**Important Note:** The analysis below is based on my own mental model and physical reasoning. I have not yet had the opportunity to fully prove this hypothesis with live hardware data. It is a theoretical analysis based on motor kinematics.

*Disclaimer: The numerical values in this analysis have been rounded for simplicity. Minor differences may exist in the exact calculations.*

## 2. Physical Analysis & Sensitivity
Instead of blindly applying an algorithm, I analyzed the physical behavior of the bearing:
- If the motor runs at 30 rev/sec, the ball set rotates at ~12 rev/sec.
- The shaft-to-ball-set frequency ratio is 18 rev/sec (approx. 55ms per shaft rev).
- The ball set cycle is ~83ms, meaning a ball passes a specific point every ~6.17ms.
- Since bearing wear generates vibration, any significant fault impulse occurs at a maximum rate of every 6ms.
- With our SPI sampling rate (1ms), we capture roughly 6 samples between each impulse. 

## 3. Engineering Conclusion
Missing data only critically affects the model if we lose more than 6 consecutive samples. Since the CWRU dataset does not contain missing values, and we are not yet collecting live data, **I have decided to skip the missing value imputation step for now.** 

When live data is available, if imputation is ever needed, a forward-fill (using the last 4-6 samples) or mean imputation would be the most physically accurate approach based on this analysis.