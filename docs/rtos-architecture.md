# RTOS Architecture (In Development)

*Note on Architecture Refactoring:*
In the previous architecture, there were structural issues and a lack of organization. I decided to redesign the architecture in a more structured and standard way. This caused a slight delay in the daily routine of the EdgeGuard project, but resulted in a much more robust and defensible codebase.

Since I need to add new code daily, I currently have to replace the entire file rather than editing it, because piecemeal edits disrupt the overall order. Therefore, the **final detailed documentation will be written upon the completion of the RTOS architecture phase.**

---

## Code Implementation Status

The raw source code for the RTOS tasks, queues, and semaphores has been moved to the `firmware/` directory to maintain a clean separation between documentation and executable code. 

- **RTOS Implementation Source:** `firmware/rtos-architecture.c`

The conceptual architecture and design decisions will continue to be documented here, while the actual C code is organized within the firmware folder.
