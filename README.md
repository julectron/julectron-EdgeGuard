# Julectron EdgeGuard 
<img width="400" alt="mypic" src="https://github.com/user-attachments/assets/ba7c9747-32a3-4847-a806-ab6905b1f50a" />

## Overview
A Real-Time Intelligent Motor Condition Monitoring System with Embedded Anomaly Detection. Designed for predictive maintenance of electric motors using STM32, FreeRTOS, and Edge AI.

## Project Status
- **Phase 0 (Completed):** Motor Basics, Data Analysis & DSP Pipeline Design.
- **Phase 1 (In Progress):** TinyML Model Development (Data Integration & Filtering Completed, Moving to Feature Extraction).
- **Upcoming:** Hardware deployment and final validation.

## System Architecture (In Progress)
1. **Sensing:** ADXL345 (Digital 3-axis Accelerometer via SPI)
2. **Data Transfer:** SPI + DMA
3. **Processing:** CMSIS-DSP (FFT, Feature Extraction)
4. **Decision Engine:** Rule-Based (V1.0) -> TinyML (V2.0)

## Roadmap
- **Phase 0:** Motor Basics, DSP Pipeline & Hardware Config (Completed)
- **Phase 1:** Data Engineering & TinyML Model Training (In Progress)
- **Phase 2:** Hardware Deployment, Testing & Final V1.0 Release (Upcoming)

## Engineering Challenges & Decisions
During the project, we encountered a major challenge due to the use of validated, real-world data. The CWRU dataset operates at 12 kHz, while our embedded pipeline is limited to 1 kHz due to sensor hardware constraints.

To solve this, I decided to proceed with V1.0 by bridging the gap between these two frequencies using filtering and downsampling. This approach brings three main benefits:
1. It allows us to deliver a functional, presentable prototype.
2. It provides me with a valuable experience full of engineering challenges.
3. It allows others to learn from this process and makes the project useful to the community.

*(Note: In V1.0, we matched the frequencies using a filter. In future versions, we will achieve a complete hardware-level frequency match.)*

## Author
**Morteza Ranjbar** (Founder of Julectron)
[GitHub Profile](https://github.com/julectron)
## Documentation
- [System Architecture & Block Diagram](docs/block-diagram.md)
- [Data Flow Diagram](docs/data-flow-diagram.md)
-  [RTOS Architecture & Synchronization](docs/rtos-architecture.md)
- [Embedded Firmware Code](docs/embedded-firmware.c)
- [Engineering Log](docs/engineering-log.md)
- [Firmware Specifications](docs/firmware-specifications.md)
- [Motor and Bearing Basics](docs/motor-and-bearing-basics.md)
- [My Journey (Reflections)](docs/my-journey.md)
- [Python Phase Report (Day 1)](docs/python-day1-report.md)
- [ML Architecture Design](docs/ml-architecture.md)
- [ML Pipeline Code (Python)](python/ml_pipeline.py)
- [RTOS Architecture Code](firmware/firmware/rtos_architecture.c)
- [EDA Outlier Handling Strategy](docs/eda-outlier.md)
- [EDA: Missing Values Analysis](docs/eda-missing-values-analysis.md)
- [Data Visualization Documentation](docs/data-visualization.md)
- [Data Visualization Code (Python)](python/data-visualization.py)
- [Data Integration Methods](docs/data-integration-methods.md)
- [Filtering Strategy](docs/filtering-strategy.md)
- [Anti-Aliasing Filter Code](python/anti_aliasing_filter.py)
- [Data Integration Code](python/data_integration.py)