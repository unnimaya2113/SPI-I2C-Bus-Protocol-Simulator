"""
SPI and I2C Bus Protocol Simulator
Educational software simulation using Python 3 standard library only.

This program models protocol events and timing steps. It does not control
physical hardware or measure real electrical timing.
"""

from datetime import datetime

LOG = []

def record(message):
    print(message)
    LOG.append(message)

def bits8(value):
    return format(value, "08b")

def save_log():
    filename = "simulation_log.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write("SPI AND I2C SIMULATION LOG\n")
        file.write("Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n\n")
        file.write("\n".join(LOG))
    print(f"\nLog saved as {filename}")

def spi_simulator():
    print("\n========== SPI SIMULATOR ==========")
    try:
        tx = int(input("Enter 1-byte data from MASTER (0 to 255): "))
        rx = int(input("Enter 1-byte response from SLAVE (0 to 255): "))
        mode = int(input("Enter SPI mode (0, 1, 2, or 3): "))
        if not (0 <= tx <= 255 and 0 <= rx <= 255 and mode in range(4)):
            print("Invalid input. Bytes must be 0-255 and mode must be 0-3.")
            return
    except ValueError:
        print("Please enter valid integer values.")
        return

    cpol = mode // 2
    cpha = mode % 2
    tx_bits, rx_bits = bits8(tx), bits8(rx)

    record("\n--- SPI TRANSACTION ---")
    record(f"SPI mode: {mode} (CPOL={cpol}, CPHA={cpha})")
    record(f"Master sends: {tx} = {tx_bits}")
    record(f"Slave responds: {rx} = {rx_bits}")
    record("CS: LOW (slave selected)")
    record(f"Idle clock level (CPOL): {cpol}")
    record("Bit | MOSI (master->slave) | MISO (slave->master) | Clock action")
    record("-" * 69)

    for i in range(8):
        if cpha == 0:
            action = "sample leading, shift trailing"
        else:
            action = "shift leading, sample trailing"
        record(f" {i+1}  |          {tx_bits[i]}          |          {rx_bits[i]}          | {action}")
    record(f"Received by master: {rx} = {rx_bits}")
    record("CS: HIGH (transaction complete)")
    record("SPI RESULT: SUCCESS - 8 bits transferred in each direction.")
    print("\nSPI timing summary: 8 clock cycles, 8 MOSI bits and 8 MISO bits.")
    print("Note: This is a logical timing model, not an electrical waveform.")

def i2c_simulator():
    print("\n========== I2C SIMULATOR ==========")
    try:
        address = int(input("Enter 7-bit slave address (0 to 127, decimal): "))
        operation = input("Choose operation (W = write, R = read): ").strip().upper()
        if not (0 <= address <= 127) or operation not in ("W", "R"):
            print("Invalid address or operation.")
            return
        if operation == "W":
            value = int(input("Enter 1-byte data for slave (0 to 255): "))
        else:
            value = int(input("Enter 1-byte data stored in slave (0 to 255): "))
        if not 0 <= value <= 255:
            print("Data must be between 0 and 255.")
            return
    except ValueError:
        print("Please enter valid integer values.")
        return

    rw = 0 if operation == "W" else 1
    address_bits = format(address, "07b")
    data_bits = bits8(value)

    record("\n--- I2C TRANSACTION ---")
    record("START: SDA changes HIGH->LOW while SCL is HIGH.")
    record(f"Master sends 7-bit address: {address} = {address_bits}")
    record(f"R/W bit: {rw} ({'WRITE' if rw == 0 else 'READ'})")
    record("Address frame: " + address_bits + str(rw))
    record("Slave response: ACK (SDA pulled LOW on acknowledge clock).")

    if operation == "W":
        record(f"Master sends data: {value} = {data_bits}")
        record("Slave response: ACK (data accepted).")
        record("STOP: SDA changes LOW->HIGH while SCL is HIGH.")
        record("I2C RESULT: SUCCESS - write transaction completed.")
    else:
        record(f"Slave sends data: {value} = {data_bits}")
        record("Master response: NACK (last byte; no more bytes requested).")
        record("STOP: SDA changes LOW->HIGH while SCL is HIGH.")
        record("I2C RESULT: SUCCESS - read transaction completed.")

    print("\nI2C timing summary:")
    print("START -> ADDRESS + R/W -> ACK -> DATA -> ACK/NACK -> STOP")
    print("Note: ACK is modelled as a responding slave; no physical bus is connected.")

def demo():
    print("\n========== AUTOMATIC DEMO ==========")
    record("\n--- DEMO: SPI ---")
    tx_bits, rx_bits = bits8(0xA5), bits8(0x3C)
    record("SPI mode 0; CS LOW; master sends 0xA5; slave responds 0x3C.")
    for i in range(8):
        record(f"SPI bit {i+1}: MOSI={tx_bits[i]}, MISO={rx_bits[i]}, clock pulse")
    record("SPI: CS HIGH; transaction complete.")
    record("\n--- DEMO: I2C ---")
    record("I2C START; address 0x50 (7-bit); WRITE bit=0; slave ACK.")
    record("Master sends data 0xA5 (10100101); slave ACK.")
    record("I2C STOP; transaction complete.")
    print("Demo finished. Both protocol sequences are in the log.")

def main():
    print("=" * 48)
    print("     SPI AND I2C BUS PROTOCOL SIMULATOR")
    print("=" * 48)
    while True:
        print("\nMAIN MENU")
        print("1. Run SPI simulation")
        print("2. Run I2C simulation")
        print("3. Run automatic demo (both protocols)")
        print("4. Save simulation log")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            spi_simulator()
        elif choice == "2":
            i2c_simulator()
        elif choice == "3":
            demo()
        elif choice == "4":
            save_log()
        elif choice == "5":
            print("Thank you for using the simulator.")
            break
        else:
            print("Invalid choice. Select 1, 2, 3, 4 or 5.")

if __name__ == "__main__":
    main()
