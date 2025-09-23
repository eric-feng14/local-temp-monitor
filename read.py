import spidev
import time

# Open SPI bus 0, device 0 (CE0)
spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 500000
spi.mode = 0

def read_temp():
    # MAX6675 returns 2 bytes
    raw = spi.readbytes(2)
    value = ((raw[0] << 8) | raw[1]) >> 3
    if value & 0x8000:  # Fault bit
        return None
    return value * 0.25

try:
    while True:
        temp_c = read_temp()
        if temp_c is not None:
            print(f"Temperature: {temp_c:.2f} °C")
        else:
            print("Thermocouple not connected!")
        time.sleep(1)
except KeyboardInterrupt:
    spi.close()
