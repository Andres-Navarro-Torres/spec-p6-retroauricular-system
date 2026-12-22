# Hardware Design Files

## Overview
This directory contains the electronic design and manufacturing files required to fabricate and assemble the SPEC-P6 Sensor Node custom PCB.

## PCB Specifications
- **Dimensions:** 27.53 mm × 22.07 mm
- **Layers:** 2-layer rigid FR4
- **Thickness:** 1.6 mm
- **Solder Mask:** Black

## Assembly Strategy (PCBA)
The PCB is designed for a hybrid assembly approach to minimize automated manufacturing costs:
1. **Bottom Layer (SMT):** All surface-mount components (MAX30102, MPU6050, 1.8 V and 3.3 V LDO regulators, PCA9306 level translator, and passives) are placed on the bottom layer for single-sided automated pick-and-place assembly (e.g., JLCPCB SMT Service).
2. **Top Layer (Manual/THT):** The top layer is reserved for the Seeed Studio XIAO ESP32-C6 microcontroller (castellated pads), battery power pins, and optional tactile pushbutton pads (D7 / PB09, omitted in the standard assembly).

## Files Included
- `SPEC-P6_Schematic.pdf`: Complete electronic circuit schematic of the SPEC-P6 sensor node (English).
- `SPEC-P6_node.zip`: PCB fabrication package containing RS-274X Gerber and Excellon drill files ready for PCB manufacturing.
- `SPEC-P6_BOM.xlsx`: Complete Bill of Materials with LCSC part numbers and cost breakdowns for a single sensor node (US$39.78) and the full multisite system (US$128.34).
- `BOM_JLCPCB.xlsx`: Assembly BOM formatted for JLCPCB SMT service.
- `Pick_and_Place.xlsx`: Component placement coordinates (CPL) formatted for automated SMT assembly.
