# Engineering Log

## Project Architecture Overview & Recent Progress

I have mentally divided the EdgeGuard project into four main pillars:
1. **Embedded System Pipeline (Data Acquisition to Preprocessing)**
2. **Real-Time Operating System (RTOS) Architecture**
3. **TinyML Model Training (Python) & C++ Weight Extraction**
4. **Real-World Data Collection & Dataset Engineering** (The last two are complementary).

### Current Status:
- **RTOS Architecture:** The overall architecture is designed, though some refinements are still pending.
- **Embedded System Design:** Peripherals are configured. The buffer size is strictly calculated to synchronize with the SPI sampling rate, avoid CPU interference, and maintain a valid window size for FFT.
- **Code Implementation:** The sensor read function, DMA callbacks, and prototypes are defined.

## Architectural Principles: Preprocessing Order

I gained valuable insights regarding the Preprocessing Pipeline. I had to carefully analyze and determine the correct sequence for:
- DC Offset removal
- Windowing (Hann)
- FFT implementation

Establishing these core principles is critical because the wrong order directly impacts the quality of time-domain and frequency-domain features, ultimately affecting the accuracy of the decision engine. This phase required deep architectural analysis to ensure system reliability. I adopted a precision-oriented and perfectionist approach here, which is necessary for this specific stage. As a result, I fell slightly behind on GitHub updates for a few days.

## Update on Embedded Firmware

The DSP Pipeline (Data Acquisition, Preprocessing, and Feature Extraction) is now fully implemented. You can review the complete source code here:
- [Embedded Firmware Code](firmware/embedded_firmware.c)

---

## Day 24: Facing the Train-Serve Skew Challenge

Today, according to the project routine, I was supposed to work on the data formatting and integration phase. I evaluated four main methods for this:
- `np.asarray()`: Converting to a NumPy array.
- `reshape()`: Changing the array shape without changing its data.
- `ravel()`: Flattening the array to one dimension.
- `astype()`: Changing the data type.

The goal was to inspect the data characteristics and select the best method. But then, I hit a significant roadblock that I hadn't paid close attention to before: 

**The Core Problem:**
- The CWRU dataset sampling rate is **12 kHz**.
- My embedded pipeline is designed for **1 kHz**.
- Moreover, I suspect the ADXL345 sensor (with our current SPI configuration) might not even support sampling at 12 kHz.

Right now, I still don't know what exactly to do. Which method to choose or whether to continue with the current approach is not clear yet. I need more time to analyze and think about it.

This is a real engineering challenge. However, I will eventually solve it. This will be a valuable experience for me, and I hope others can learn from it too.

**Update:** I successfully documented the detailed motor kinematics and the engineering justification for the 1 kHz sampling rate in the - [EDA: Missing Values Analysis](docs/eda-missing-values-analysis.md) file.

## Engineering Lesson
We must remember that encountering problems is a natural part of the design path. Not giving up and continuing forward is the key to success.

Just like right now: I was frustrated and upset, but I accepted that the problem exists, and I am determined to solve it.

---
*Why I am documenting this:* I am sharing this to ensure my documentation reflects genuine experience and architectural reasoning, rather than copied tutorials. I hope this helps others navigating the same path. The embedded system design phase is nearing completion and will be published soon.