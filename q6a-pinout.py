#!/usr/bin/env python3
"""
Radxa Q6A GPIO Pinout Tool
Display Radxa Q6A 40-pin GPIO header information, similar to Raspberry Pi's pinout tool
"""

import argparse
import re
import subprocess
import sys
from typing import Dict, List, Optional


# ANSI Color Codes
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"

    # Pin type colors
    POWER_5V = "\033[91m"  # Red - 5V
    POWER_3V3 = "\033[93m"  # Yellow - 3.3V
    GND = "\033[90m"  # Gray - GND
    SPI = "\033[94m"  # Blue - SPI
    I2C = "\033[96m"  # Cyan - I2C
    UART = "\033[92m"  # Green - UART
    MI2S = "\033[95m"  # Purple - MI2S
    GPIO = "\033[97m"  # White - GPIO

    # Status colors
    USED = "\033[33m"  # Orange - Used
    UNUSED = "\033[37m"  # White - Unused


# Pin definitions
PIN_DEFINITIONS = {
    1: {"name": "3.3V", "type": "POWER", "gpio": None, "functions": []},
    2: {"name": "5V", "type": "POWER", "gpio": None, "functions": []},
    3: {
        "name": "GPIO_24",
        "type": "GPIO",
        "gpio": 24,
        "functions": ["UART6_CTS", "I2C6_SDA", "SPI6_MISO"],
    },
    4: {"name": "5V", "type": "POWER", "gpio": None, "functions": []},
    5: {
        "name": "GPIO_25",
        "type": "GPIO",
        "gpio": 25,
        "functions": ["UART6_RFR", "I2C6_SCL", "SPI6_MOSI"],
    },
    6: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    7: {"name": "GPIO_96", "type": "GPIO", "gpio": 96, "functions": ["PRI_MI2S_MCLK"]},
    8: {
        "name": "GPIO_22",
        "type": "GPIO",
        "gpio": 22,
        "functions": ["UART5_TX", "SPI5_SCLK"],
    },
    9: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    10: {
        "name": "GPIO_23",
        "type": "GPIO",
        "gpio": 23,
        "functions": ["UART5_RX", "SPI5_CS_0"],
    },
    11: {
        "name": "GPIO_29",
        "type": "GPIO",
        "gpio": 29,
        "functions": ["UART7_RFR", "I2C7_SCL", "SPI7_MOSI"],
    },
    12: {"name": "GPIO_97", "type": "GPIO", "gpio": 97, "functions": ["MI2S0_SCK"]},
    13: {
        "name": "GPIO_0",
        "type": "GPIO",
        "gpio": 0,
        "functions": ["UART0_CTS", "I2C0_SDA", "SPI0_MISO", "I3C0_SDA"],
    },
    14: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    15: {
        "name": "GPIO_1",
        "type": "GPIO",
        "gpio": 1,
        "functions": ["UART0_RFR", "I2C0_SCL", "SPI0_MOSI", "I3C0_SCL"],
    },
    16: {
        "name": "GPIO_26",
        "type": "GPIO",
        "gpio": 26,
        "functions": ["UART6_TX", "SPI6_SCLK"],
    },
    17: {"name": "3.3V", "type": "POWER", "gpio": None, "functions": []},
    18: {
        "name": "GPIO_27",
        "type": "GPIO",
        "gpio": 27,
        "functions": ["UART6_RX", "SPI6_CS_0"],
    },
    19: {
        "name": "GPIO_49",
        "type": "GPIO",
        "gpio": 49,
        "functions": ["UART12_RFR", "I2C12_SCL", "SPI12_MOSI"],
    },
    20: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    21: {
        "name": "GPIO_48",
        "type": "GPIO",
        "gpio": 48,
        "functions": ["UART12_CTS", "I2C12_SDA", "SPI12_MISO"],
    },
    22: {
        "name": "GPIO_57",
        "type": "GPIO",
        "gpio": 57,
        "functions": ["UART14_RFR", "I2C14_SCL", "SPI14_MOSI"],
    },
    23: {
        "name": "GPIO_50",
        "type": "GPIO",
        "gpio": 50,
        "functions": ["UART12_TX", "SPI12_SCLK", "SPI14_CS_3"],
    },
    24: {
        "name": "GPIO_51",
        "type": "GPIO",
        "gpio": 51,
        "functions": ["UART12_RX", "SPI12_CS_0"],
    },
    25: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    26: {
        "name": "GPIO_55",
        "type": "GPIO",
        "gpio": 55,
        "functions": ["UART13_RX", "SPI13_CS_0", "SPI12_CS_1"],
    },
    27: {
        "name": "GPIO_8",
        "type": "GPIO",
        "gpio": 8,
        "functions": ["UART2_CTS", "I2C2_SDA", "SPI2_MISO"],
    },
    28: {
        "name": "GPIO_9",
        "type": "GPIO",
        "gpio": 9,
        "functions": ["UART2_RFR", "I2C2_SCL", "SPI2_MOSI"],
    },
    29: {
        "name": "GPIO_31",
        "type": "GPIO",
        "gpio": 31,
        "functions": ["UART7_RX", "SPI7_CS_0"],
    },
    30: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    31: {
        "name": "GPIO_28",
        "type": "GPIO",
        "gpio": 28,
        "functions": ["UART7_CTS", "I2C7_SDA", "SPI7_MISO"],
    },
    32: {
        "name": "GPIO_30",
        "type": "GPIO",
        "gpio": 30,
        "functions": ["UART7_TX", "SPI7_SCLK"],
    },
    33: {
        "name": "GPIO_56",
        "type": "GPIO",
        "gpio": 56,
        "functions": ["UART14_CTS", "I2C14_SDA", "SPI14_MISO"],
    },
    34: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    35: {"name": "GPIO_100", "type": "GPIO", "gpio": 100, "functions": ["MI2S0_WS"]},
    36: {
        "name": "GPIO_59",
        "type": "GPIO",
        "gpio": 59,
        "functions": ["UART14_RX", "SPI14_CS_0"],
    },
    37: {
        "name": "GPIO_58",
        "type": "GPIO",
        "gpio": 58,
        "functions": ["UART14_TX", "SPI14_SCLK"],
    },
    38: {"name": "GPIO_98", "type": "GPIO", "gpio": 98, "functions": ["MI2S0_DATA0"]},
    39: {"name": "GND", "type": "GND", "gpio": None, "functions": []},
    40: {"name": "GPIO_99", "type": "GPIO", "gpio": 99, "functions": ["MI2S0_DATA1"]},
}


