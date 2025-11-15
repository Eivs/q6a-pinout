# Radxa Q6A Pinout Tool

A terminal-based pinout tool for the Radxa Dragon Q6A, similar to Raspberry Pi's `pinout` command.

## Features

- ✅ **Complete Pin Layout** - Two-column display of all 40 pins
- 🎨 **Color Coding** - Different pin types use different colors:
  - 🔴 5V Power (Red)
  - 🟡 3.3V Power (Yellow)
  - ⚫ Ground/GND (Gray)
  - 🔵 SPI Interface (Blue)
  - 🔷 I2C Interface (Cyan)
  - 🟢 UART Serial (Green)
  - 🟣 PWM/I2S (Purple)
  - ⚪ General Purpose GPIO (White)
  - 🟠 Used Pins (Orange)
- 📊 **Real-time GPIO Status** - Shows whether pins are in use and their current state
- 💻 **System Information** - Displays CPU, memory, OS, and more
- 🔍 **Function Description** - Shows supported functions for each pin (UART/SPI/I2C/I3C/I2S)

## Installation

### Prerequisites

Make sure `libgpiod` tools are installed:

```bash
sudo apt update
sudo apt install gpiod python3 -y
```

## Usage

Run the script directly:

```bash
./q6a-pinout.py
```

## Example Output

```
System Information:
  OS: Ubuntu 24.04.3 LTS (Noble) aarch64
  Host: Radxa Dragon Q6A (1.0)
  Kernel: Linux 6.17.1-2-qcom
  Shell: zsh 5.9
  Terminal: /dev/pts/0
  CPU: qcm6490 (8) @ 2.71 GHz
  GPU: Qualcomm Turnip Adreno (TM) 643 [Integrated]
  Memory: 0.39 GiB / 7.43 GiB (5%)
  Swap: 0.00 GiB / 3.71 GiB (0%)
  Disk (/): 11.75 GiB / 234.32 GiB (5%) - ext4
  Local IP (wlan0): 10.0.0.52/24
  Locale: en_US.UTF-8

================================================================================
                    Radxa Dragon Q6A - 40-Pin GPIO Header
================================================================================

Pin Type Legend:
  ● 5V Power    ● 3.3V Power    ● Ground (GND)
  ● I2C         ● SPI           ● UART
  ● PWM/I2S     ● GPIO          ● Used

Pin Layout:
Format: (function) GPIO_name [PIN#] [PIN#] GPIO_name (function)
------------------------------------------------------------------------------------------------------------------------
                                   3.3V    [ 1] [ 2]    5V
          (UART6_CTS, I2C6_SDA) GPIO_24    [ 3] [ 4]    5V
          (UART6_RFR, I2C6_SCL) GPIO_25    [ 5] [ 6]    GND
                (PRI_MI2S_MCLK) GPIO_96    [ 7] [ 8]    GPIO_22 (UART5_TX, SPI5_SCLK)
                                    GND    [ 9] [10]    GPIO_23 (UART5_RX, SPI5_CS_0)
...
```

## GPIO Command Reference

The tool internally uses the following system commands:

### Find pin to GPIO mapping
```bash
gpiofind PIN_5
# Output: gpiochip4 25
```

### View all GPIO status
```bash
gpioinfo gpiochip4
```

## Pin Definition Reference

For complete pin definitions and functions, refer to the official documentation:
- [Radxa Q6A GPIO Pin Definitions](https://docs.radxa.com/en/dragon/q6a/hardware-use/pin_gpio)
- [Radxa Q6A Hardware Information](https://docs.radxa.com/en/dragon/q6a/hardware-use/hardware_info)

## Technical Details

- **GPIO Chip**: `gpiochip4`
- **Pin Count**: 40 pins
- **Supported Functions**: UART, SPI, I2C, I3C, I2S, PWM
- **Power Specifications**:
  - 5V (Pins 2, 4)
  - 3.3V (Pins 1, 17)
  - GND (Pins 6, 9, 14, 20, 25, 30, 34, 39)


## License

MIT License

## Acknowledgments

Inspired by Raspberry Pi's `pinout` tool.
