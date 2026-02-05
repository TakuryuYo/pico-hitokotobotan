from machine import Pin, SPI
import utime

# Adjust these pins to match your wiring.
SCK_PIN = 6
MOSI_PIN = 7
MISO_PIN = 4  # If your TFT has SDO/MISO, wire it; otherwise set to None.
DC_PIN = 15
CS_PIN = 13
RST_PIN = 14

BAUDRATE = 12_000_000

# ILI9341 commands (subset)
CMD_NOP = 0x00
CMD_SWRESET = 0x01
CMD_SLPIN = 0x10
CMD_SLPOUT = 0x11
CMD_DISPON = 0x29
CMD_RDDID = 0x04
CMD_RDDST = 0x09
CMD_RDMODE = 0x0A
CMD_RDMADCTL = 0x0B
CMD_RDPIXFMT = 0x0C
CMD_RDIMGFMT = 0x0D
CMD_RDSELFDIAG = 0x0F
CMD_RDID1 = 0xDA
CMD_RDID2 = 0xDB
CMD_RDID3 = 0xDC


def _spi_init():
    kwargs = dict(baudrate=BAUDRATE, sck=Pin(SCK_PIN), mosi=Pin(MOSI_PIN))
    if MISO_PIN is not None:
        kwargs["miso"] = Pin(MISO_PIN)
    return SPI(0, **kwargs)


def _pin_init():
    dc = Pin(DC_PIN, Pin.OUT)
    cs = Pin(CS_PIN, Pin.OUT)
    rst = Pin(RST_PIN, Pin.OUT)
    cs.value(1)
    dc.value(0)
    rst.value(1)
    return dc, cs, rst


def _write_cmd(spi, dc, cs, cmd):
    dc.value(0)
    cs.value(0)
    spi.write(bytearray([cmd]))
    cs.value(1)


def _read_cmd(spi, dc, cs, cmd, nbytes):
    dc.value(0)
    cs.value(0)
    spi.write(bytearray([cmd]))
    dc.value(1)
    buf = bytearray(nbytes)
    spi.readinto(buf, 0x00)
    cs.value(1)
    return buf


def _pulse_reset(rst):
    rst.value(1)
    utime.sleep_ms(20)
    rst.value(0)
    utime.sleep_ms(50)
    rst.value(1)
    utime.sleep_ms(120)


def _hex(buf):
    return " ".join("0x%02X" % b for b in buf)


def main():
    print("diagnose_display.py: start")
    print("pins: SCK=%d MOSI=%d MISO=%s DC=%d CS=%d RST=%d" %
          (SCK_PIN, MOSI_PIN, str(MISO_PIN), DC_PIN, CS_PIN, RST_PIN))
    spi = _spi_init()
    dc, cs, rst = _pin_init()
    print("SPI init OK, baudrate=%d" % BAUDRATE)

    print("reset pulse...")
    _pulse_reset(rst)

    print("send basic commands (SLPOUT, DISPON)")
    _write_cmd(spi, dc, cs, CMD_NOP)
    _write_cmd(spi, dc, cs, CMD_SLPOUT)
    utime.sleep_ms(120)
    _write_cmd(spi, dc, cs, CMD_DISPON)
    utime.sleep_ms(20)

    print("read IDs/status (requires MISO/SDO wired)")
    print("RDDID   :", _hex(_read_cmd(spi, dc, cs, CMD_RDDID, 4)))
    print("RDDST   :", _hex(_read_cmd(spi, dc, cs, CMD_RDDST, 4)))
    print("RDMODE  :", _hex(_read_cmd(spi, dc, cs, CMD_RDMODE, 2)))
    print("RDMADCTL:", _hex(_read_cmd(spi, dc, cs, CMD_RDMADCTL, 2)))
    print("RDPIXFMT:", _hex(_read_cmd(spi, dc, cs, CMD_RDPIXFMT, 2)))
    print("RDIMGFMT:", _hex(_read_cmd(spi, dc, cs, CMD_RDIMGFMT, 2)))
    print("RDSELFD :", _hex(_read_cmd(spi, dc, cs, CMD_RDSELFDIAG, 2)))
    print("RDID1   :", _hex(_read_cmd(spi, dc, cs, CMD_RDID1, 2)))
    print("RDID2   :", _hex(_read_cmd(spi, dc, cs, CMD_RDID2, 2)))
    print("RDID3   :", _hex(_read_cmd(spi, dc, cs, CMD_RDID3, 2)))
    print("diagnose_display.py: done")


if __name__ == "__main__":
    main()
