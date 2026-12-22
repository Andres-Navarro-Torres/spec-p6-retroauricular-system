# Packet Format and Data Batching

## Overview
Transmitting a wireless packet for every single sensor reading (50 times per second) is inefficient and reduces battery life due to radio overhead. To optimize throughput and power consumption, the SPEC-P6 Sensor Nodes batch multiple samples before transmitting each ESP-NOW payload.

## Batching Strategy
- **Target Sampling Rate:** 50 Hz (1 sample every 20 ms).
- **Batch Size:** 5 samples per wireless packet (`SAMPLES_PER_PACKET = 5`).
- **Transmission Rate:** ~10 packets per second (10 Hz) at 12 dBm (`ESPNOW_TX_POWER = 48`).

## ESP-NOW Payload Structure
The maximum payload size for ESP-NOW is 250 bytes. As defined in `firmware/common/common_definitions.h`, each packed telemetry payload (`struct_data_packet`) fits well within this limit (163 bytes total).

### 1. Packet Header (`struct_data_packet`)
- `sample_count` (`uint8_t`): Number of valid samples included in the batch (up to `SAMPLES_PER_PACKET = 5`).
- `battery_mv` (`uint16_t`): Measured LiPo battery voltage in millivolts (sampled via the 47 kΩ / 47 kΩ voltage divider on ADC pin `A0`).

*Note:* Node identity (`Slave1`, `Slave2`, `Slave3`) is resolved on the Coordinator (`firmware/coordinator/coordinator.ino`) directly from the sender's hardware MAC address (`info->src_addr`) matched against `slave1Address`, `slave2Address`, and `slave3Address` in `common_definitions.h`.

### 2. Sample Array (`struct_single_sample samples[5]`)
Each sample structure (32 bytes, packed) represents one 20 ms acquisition instant:
- `timestamp_us` (`uint64_t`): Microsecond-resolution relative device timestamp (`esp_timer_get_time()`).
- `red` (`uint32_t`): MAX30102 Red (660 nm) 18-bit raw photodetector count.
- `ir` (`uint32_t`): MAX30102 Infrared (880 nm) 18-bit raw photodetector count.
- `ax`, `ay`, `az` (`int16_t` × 3): MPU-6050 triaxial raw accelerometer counts.
- `gx`, `gy`, `gz` (`int16_t` × 3): MPU-6050 triaxial raw gyroscope counts.
- `instantaneousFs` (`float`): Instantaneous sampling frequency computed from consecutive sample intervals ($1 / \Delta t$).

### 3. Control & Status Packets
- **Command Packet (`struct_cmd_packet`):** Single `char command` broadcast by the Coordinator (`'1'` = start monitoring, `'0'` = stop, `'3'` = calibrate sensors).
- **Status Packet (`struct_status_packet`):** `char message[16]` returned by each Sensor Node upon calibration completion (`"CAL_OK"`).

Upon receiving each `struct_data_packet`, the Coordinator unpacks the 5 frames and streams them as comma-separated rows over UART at 921,600 baud to the Python acquisition suite (`spec_p6_acquisition_suite.py`).