def run_command(cmd: List[str]) -> Optional[str]:
    """Run a command and return its output"""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            return result.stdout.strip()
        return None
    except Exception:
        return None


def get_gpio_info() -> Dict[int, Dict]:
    """Get GPIO status information
    Returns a dictionary keyed by physical pin number (1-40), not GPIO line number
    """
    gpio_info = {}

    # Try to get gpioinfo output
    output = run_command(["gpioinfo", "gpiochip4"])
    if not output:
        return gpio_info

    # Parse gpioinfo output
    # Format1: line   0:     "PIN_13"       unused   input  active-high
    # Format2: line  22:      "PIN_8"       unused  output  active-high
    # Format3: line  42:      unnamed "blue:status" output active-high [used]
    for line in output.split("\n"):
        # Only match PIN_xx format lines
        # Format: line NUM: "PIN_XX" [CONSUMER] unused/used input/output active-xxx [used]
        match = re.search(
            r'line\s+(\d+):\s+"PIN_(\d+)"\s+(?:"([^"]+)")?\s*(unused|used)\s+(input|output)\s+(active-\w+)',
            line,
        )
        if match:
            line_num = int(match.group(1))  # GPIO line number
            physical_pin = int(
                match.group(2)
            )  # Physical pin number extracted from PIN_5
            consumer = match.group(3) if match.group(3) else ""
            used_status = match.group(4)  # 'unused' or 'used'
            direction = match.group(5)
            active = match.group(6)

            # Check if there's a [used] marker at the end of the line
            is_used = used_status == "used" or "[used]" in line

            # Use physical pin number as key
            gpio_info[physical_pin] = {
                "line_num": line_num,
                "consumer": consumer,
                "used": is_used,
                "direction": direction,
                "active": active,
            }

    return gpio_info


