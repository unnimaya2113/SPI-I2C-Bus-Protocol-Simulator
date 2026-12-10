# SPI and I2C Bus Protocol Simulator

## What this project does
A beginner-friendly Python 3 software simulation of:
- SPI master-to-slave and slave-to-master byte transfer (8 bits, modes 0-3)
- I2C 7-bit addressing, read/write bit, START, ACK/NACK, data and STOP
- Console timing/event logs and saving a text log

This is a logical software model. It does not connect to or test physical hardware.

## Requirements
- Python 3.9 or later (standard library only)
- Windows, macOS or Linux
- VS Code is optional; Python IDLE or a terminal also works

## Run on Windows
1. Install Python from https://www.python.org/downloads/
2. During installation, tick **Add Python to PATH**.
3. Extract this ZIP file.
4. Open the extracted `spi_i2c_project` folder.
5. In VS Code choose File > Open Folder and select this folder.
6. Open `main.py`.
7. Open Terminal > New Terminal.
8. Run: `python main.py`
   If that does not work, try: `py main.py`

## Run on macOS/Linux
Open Terminal in this folder and run:
`python3 main.py`

## Suggested demonstration
1. Select 3 for the automatic demo (shows both protocols).
2. Select 1 for SPI:
   - Master byte: 165
   - Slave response: 60
   - SPI mode: 0
3. Select 2 for I2C write:
   - Address: 80 (decimal; 0x50)
   - Operation: W
   - Data: 165
4. Select 2 again for I2C read:
   - Address: 80
   - Operation: R
   - Stored data: 60
5. Select 4 to save `simulation_log.txt`.

## Important concepts
- SPI: MOSI, MISO, SCLK, CS; full-duplex; four clock modes determined by CPOL/CPHA.
- I2C: SDA and SCL; 7-bit address; R/W bit; START, ACK/NACK and STOP.
- The simulator prints logical protocol events. It does not model analogue voltage, pull-up resistor behaviour, exact nanosecond timing, arbitration, clock stretching or electrical faults.

## Files
- `main.py`: complete simulator
- `Project_Report_Template.docx`: report template to edit with your name, institution and actual screenshots
- `README.txt`: setup and usage instructions
