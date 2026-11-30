# EDA Phase: Outlier Handling Strategy

## 1. Context & Objective
During the Exploratory Data Analysis (EDA) phase, I started evaluating different statistical methods for outlier detection. I looked into IQR, Z-Score, Modified Z-Score, Isolation Forest, Local Outlier Factor (LOF), and DBSCAN.

## 2. The Challenge: Data Quality vs. Physical Anomaly
The main goal of the EdgeGuard project is to detect **Physical Anomalies** (real motor faults). 

I initially chose the **IQR method** because it's robust. But then I realized a serious problem: IQR might see a huge vibration spike (which is actually the signature of a severe fault) as a statistical outlier and delete it. If I lose those spikes, the AI model will never learn what a real fault looks like.

## 3. Exploring Domain-Specific Thresholding
To fix this, I came up with my own thresholding idea based on the physical limits of the motor. But I soon realized this wouldn't work universally, because vibration levels are completely different from one motor to another.

## 4. My Final Engineering Decision
**I decided not to define or remove outliers at this stage.** 

In fault detection, those huge spikes are the most valuable data we have. Removing them would just make the model blind. 

**Conclusion:** 
Sometimes, a standard algorithmic step might not fit the project's goals. Here, I chose to keep the data raw to ensure the AI model learns from the true physical behavior of the motor


⚠️Note: 

Ignoring this stage does not mean ignoring outliers throughout the entire project.