def get_pin_color(
    pin_def: Dict, gpio_info: Optional[Dict] = None, pin_num: int = 0
) -> str:
    """Return color based on pin type"""
    pin_type = pin_def["type"]

    if pin_type == "POWER":
        if "5V" in pin_def["name"]:
            return Colors.POWER_5V
        else:
            return Colors.POWER_3V3
    elif pin_type == "GND":
        return Colors.GND
    elif pin_type == "GPIO":
        # Check if used (query using physical pin number)
        if gpio_info and pin_num in gpio_info:
            if gpio_info[pin_num]["used"]:
                return Colors.USED

        # Determine color based on function
        functions = pin_def.get("functions", [])
        if any("I2C" in f or "I3C" in f for f in functions):
            return Colors.I2C
        elif any("SPI" in f for f in functions):
            return Colors.SPI
        elif any("UART" in f for f in functions):
            return Colors.UART
        elif any("MI2S" in f or "PWM" in f for f in functions):
            return Colors.MI2S

        return Colors.GPIO

    return Colors.RESET


def colorize_function(func: str) -> str:
    """Add color to function name based on its type"""
    if "UART" in func:
        return f"{Colors.UART}{func}{Colors.RESET}"
    elif "I2C" in func or "I3C" in func:
        return f"{Colors.I2C}{func}{Colors.RESET}"
    elif "SPI" in func:
        return f"{Colors.SPI}{func}{Colors.RESET}"
    elif "MI2S" in func or "PWM" in func:
        return f"{Colors.MI2S}{func}{Colors.RESET}"
    else:
        return func


def format_pin_line(left_pin: int, right_pin: int, gpio_info: Dict) -> str:
    """Format a single pin line
    Format: (function) GPIO_name    [PIN#] [PIN#]    GPIO_name (function)
    Left side right-aligned, right side left-aligned, PIN numbers centered, 4 spaces between sections
    """
    left_def = PIN_DEFINITIONS[left_pin]
    right_def = PIN_DEFINITIONS[right_pin]

    left_color = get_pin_color(left_def, gpio_info, left_pin)
    right_color = get_pin_color(right_def, gpio_info, right_pin)

    # Calculate actual display length (without ANSI color codes)
    def visual_len(s):
        """Calculate visible length after removing ANSI color codes"""
        import re

        return len(re.sub(r"\033\[[0-9;]+m", "", s))

    # Build left side
    left_name = left_def["name"]
    left_funcs_raw = left_def["functions"][:2] if left_def["functions"] else []

    # Colorize each function separately
    left_funcs_colored = ", ".join([colorize_function(f) for f in left_funcs_raw]) if left_funcs_raw else ""

    # Left: (function) GPIO_name [status]
    if left_funcs_colored:
        left_text = f"({left_funcs_colored}) {left_color}{Colors.BOLD}{left_name}{Colors.RESET}"
    else:
        left_text = f"{left_color}{Colors.BOLD}{left_name}{Colors.RESET}"

    # Add status marker (used) - query using physical pin number
    if left_pin in gpio_info:
        info = gpio_info[left_pin]
        if info["used"]:
            consumer = info["consumer"][:8] if info["consumer"] else "used"
            left_text += f" {Colors.USED}[{consumer}]{Colors.RESET}"

    # Build right side
    right_name = right_def["name"]
    right_funcs_raw = right_def["functions"][:2] if right_def["functions"] else []

    # Colorize each function separately
    right_funcs_colored = ", ".join([colorize_function(f) for f in right_funcs_raw]) if right_funcs_raw else ""

    # Right: GPIO_name [status] (function)
    right_text = f"{right_color}{Colors.BOLD}{right_name}{Colors.RESET}"

    # Add status marker (used) - query using physical pin number
    if right_pin in gpio_info:
        info = gpio_info[right_pin]
        if info["used"]:
            consumer = info["consumer"][:8] if info["consumer"] else "used"
            right_text += f" {Colors.USED}[{consumer}]{Colors.RESET}"

    # Add function description
    if right_funcs_colored:
        right_text += f" ({right_funcs_colored})"

    # PIN numbers (bold)
    left_pin_str = f"{Colors.BOLD}[{left_pin:>2}]{Colors.RESET}"
    right_pin_str = f"{Colors.BOLD}[{right_pin:>2}]{Colors.RESET}"

    # Left side fixed width 50, right-aligned
    left_width = 32
    left_visual = visual_len(left_text)
    left_padding = " " * max(0, left_width - left_visual)

    # Build complete line: left padding + left content + 4 spaces + [left PIN] [right PIN] + 4 spaces + right content
    return (
        f"{left_padding}{left_text}    {left_pin_str} {right_pin_str}    {right_text}"
    )


