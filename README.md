# SPEC-P6: An Open-Source, Modular, and Synchronized Wearable Sensor Platform

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22048826.svg)](https://doi.org/10.5281/zenodo.22048826)

![SPEC-P6 System Overview](figures/system_overview.png)

## Overview

SPEC-P6 is an open-source, reproducible, and modular wearable platform designed for simultaneous, multi-site acquisition of photoplethysmography (PPG) and inertial measurement unit (IMU) data. The system enables synchronized telemetry across multiple anatomical locations (specifically configured for the retroauricular region, wrist, and index finger) using a wireless star network architecture.

## System Architecture

The platform operates under a star network topology where a central Coordinator gathers data packets from multiple wearable Sensor Nodes via ESP-NOW and forwards them to a host computer through a high-speed serial link:

`PC (Python GUI) <-> Serial (921,600 baud) <-> Coordinator (ESP32) <-> ESP-NOW <-> Sensor Nodes (XIAO ESP32-C6)`

- **Sensor Node (Custom Hardware):** A compact custom PCB (27.53 mm × 22.07 mm) integrating a Seeed Studio XIAO ESP32-C6, a MAX30102 PPG sensor, an MPU6050 6-axis IMU, LDO voltage regulators (1.8 V and 3.3 V), a PCA9306 I2C logic-level translator, a 3.7 V, 80 mAh LiPo battery, and a power slide switch.
- **Coordinator (Functional Role):** A standard COTS ESP32 development board (ESP32 DevKit V1) running firmware that bridges wireless ESP-NOW telemetry to a serial stream. It also provides a hardware digital/TTL synchronization trigger (GPIO2) for deterministic time-alignment with external DAQ systems (e.g., BIOPAC MP36).

## Repository Structure

The repository is organized into the following directories:

- `/hardware/`: Custom PCB fabrication archive (`SPEC-P6_node.zip`), detailed Bills of Materials (`SPEC-P6_BOM.xlsx`, `BOM_JLCPCB.xlsx`), schematics (`SPEC-P6_Schematic.pdf`), and Pick-and-Place coordinates (`Pick_and_Place.xlsx`).
- `/mechanical/`: 3D-printable `.stl` enclosure files (`/mechanical/STL_Files/`) and FDM printing parameters (`mechanical/README.md`) for the retroauricular, wrist, and index finger enclosures.
- `/firmware/`: C++/Arduino FreeRTOS source code for the Sensor Nodes (`firmware/sensor_node/sensor_node.ino`), the Coordinator (`firmware/coordinator/coordinator.ino`), and shared MAC address and packet definitions (`firmware/common/common_definitions.h`).
- `/software/`: Python-based PyQt6 graphical acquisition suite (`software/acquisition_gui/spec_p6_acquisition_suite.py`), battery discharge logger (`software/battery_logger.py`), and dependency list (`software/acquisition_gui/requirements.txt`).
- `/figures/`: Hardware overview and reference figures.
- `/protocols/`: Markdown documentation describing acquisition, ESP-NOW communication, packet format, and hardware TTL synchronization procedures.
- `/data/`: Battery discharge characterization dataset (`SPEC_P6_BatteryDischarge.csv`).
- `/validation/`: Representative synchronized multisite validation recordings (`.csv` and `.acq`).

## Key Technical Specifications

- **Target Sampling Rate:** 50 Hz nominal for both PPG and IMU streams (microsecond-resolution device timestamps).
- **Wireless Protocol:** ESP-NOW at 12 dBm (`ESPNOW_TX_POWER = 48`), packaged in batches of 5 samples per transmission to optimize network bandwidth.
- **Concurrency:** FreeRTOS-based multitasking on the ESP32-C6 core for deterministic sensor polling and wireless transmission.
- **Battery Life:** 58.5 minutes of continuous multi-sensor transmission on a 3.7 V, 80 mAh LiPo cell (52.7 minutes above the 3.32 V LDO cutoff threshold).
- **Hardware Cost:** Approximately US$39.78 per sensor node; US$128.34 for the complete multisite platform (three nodes, coordinator, and cabling).

## Quick Start & Reproduction Guide

To deploy and operate the SPEC-P6 platform:

1. **Hardware Fabrication:** Order the 2-layer FR4 PCB and SMT bottom-side assembly using the archive and BOM files in `/hardware/`.
2. **Firmware Flashing:**
   - Update `masterAddress` and `slave1Address`–`slave3Address` in `firmware/common/common_definitions.h` with your boards' MAC addresses.
   - Flash `firmware/coordinator/coordinator.ino` onto your Coordinator ESP32 board.
   - Flash `firmware/sensor_node/sensor_node.ino` onto each XIAO ESP32-C6 sensor node.
3. **Mechanical Enclosures:** Print the 3D PLA enclosures located in `/mechanical/STL_Files/`. Refer to `mechanical/README.md` for Bambu Lab FDM slicing parameters.
4. **Software Execution:**
   - Install Python dependencies via `pip install -r software/acquisition_gui/requirements.txt`.
   - Run the acquisition suite from `software/acquisition_gui/` using `python spec_p6_acquisition_suite.py`.

## How to Cite

If you use SPEC-P6 in your academic research, please cite the accompanying manuscript and permanent Zenodo archive:

> Navarro-Torres, A., Rosas-Agraz, F., Ballesteros Ayala, C. S., Romo-Vázquez, R., Vélez-Pérez, H., & Guzmán-Quezada, E. (2026). *SPEC-P6: Development of an open-source wearable platform for multisite photoplethysmography and inertial sensing with external synchronization.* Manuscript submitted to *HardwareX* (Elsevier). Open-source repository: https://doi.org/10.5281/zenodo.22048826

See the `CITATION.cff` file for machine-readable citation metadata.

## License

To cover hardware, software, and documentation consistently with the accompanying *HardwareX* submission, this repository uses the following open-source licenses:

- **Hardware (`/hardware/`):** Licensed under the CERN Open Hardware Licence Version 2 – Strongly Reciprocal (**CERN-OHL-S v2**, https://ohwr.org/cernohl).
- **Software and Firmware (`/software/`, `/firmware/`):** Licensed under the [**MIT License**](LICENSE).
- **Documentation and CAD Models (`/mechanical/`, `/protocols/`):** Licensed under Creative Commons Attribution 4.0 International (**CC-BY-4.0**, https://creativecommons.org/licenses/by/4.0/).
