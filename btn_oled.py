# push button test program
import board
import busio
import adafruit_ssd1306
import digitalio
import time

# OLED (I2C) on ESP32-S3-Matrix badge wiring
i2c_sda = board.IO33   # GPIO33
i2c_scl = board.IO34   # GPIO34

# Buttons on ESP32-S3-Matrix badge wiring
btns = {
    "up": digitalio.DigitalInOut(board.IO39),    # SW1 (GPIO39) a
    "left": digitalio.DigitalInOut(board.IO38),  # SW2 (GPIO38)
    "down": digitalio.DigitalInOut(board.IO37),  # SW3 (GPIO37)
    "right": digitalio.DigitalInOut(board.IO36), # SW4 (GPIO36)
    "A": digitalio.DigitalInOut(board.IO3),      # SWA (GPIO3)
    "B": digitalio.DigitalInOut(board.IO2)       # SWB (GPIO2)
}

for btn in btns.values():
    btn.direction = digitalio.Direction.INPUT
    btn.pull = digitalio.Pull.UP

i2c = busio.I2C(i2c_scl, i2c_sda)

display_width = 128
display_height = 64
display = adafruit_ssd1306.SSD1306_I2C(display_width, display_height, i2c)

display.fill(0)
display.text(" push", 80, 0, 1)
display.text("button", 80, 10, 1)
display.show()

btns_printed = {
    "up": False,
    "left": False,
    "down": False,
    "right": False,
    "A": False,
    "B": False
}
has_change = False
while True:
    for i, btn_color in enumerate([ "up", "left", "down", "right", "A", "B" ]):
        if (not btns[btn_color].value) and (not btns_printed[btn_color]):
            # button pushed but keyword not printed
            display.text(btn_color, 0, i*10, 1)
            btns_printed[btn_color] = True
            print(btn_color, "pressed")
            has_change = True

        elif btns[btn_color].value and btns_printed[btn_color]:
            # button not pushed anymore but keyword still printed
            display.fill_rect(0, i*10, 80, 10, 0)
            btns_printed[btn_color] = False
            print(btn_color, "released")
            has_change = True

    if has_change:
        display.show()
        has_change = False

    time.sleep(0.1)