def print_header():
    """Print header information"""
    print(f"\n{Colors.BOLD}{'=' * 80}{Colors.RESET}")
    print(f"{Colors.BOLD}{'Radxa Dragon Q6A - 40-Pin GPIO Header':^80}{Colors.RESET}")
    print(f"{Colors.BOLD}{'=' * 80}{Colors.RESET}\n")


def print_legend():
    """Print legend"""
    print(f"\n{Colors.BOLD}{'Pin Type Legend:'}{Colors.RESET}")
    print(
        f"  {Colors.POWER_5V}●{Colors.RESET} 5V Power   "
        f"{Colors.POWER_3V3}●{Colors.RESET} 3.3V Power  "
        f"{Colors.GND}●{Colors.RESET} Ground (GND)"
    )
    print(
        f"  {Colors.I2C}●{Colors.RESET} I2C        "
        f"{Colors.SPI}●{Colors.RESET} SPI         "
        f"{Colors.UART}●{Colors.RESET} UART"
    )
    print(
        f"  {Colors.MI2S}●{Colors.RESET} MI2S       "
        f"{Colors.GPIO}●{Colors.RESET} GPIO        "
        f"{Colors.USED}●{Colors.RESET} Used"
    )
    print()


def print_pinout(gpio_info: Dict):
    """Print pin layout"""
    print_header()
    print_legend()

    print(f"{Colors.BOLD}{'Pin Layout:'}{Colors.RESET}")
    print(
        f"{Colors.BOLD}{'Format: (function) GPIO_name [PIN#] [PIN#] GPIO_name (function)'}{Colors.RESET}"
    )
    print(f"{'-' * 80}")

    for i in range(1, 40, 2):
        print(format_pin_line(i, i + 1, gpio_info))

    print(f"{'-' * 80}\n")


