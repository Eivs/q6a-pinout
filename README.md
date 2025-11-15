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
  - 🟣 MI2S (Purple)
  - ⚪ General Purpose GPIO (White)
  - 🟠 Used Pins (Orange)
- 📊 **Real-time GPIO Status** - Shows whether pins are in use and their current state
- 💻 **System Information** - Displays CPU, memory, OS, and more (use `-s` flag)
- 🔍 **Function Description** - Shows supported functions for each pin with color-coded function names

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
# Display GPIO pinout only (default)
./q6a-pinout.py

# Display system information and GPIO pinout
./q6a-pinout.py -s
# or
./q6a-pinout.py --sysinfo

# Show help
./q6a-pinout.py -h
```

### Command Line Options

- `-s, --sysinfo`: Show system information (OS, CPU, memory, etc.)

## Example Output

### Default Output (GPIO pinout only)

```bash
./q6a-pinout.py
```

```
================================================================================
                    Radxa Dragon Q6A - 40-Pin GPIO Header
================================================================================

Pin Type Legend:
  ● 5V Power   ● 3.3V Power  ● Ground (GND)
  ● I2C        ● SPI         ● UART
  ● MI2S       ● GPIO        ● Used

Pin Layout:
Format: (function) GPIO_name [PIN#] [PIN#] GPIO_name (function)
--------------------------------------------------------------------------------
                            3.3V    [ 1] [ 2]    5V
   (UART6_CTS, I2C6_SDA) GPIO_24    [ 3] [ 4]    5V
   (UART6_RFR, I2C6_SCL) GPIO_25    [ 5] [ 6]    GND
         (PRI_MI2S_MCLK) GPIO_96    [ 7] [ 8]    GPIO_22 (UART5_TX, SPI5_SCLK)
                             GND    [ 9] [10]    GPIO_23 (UART5_RX, SPI5_CS_0)
   (UART7_RFR, I2C7_SCL) GPIO_29    [11] [12]    GPIO_97 (MI2S0_SCK)
    (UART0_CTS, I2C0_SDA) GPIO_0    [13] [14]    GND
    (UART0_RFR, I2C0_SCL) GPIO_1    [15] [16]    GPIO_26 (UART6_TX, SPI6_SCLK)
                            3.3V    [17] [18]    GPIO_27 (UART6_RX, SPI6_CS_0)
 (UART12_RFR, I2C12_SCL) GPIO_49    [19] [20]    GND
 (UART12_CTS, I2C12_SDA) GPIO_48    [21] [22]    GPIO_57 (UART14_RFR, I2C14_SCL)
 (UART12_TX, SPI12_SCLK) GPIO_50    [23] [24]    GPIO_51 (UART12_RX, SPI12_CS_0)
                             GND    [25] [26]    GPIO_55 (UART13_RX, SPI13_CS_0)
    (UART2_CTS, I2C2_SDA) GPIO_8    [27] [28]    GPIO_9 (UART2_RFR, I2C2_SCL)
   (UART7_RX, SPI7_CS_0) GPIO_31    [29] [30]    GND
   (UART7_CTS, I2C7_SDA) GPIO_28    [31] [32]    GPIO_30 (UART7_TX, SPI7_SCLK)
 (UART14_CTS, I2C14_SDA) GPIO_56    [33] [34]    GND
             (MI2S0_WS) GPIO_100    [35] [36]    GPIO_59 (UART14_RX, SPI14_CS_0)
 (UART14_TX, SPI14_SCLK) GPIO_58    [37] [38]    GPIO_98 (MI2S0_DATA0)
                             GND    [39] [40]    GPIO_99 (MI2S0_DATA1)
--------------------------------------------------------------------------------
```

### Output with --sysinfo flag

```bash
./q6a-pinout.py --sysinfo
```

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
......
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
