# Embedded Linux workflow

Historical environment: VirtualBox, Ubuntu 18.04.4 (slide 38), Vivado and PetaLinux 2020.1. Slide 37 names a Zybo Z7-20 BSP; slide 57 actually shows `xilinx-zc702-v2020.1-final.bsp`. These are different boards. The original board/BSP combination must not be assumed compatible.

The BSP creation screenshot reports success. Slide 62 shows extraction of `led_control.xsa` into `led_control.bit`, `xsa.json` and `xsa.xml`. Slide 63 reports HDF 64-4 (invalid hardware handoff file), Hsi 55-1451, and Kconfig generation failure. Thus hardware import was attempted, not verified.

## Reference commands (not a tested build script)

Use a compatible tool version, board-specific BSP and complete Vivado XSA exported for the intended hardware.

```bash
source /path/to/petalinux/settings.sh
petalinux-create -t project -s /path/to/compatible-board.bsp -n qpsk_platform
cd qpsk_platform
petalinux-config --get-hw-description=/path/to/xsa-directory
```

The last command requires a valid handoff and matching platform. Check the board selection, tool versions and complete export before proceeding. Kernel, root filesystem and device tree configuration and boot-image generation were not completed in the presentation. No bootable image is supplied here.