def get_system_info() -> Dict[str, str]:
    """Get detailed system information"""
    info = {}

    # Get OS information
    try:
        with open("/etc/os-release", "r") as f:
            os_data = {}
            for line in f:
                if "=" in line:
                    key, value = line.strip().split("=", 1)
                    os_data[key] = value.strip('"')

            if "PRETTY_NAME" in os_data and "VERSION_CODENAME" in os_data:
                info["os"] = (
                    f"{os_data['PRETTY_NAME']} ({os_data['VERSION_CODENAME'].title()})"
                )
            elif "PRETTY_NAME" in os_data:
                info["os"] = os_data["PRETTY_NAME"]
    except:
        pass

    # Get architecture
    uname_m = run_command(["uname", "-m"])
    if uname_m:
        info["arch"] = uname_m

    # Get host model
    try:
        # Try to read from device tree
        with open("/proc/device-tree/model", "r") as f:
            model = f.read().strip("\x00").strip()
            if model:
                info["host"] = model
    except:
        # If failed, try other sources
        hostname = run_command(["hostname"])
        if hostname:
            info["host"] = hostname

    # Get kernel version
    uname_r = run_command(["uname", "-r"])
    if uname_r:
        info["kernel"] = f"Linux {uname_r}"

    # Get Shell
    shell_env = run_command(["sh", "-c", "echo $SHELL"])
    if shell_env:
        shell_name = shell_env.split("/")[-1]
        # Get shell version
        if shell_name == "bash":
            shell_ver = run_command(["bash", "--version"])
            if shell_ver:
                ver = shell_ver.split("\n")[0].split()[3]
                info["shell"] = f"bash {ver}"
        elif shell_name == "zsh":
            shell_ver = run_command(["zsh", "--version"])
            if shell_ver:
                ver = shell_ver.split()[1]
                info["shell"] = f"zsh {ver}"
        else:
            info["shell"] = shell_name

    # Get terminal
    tty = run_command(["tty"])
    if tty:
        info["terminal"] = tty

    # Get CPU information
    try:
        with open("/proc/cpuinfo", "r") as f:
            cpu_model = None
            cpu_count = 0
            max_freq = None

            for line in f:
                if line.startswith("model name"):
                    cpu_model = line.split(":")[1].strip()
                elif line.startswith("Hardware"):
                    cpu_model = line.split(":")[1].strip()
                elif line.startswith("processor"):
                    cpu_count += 1

            # Try to get CPU frequency
            try:
                with open(
                    "/sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq", "r"
                ) as freq_file:
                    max_freq_khz = int(freq_file.read().strip())
                    max_freq = max_freq_khz / 1000000  # Convert to GHz
            except:
                pass

            if cpu_model:
                if max_freq:
                    info["cpu"] = f"{cpu_model} ({cpu_count}) @ {max_freq:.2f} GHz"
                else:
                    info["cpu"] = f"{cpu_model} ({cpu_count})"
    except:
        pass

    # If not obtained from /proc/cpuinfo, try lscpu
    if "cpu" not in info:
        lscpu_output = run_command(["lscpu"])
        if lscpu_output:
            cpu_model = None
            cpu_count = None
            max_freq = None

            for line in lscpu_output.split("\n"):
                if "Model name" in line:
                    cpu_model = line.split(":")[1].strip()
                elif line.startswith("CPU(s):"):
                    cpu_count = line.split(":")[1].strip()
                elif "CPU max MHz" in line:
                    max_freq_mhz = float(line.split(":")[1].strip())
                    max_freq = max_freq_mhz / 1000

            if cpu_model and cpu_count:
                if max_freq:
                    info["cpu"] = f"{cpu_model} ({cpu_count}) @ {max_freq:.2f} GHz"
                else:
                    info["cpu"] = f"{cpu_model} ({cpu_count})"

    # Get GPU information
    glxinfo = run_command(["glxinfo", "-B"])
    if glxinfo:
        for line in glxinfo.split("\n"):
            if "OpenGL renderer" in line:
                gpu = line.split(":")[1].strip()
                info["gpu"] = f"{gpu} [Integrated]"
                break

    # Get memory information
    try:
        with open("/proc/meminfo", "r") as f:
            mem_total = 0
            mem_available = 0
            swap_total = 0
            swap_free = 0

            for line in f:
                if line.startswith("MemTotal:"):
                    mem_total = int(line.split()[1]) / 1024 / 1024  # Convert to GiB
                elif line.startswith("MemAvailable:"):
                    mem_available = int(line.split()[1]) / 1024 / 1024
                elif line.startswith("SwapTotal:"):
                    swap_total = int(line.split()[1]) / 1024 / 1024
                elif line.startswith("SwapFree:"):
                    swap_free = int(line.split()[1]) / 1024 / 1024

            mem_used = mem_total - mem_available
            mem_percent = (mem_used / mem_total * 100) if mem_total > 0 else 0
            info["memory"] = (
                f"{mem_used:.2f} GiB / {mem_total:.2f} GiB ({mem_percent:.0f}%)"
            )

            swap_used = swap_total - swap_free
            swap_percent = (swap_used / swap_total * 100) if swap_total > 0 else 0
            if swap_total > 0:
                info["swap"] = (
                    f"{swap_used:.2f} GiB / {swap_total:.2f} GiB ({swap_percent:.0f}%)"
                )
            else:
                info["swap"] = "0 B / 0 B (0%)"
    except:
        pass

    # Get disk information
    df_output = run_command(["df", "-h"])
    if df_output:
        disks = []
        for line in df_output.split("\n")[1:]:  # Skip header line
            parts = line.split()
            if len(parts) >= 6:
                filesystem = parts[0]
                size = parts[1]
                used = parts[2]
                use_percent = parts[4]
                mount = parts[5]

                # Only show major mount points
                if mount in ["/", "/boot", "/home", "/config"] or mount.startswith(
                    "/mnt"
                ):
                    # Get filesystem type
                    df_T = run_command(["df", "-T", mount])
                    fstype = "unknown"
                    if df_T:
                        for df_line in df_T.split("\n")[1:]:
                            df_parts = df_line.split()
                            if len(df_parts) >= 2:
                                fstype = df_parts[1]
                                break

                    disks.append(f"{mount}: {used} / {size} ({use_percent}) - {fstype}")

        if disks:
            info["disks"] = disks

    # Get network information
    ip_output = run_command(["ip", "-o", "-4", "addr", "show"])
    if ip_output:
        local_ips = []
        for line in ip_output.split("\n"):
            parts = line.split()
            if len(parts) >= 4:
                iface = parts[1]
                ip_addr = parts[3]
                # Skip lo interface
                if iface != "lo":
                    local_ips.append(f"{iface}: {ip_addr}")

        if local_ips:
            info["local_ips"] = local_ips

    # Get Locale
    locale_output = run_command(["locale"])
    if locale_output:
        for line in locale_output.split("\n"):
            if line.startswith("LANG="):
                locale = line.split("=")[1].strip('"')
                info["locale"] = locale
                break

    return info


