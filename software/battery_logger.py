"""
@file battery_logger.py
@author Andres Navarro-Torres
@brief Continuous battery discharge logger for SPEC-P6 sensor nodes.
"""

import serial
import serial.tools.list_ports
import csv
import time
from datetime import datetime
import sys


def main():
    print("=== SPEC-P6 | Continuous Battery Discharge Test ===")

    # 1. List available serial COM ports
    ports = serial.tools.list_ports.comports()
    if not ports:
        print("Error: No COM ports found. Please connect the Coordinator.")
        sys.exit(1)

    print("\nAvailable ports:")
    for i, p in enumerate(ports):
        print(f"[{i}] {p.device} - {p.description}")

    try:
        sel = int(input("\nSelect port number: "))
        port_name = ports[sel].device
    except (ValueError, IndexError):
        print("Invalid selection. Exiting.")
        sys.exit(1)

    baud_rate = 921600

    # 2. Create output CSV file
    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"SPEC_P6_BatteryTest_{timestamp_str}.csv"

    # CSV headers matching firmware/coordinator/coordinator.ino
    headers = [
        "PC_Time", "SlaveID", "DeviceTimestamp_us", "Red", "IR",
        "Ax", "Ay", "Az", "Gx", "Gy", "Gz", "Instant_Fs_Hz", "Battery_mV"
    ]

    try:
        ser = serial.Serial(port_name, baud_rate, timeout=1)
        print(f"\nConnected to {port_name} at {baud_rate} baud.")

        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(headers)

            print("Starting sensor node streaming (sending '1')...")
            ser.write(b'1')
            time.sleep(0.5)

            print(f"\nLogging continuous data to: {filename}")
            print(">>> PRESS Ctrl+C TO STOP RECORDING <<<\n")

            samples_recorded = 0
            start_time = time.time()

            while True:
                if ser.in_waiting > 0:
                    line = ser.readline().decode('utf-8', errors='ignore').strip()
                    if not line:
                        continue
                    parts = line.split(',')
                    if len(parts) == 12 and (parts[0].startswith("Slave") or parts[0].startswith("Unknown")):
                        pc_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
                        writer.writerow([pc_time] + parts)
                        samples_recorded += 1
                        if samples_recorded % 50 == 0:
                            elapsed = time.time() - start_time
                            battery_mv = parts[11]
                            print(f"Samples: {samples_recorded} | Elapsed: {elapsed/60:.1f} min | Node Battery: {battery_mv} mV", end='\r')
    except KeyboardInterrupt:
        print("\n\nRecording stopped by user.")
    except Exception as e:
        print(f"\nSerial communication error: {e}")
    finally:
        try:
            ser.write(b'0')
            ser.close()
        except Exception:
            pass
        print(f"Log closed: {filename}")


if __name__ == "__main__":
    main()
