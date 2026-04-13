# ESP32 Joystick & RGB LED Controller — Project

> **Research project** — ESP32 + MicroPython + micro joystick with RGB LED control and PC mouse control over serial.  


---

## Table of Contents

1. [Overview](#overview)
2. [Hardware](#hardware)
3. [Wiring & Assembly](#wiring--assembly)
4. [Operating Modes](#operating-modes)
5. [Color Choreographies](#color-choreographies)
6. [LED Color Reference](#led-color-reference)
7. [File Structure](#file-structure)
8. [main.py — Step by Step](#mainpy--step-by-step)
9. [ratoooo.py — Step by Step](#ratoooopy--step-by-step)
10. [esp32-20220618-v1.19.1.bin — What Is It?](#esp32-20220618-v1191bin)
11. [How to Run](#how-to-run)
12. [Requirements](#requirements)

---

## Overview

This project uses an **ESP32 microcontroller** programmed in **MicroPython** to create a multi-mode interface based on a **5-direction micro joystick**. The system has three main modes:

| Mode | Trigger | Description |
|------|---------|-------------|
| **Mode 1 — Choreography** | Button on pin 18 | Cycles through 6 pre-programmed RGB LED color sequences with adjustable speed |
| **Mode 2 — Color Control** | Button on pin 5 | Each joystick direction lights up the RGB LED in a specific color |
| **Mode 3 — Mouse Control** | Press the joystick | Sends direction codes over UART serial to a PC; a Python script (`ratoooo.py`) reads them and moves the mouse cursor |

On startup, the RGB LED cycles through three colors (red → magenta → yellow) to test that all three channels are working correctly.

---

## Hardware

| Component | Quantity | Notes |
|-----------|----------|-------|
| ESP32 development board | 1 | Any standard ESP32 DevKit |
| Micro joystick (5-button) | 1 | Up / Down / Left / Right / Press |
| RGB LED (common anode) | 1 | Controlled via PWM |
| Red LED | 1 | Status indicator |
| Yellow LED | 1 | Status indicator |
| Green LED | 1 | Status indicator |
| Push buttons | 2 | Mode selection: Choreography & Control |
| Resistors | Several | Current-limiting for LEDs |
| Breadboard + jumper wires | — | |

### Pin Mapping

| Signal | ESP32 Pin |
|--------|-----------|
| RGB Red channel | 21 |
| RGB Green channel | 22 |
| RGB Blue channel | 19 |
| LED Red (status) | 23 |
| LED Yellow (status) | 4 |
| LED Green (status) | 2 |
| Joystick UP | 33 |
| Joystick DOWN | 25 |
| Joystick RIGHT | 27 |
| Joystick LEFT | 32 |
| Joystick PRESS | 26 |
| Button — Choreography mode | 18 |
| Button — Control mode | 5 |

> All joystick and button pins are configured with **internal pull-ups** (`Pin.PULL_UP`).  
> A button/direction is **active when the pin reads `0`** (pulled LOW when pressed).

---

## Wiring & Assembly

**Hardware assembly on breadboard:**

![Hardware assembly](images/Montagem%202.jpeg)

The ESP32 is mounted on a breadboard alongside the joystick module, the RGB LED, and the three status LEDs (red, yellow, green). Two external push buttons are wired for mode selection.

---

## Operating Modes

### Mode 0 — Startup / Idle

When the ESP32 boots, it enters Mode 0. The RGB LED cycles through three colors every 250 ms to confirm the LED is working:

```
0–250 ms   →  Cyan (R on, G off, B off — actually the PWM values produce the inverted result)
250–500 ms →  Magenta
500–750 ms →  Yellow
750+ ms    →  LED off (all channels at duty 1023)
```

Press any mode button to leave Mode 0.

---

### Mode 1 — Choreography Mode

Activated by pressing the **Choreography button (pin 18)**.

- There are **6 choreographies** (numbered 1–6).
- Navigate between them using **joystick RIGHT** (next) or **joystick LEFT** (previous).
- **Joystick UP** increases playback speed.
- **Joystick DOWN** decreases playback speed.
- Speed ranges from **0.25× to 1.75×** in steps of 0.25.
- The **status LEDs** indicate the current speed:
  - Green ON = normal speed (between 0.5× and 1.5×)
  - Yellow ON = speed at 0.5× or 1.5×
  - Red ON = speed at minimum (0.25×) or maximum (1.75×)

You can switch to another mode at any time by pressing the corresponding button or by pressing the joystick.

---

### Mode 2 — Color Control Mode

Activated by pressing the **Control button (pin 5)**.

Each joystick direction maps to a specific RGB color:

| Joystick Direction | Color |
|--------------------|-------|
| UP | Red |
| UP + RIGHT | Orange |
| RIGHT | Yellow |
| DOWN + RIGHT | Green |
| DOWN | Cyan |
| DOWN + LEFT | Blue |
| LEFT | Violet |
| LEFT + UP | Magenta |
| Center (none) | Off |

---

### Mode 3 — Mouse Control Mode

Activated by **pressing the joystick** (pin 26).

In this mode the ESP32 sends a single digit (0–7) over **UART serial** each time a joystick direction is detected. The PC-side script `ratoooo.py` reads those digits and moves the mouse cursor.

| Code sent | Joystick direction | Mouse movement |
|-----------|--------------------|----------------|
| `0` | UP | Up |
| `1` | UP + RIGHT | Up-Right (diagonal) |
| `2` | RIGHT | Right |
| `3` | DOWN + RIGHT | Down-Right (diagonal) |
| `4` | DOWN | Down |
| `5` | DOWN + LEFT | Down-Left (diagonal) |
| `6` | LEFT | Left |
| `7` | LEFT + UP | Up-Left (diagonal) |

The RGB LED also lights up in the corresponding color (same mapping as Mode 2) so you have visual feedback on the ESP32 side.

---

## Color Choreographies

Each choreography is a looping sequence of colors that plays on the RGB LED. The speed is adjustable.

![Choreography diagram](images/Coreografia%20projeto%20EDM_220629_151118.jpg)

| # | Description |
|---|-------------|
| **1** | Full rainbow cycle: Red → Orange → Yellow → Green → Cyan → Blue → Violet → Magenta (loops) |
| **2** | Full rainbow forward then reverse: Red→…→Magenta→…→Red (ping-pong) |
| **3** | Short 3-color loop: Red → Yellow → Green |
| **4** | Rainbow with blink effect: each color flashes ON then OFF before moving to the next |
| **5** | Alternating pattern: Red – OFF – Cyan – OFF – Cyan – OFF – Cyan – OFF – Violet |
| **6** | Violet-based sequence with Yellow and Orange highlights |

---

## LED Color Reference

The diagram below shows how each joystick direction corresponds to a color on the RGB LED. The center (X=512, Y=512) means the joystick is at rest and the LED stays off.

![LED color reference](images/cores_led.png)

> **Technical note:** The RGB LED used is **common-anode** — the channels are **activated at HIGH**.  
> This means `duty(0)` = maximum brightness and `duty(1023)` = LED off.  
> That is why `cores(1023, 1023, 1023)` turns the LED **off** (all channels at 0 V).

---

## File Structure

```
PROJETO EDM JOYSTICK/
│
├── main.py                          # MicroPython firmware for the ESP32
├── ratoooo.py                       # Python script for the PC — serial → mouse control
├── esp32-20220618-v1.19.1.bin       # MicroPython firmware binary to flash onto the ESP32
│
├── images/
│   ├── Montagem 2.jpeg              # Photo of the hardware assembly on breadboard
│   ├── cores_led.png                # Diagram of joystick directions and LED colors
│   ├── Coreografia projeto EDM_220629_151118.jpg  # Diagram of all 6 choreographies
│   └── Notes_220629_225441.jpg                    # Joystick physical diagram with color/direction mapping

```

---

## main.py — Step by Step

This file runs **on the ESP32** (MicroPython). It is the main firmware.

### 1. Imports and UART setup

```python
from machine import Pin, PWM, UART
from time import ticks_ms, sleep_ms

uart = UART(1)
uart.init(baudrate=9600, bits=8, parity=None, stop=1, tx=1)
```

- `machine` is the MicroPython hardware abstraction library.
- `UART(1)` opens the second hardware serial port.
- Configured at **9600 baud**, 8 data bits, no parity, 1 stop bit — the same settings used by `ratoooo.py` on the PC side.

### 2. RGB LED setup (PWM)

```python
led_R = PWM(Pin(21))
led_G = PWM(Pin(22))
led_B = PWM(Pin(19))
freqPWM = 10000
led_R.freq(freqPWM)
led_G.freq(freqPWM)
led_B.freq(freqPWM)
```

Each LED channel is controlled by **PWM at 10 kHz**. The `duty()` value (0–1023) controls brightness. Because the LED is common-anode (active HIGH), `duty(0)` = full brightness and `duty(1023)` = off.

### 3. Status LEDs (digital output)

```python
led_vermelho = Pin(23, Pin.OUT)   # Red
led_amarelo  = Pin(4,  Pin.OUT)   # Yellow
led_verde    = Pin(2,  Pin.OUT)   # Green
```

These simple on/off LEDs show the current speed setting in Choreography mode.

### 4. Joystick and button inputs

```python
B_cima       = Pin(33, Pin.IN, Pin.PULL_UP)   # UP
B_baixo      = Pin(25, Pin.IN, Pin.PULL_UP)   # DOWN
B_direita    = Pin(27, Pin.IN, Pin.PULL_UP)   # RIGHT
B_esquerda   = Pin(32, Pin.IN, Pin.PULL_UP)   # LEFT
B_pressionar = Pin(26, Pin.IN, Pin.PULL_UP)   # PRESS

botao_Coreografia = Pin(18, Pin.IN, Pin.PULL_UP)  # Mode 1
botao_Controlar   = Pin(5,  Pin.IN, Pin.PULL_UP)  # Mode 2
```

All pins are configured as inputs with the internal pull-up resistor enabled. When a button is pressed it connects the pin to GND, so `.value() == 0` means **pressed**.

### 5. Helper functions

```python
def cores(r, g, b):
    led_R.duty(r)
    led_G.duty(g)
    led_B.duty(b)

def normal():
    led_vermelho.value(False)
    led_amarelo.value(False)
    led_verde.value(True)
```

- `cores(r, g, b)` — sets the duty cycle of each RGB channel in one call.
- `normal()` — sets the status LEDs to "normal speed" state (only green ON).

### 6. Main loop

```python
coreografia = 0   # current choreography index (0 = none, 1–6)
modo = 0          # current operating mode
t = 750           # base time interval in ms for choreography playback
v = 1             # speed multiplier (0.25 to 1.75)
```

The main `while True` loop:

1. **Checks elapsed time** using `ticks_ms()` for the startup RGB test.
2. **Polls the mode buttons** to switch between modes 1, 2, and 3.
3. **Branches** into the logic for the active mode.

**Mode 1 (Choreography):**  
- A nested `while True` loop runs inside each choreography.  
- Time-based `if` statements change the RGB color every `t` ms.  
- `t = 750 / v` — dividing by speed means a higher `v` = shorter intervals = faster playback.  
- Joystick RIGHT/LEFT (without UP/DOWN) navigates to the next/previous choreography.  
- Joystick UP/DOWN (without LEFT/RIGHT) adjusts `v`.

**Mode 2 (Color Control):**  
- Reads the current joystick state every loop iteration.  
- Calls `cores()` immediately with the color mapped to the active direction.

**Mode 3 (Mouse Control):**  
- Same direction detection as Mode 2.  
- Additionally calls `uart.write("N")` to send the direction code to the PC.

---

## ratoooo.py — Step by Step

This file runs **on the PC** (standard Python). It reads the serial port and moves the mouse.

### 1. Imports

```python
import mouse, sys
import time
import serial
```

- `mouse` — cross-platform library to control the mouse cursor.
- `serial` — PySerial library for reading COM/serial ports.

### 2. Serial port setup

```python
rececao = serial.Serial("COM3", baudrate=9600, bytesize=8, stopbits=1, timeout=0.5)
time.sleep(1)
```

Opens **COM3** at 9600 baud (must match the ESP32 UART settings). The `timeout=0.5` means `readline()` will wait up to 0.5 seconds for data. Adjust `"COM3"` to the correct port on your system (e.g. `"/dev/ttyUSB0"` on Linux/Mac).

### 3. Main loop

```python
while 1:
    data = str(rececao.readline(1))
    (X, Y) = mouse.get_position()
    ...
```

Every iteration:
1. Reads **1 byte** from the serial port.
2. Converts it to a string — the format will be `"b'N'"` where N is 0–7.
3. Reads the current mouse cursor position.
4. Moves the cursor by 1 pixel in the appropriate direction.

### 4. Direction to cursor movement

![Joystick direction and color mapping](images/Notes_220629_225441.jpg)

```python
x = 1    # horizontal step (1 pixel)
y = -1   # vertical step (-1 because screen Y grows downward)
```

| Received | Movement |
|----------|----------|
| `b'0'` | `move(X, Y-1)` → Up |
| `b'1'` | `move(X+1, Y-1)` → Up-Right |
| `b'2'` | `move(X+1, Y)` → Right |
| `b'3'` | `move(X+1, Y+1)` → Down-Right |
| `b'4'` | `move(X, Y+1)` → Down |
| `b'5'` | `move(X-1, Y+1)` → Down-Left |
| `b'6'` | `move(X-1, Y)` → Left |
| `b'7'` | `move(X-1, Y-1)` → Up-Left |

> The step is only 1 pixel per serial byte received. Since the ESP32 sends bytes as fast as the loop runs, holding the joystick in one direction will continuously stream codes, creating smooth cursor movement.

---

## esp32-20220618-v1.19.1.bin

This is the **MicroPython firmware binary** for the ESP32, version **1.19.1**, released on **June 18, 2022**.

MicroPython is a lean implementation of Python 3 designed to run on microcontrollers. Before you can upload and run `main.py` on the ESP32, you must first **flash this firmware** onto the board. It replaces the default Espressif AT firmware with the MicroPython runtime.

### Why is it needed?

- The ESP32 does not run Python natively out of the box.
- Flashing this `.bin` file installs the MicroPython interpreter onto the ESP32's flash memory.
- Once flashed, the board can execute `.py` files directly — including `main.py`, which it will run automatically on every boot.

### How to flash it

1. Install `esptool`:
   ```bash
   pip install esptool
   ```

2. Erase the existing flash:
   ```bash
   esptool.py --chip esp32 --port COM3 erase_flash
   ```

3. Flash the MicroPython firmware:
   ```bash
   esptool.py --chip esp32 --port COM3 --baud 460800 write_flash -z 0x1000 esp32-20220618-v1.19.1.bin
   ```

> Replace `COM3` with the actual serial port of your ESP32 (e.g. `/dev/ttyUSB0` on Linux/Mac).

---

## How to Run

### Step 1 — Flash MicroPython onto the ESP32

Follow the instructions in the [section above](#esp32-20220618-v1191bin--what-is-it).

### Step 2 — Upload main.py to the ESP32

Use a tool like **Thonny IDE** or **ampy**:

```bash
pip install adafruit-ampy
ampy --port COM3 put main.py
```

Or open **Thonny**, connect to the ESP32, and save `main.py` directly to the device as `/main.py`. MicroPython will execute it automatically on every boot.

### Step 3 — Wire the hardware

Connect all components according to the pin mapping table above.

### Step 4 — Install PC dependencies

```bash
pip install pyserial mouse
```

### Step 5 — Run ratoooo.py (for mouse control)

1. Connect the ESP32 to the PC via USB.
2. Find the serial port (e.g. `COM3` on Windows, `/dev/ttyUSB0` on Linux).
3. Edit `ratoooo.py` if needed and change `"COM3"` to the correct port.
4. Run the script:
   ```bash
   python ratoooo.py
   ```
5. On the ESP32, press the joystick button to enter **Mode 3**.
6. Move the joystick — the mouse cursor will follow.

---

## Requirements

### ESP32 (firmware)
- MicroPython v1.19.1 (provided: `esp32-20220618-v1.19.1.bin`)
- No additional libraries needed — `machine`, `time` are built in.

### PC (for mouse control)
- Python 3.x
- `pyserial` — `pip install pyserial`
- `mouse` — `pip install mouse`

### Tools
- `esptool` — for flashing firmware: `pip install esptool`
- **Thonny IDE** (recommended) or `ampy` for uploading `.py` files to the ESP32