def print_system_info():
    """Print detailed system information"""
    info = get_system_info()

    print(f"{Colors.BOLD}{'System Information:'}{Colors.RESET}")

    # Print in specified format
    if "os" in info and "arch" in info:
        print(f"  OS: {info['os']} {info['arch']}")
    elif "os" in info:
        print(f"  OS: {info['os']}")

    if "host" in info:
        print(f"  Host: {info['host']}")

    if "kernel" in info:
        print(f"  Kernel: {info['kernel']}")

    if "shell" in info:
        print(f"  Shell: {info['shell']}")

    if "terminal" in info:
        print(f"  Terminal: {info['terminal']}")

    if "cpu" in info:
        print(f"  CPU: {info['cpu']}")

    if "gpu" in info:
        print(f"  GPU: {info['gpu']}")

    if "memory" in info:
        print(f"  Memory: {info['memory']}")

    if "swap" in info:
        print(f"  Swap: {info['swap']}")

    if "disks" in info:
        for i, disk in enumerate(info["disks"]):
            if i == 0:
                print(
                    f"  Disk ({disk.split(':')[0]}): {':'.join(disk.split(':')[1:]).strip()}"
                )
            else:
                print(
                    f"  Disk ({disk.split(':')[0]}): {':'.join(disk.split(':')[1:]).strip()}"
                )

    if "local_ips" in info:
        for ip_info in info["local_ips"]:
            iface, ip = ip_info.split(": ")
            print(f"  Local IP ({iface}): {ip}")

    if "locale" in info:
        print(f"  Locale: {info['locale']}")

    print()


def print_gpio_details(gpio_info: Dict):
    """Print detailed GPIO status
    gpio_info keys are now physical pin numbers (1-40)
    """
    used_gpios = {pin_num: info for pin_num, info in gpio_info.items() if info["used"]}

    if used_gpios:
        print(f"{Colors.BOLD}{'Currently Used GPIO Pins:'}{Colors.RESET}")
        for pin_num, info in sorted(used_gpios.items()):
            consumer = info["consumer"] if info["consumer"] else "unknown"
            direction = info["direction"]
            line_num = info["line_num"]
            print(
                f"  {Colors.USED}Pin {pin_num:>2}{Colors.RESET}: GPIO Line {line_num:<3} - {consumer:<15} ({direction})"
            )
        print()


def main():
    """Main function"""
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Display Radxa Q6A 40-pin GPIO header information",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-s",
        "--sysinfo",
        action="store_true",
        help="显示系统信息 (Show system information)",
    )

    args = parser.parse_args()

    try:
        # Check if running on Q6A device
        if not run_command(["which", "gpioinfo"]):
            print(f"{Colors.BOLD}Warning: gpioinfo command not found{Colors.RESET}")
            print("Please ensure libgpiod tools are installed: sudo apt install gpiod")
            print("\nDisplaying pin definitions (no status information):\n")
            gpio_info = {}
        else:
            # Get GPIO status
            gpio_info = get_gpio_info()

        # Display system information only if --sysinfo flag is provided
        if args.sysinfo:
            print_system_info()

        # Display pin layout
        print_pinout(gpio_info)

        # Display detailed GPIO status
        if gpio_info:
            print_gpio_details(gpio_info)

    except KeyboardInterrupt:
        print(f"\n\n{Colors.BOLD}Cancelled{Colors.RESET}\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.BOLD}Error: {e}{Colors.RESET}\n", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
