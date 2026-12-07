# Minimal QPSK Transceiver using RFSoC

RFSoC-based QPSK transceiver architecture and hardware-software integration study, covering digital modulation, FPGA implementation using Vivado, PYNQ-based control and embedded Linux platform development.

The project combines a Zynq FPGA platform development exercise with RFSoC transceiver architecture analysis and a reproducible complex-baseband QPSK reference simulation.

`RFSoC` `Vivado` `Verilog` `PYNQ` `PetaLinux` `Python` `AXI` `DSP`

---

## Contents

- [Project overview](#project-overview)
- [System architecture](#system-architecture)
- [Transmitter and receiver control](#transmitter-and-receiver-control)
- [FPGA hardware development](#fpga-hardware-development)
- [Embedded Linux platform](#embedded-linux-platform)
- [QPSK software reference model](#qpsk-software-reference-model)
- [Simulation results](#simulation-results)
- [Running the project](#running-the-project)
- [Implementation scope](#implementation-scope)

---

## Project overview

The objective is to explore a minimal QPSK transceiver on the RFSoC 4x2 platform while reducing hardware and software complexity. The architecture uses integrated RF data converters, programmable logic for digital signal processing and a processing system for control and data inspection.

A Zynq-based FPGA development exercise provides the foundation for hardware integration and the embedded Linux workflow.

| Component | Role |
| :--- | :--- |
| RFSoC 4x2 | Target RF transceiver platform |
| Zynq / PYNQ-Z2 | Processing-system and programmable-logic platform study |
| Vivado | RTL design, constraints, implementation and hardware export |
| PetaLinux 2020.1 | Embedded Linux project configuration |
| PYNQ | Python-based hardware control and data inspection |
| NumPy and Matplotlib | Independent software simulation and visualization |

---

## System architecture

The following diagram represents the target transceiver architecture, not a synthesized RFSoC block design.

```mermaid
flowchart TD
    PS["Processing system: Python / PYNQ"]
    TX["QPSK mapping and pulse shaping"]
    DAC["RF DAC / upconversion"]
    RF["RF channel"]
    ADC["RF ADC / downconversion"]
    RX["Decimation and frequency synchronization"]
    RRC["RRC filtering and timing synchronization"]
    DATA["Symbol recovery"]
    TX --> DAC --> RF --> ADC --> RX --> RRC --> DATA
    PS -. AXI / MMIO / DMA .-> TX
    PS -. AXI / MMIO / DMA .-> RX
    DATA -. data inspection .-> PS
```

The transmitter maps binary data onto complex I/Q symbols, shapes the signal and passes it to the RF transmit path. The receiver converts the incoming signal into digital samples, applies filtering and synchronization, and recovers the transmitted symbols.

---

## Transmitter and receiver control

The PYNQ control architecture uses memory-mapped registers for IP configuration and DMA-compatible buffers for transferring signal data between programmable logic and the processing system.

| Transmitter functionality | Receiver functionality |
| :--- | :--- |
| Core initialization and packet configuration | Decimated sample inspection |
| Transmit gain control | Coarse frequency synchronization |
| FFT and time-domain data capture | Root-raised-cosine filtering |
| Raw QPSK symbol retrieval | Timing synchronization and symbol inspection |

The hardware driver architecture studied is based on the [RFSoC QPSK demonstrator](https://github.com/strath-sdr/rfsoc_qpsk). Its hardware-specific drivers and FPGA IP are external to this repository.

---

## FPGA hardware development

The Zynq hardware development exercise includes a four-bit button-to-LED controller, pin constraints and a processing-system / programmable-logic design using AXI peripherals.

| File | Purpose |
| :--- | :--- |
| [LED controller](hardware/rtl/led_control.v) | Reconstructed Verilog implementation |
| [Pin constraints](hardware/constraints/slide_pin_assignments.xdc) | Recorded pin assignments; verify against the intended board before use |
| [LED controller testbench](hardware/testbench/led_control_tb.v) | Added exhaustive testbench covering all 16 input combinations |

### Vivado block design

![Vivado block design](images/vivado_block_design.png)

The design documents Zynq processing-system integration with AXI interconnect, GPIO and block RAM resources.

<details>
<summary><b>RTL implementation and validation</b></summary>

![LED controller source](images/led_controller_source.png)

![Vivado design validation](images/design_validation.png)

</details>

### Implemented FPGA design

![Implemented FPGA device view](images/implemented_design.png)

### Hardware export

![Vivado hardware export](images/hardware_export.png)

The hardware design was implemented in Vivado and the hardware export workflow was exercised. These results relate to the Zynq development exercise, not a complete RFSoC QPSK hardware implementation.

---

## Embedded Linux platform

The embedded Linux development workflow uses Ubuntu, PetaLinux 2020.1 and a board support package (BSP).

```mermaid
flowchart LR
    A["Vivado hardware design"] --> B["XSA export"]
    C["Board-specific BSP"] --> D["PetaLinux project"]
    B --> E["Hardware handoff"]
    D --> E
```

BSP-based project creation succeeded. Hardware import was attempted but encountered an invalid hardware handoff error, so a bootable custom Linux image was not verified. Board-specific BSP compatibility and tool versions must be checked before using the configuration.

[Embedded Linux workflow and reference commands](petalinux/workflow.md)

---

## QPSK software reference model

An independently reconstructed Python model accompanies the hardware study. It implements unit-energy complex-baseband QPSK, additive white Gaussian noise (AWGN), coherent hard-decision demodulation and BER estimation.

| Input bits | Normalized I | Normalized Q |
| :---: | :---: | :---: |
| 00 | +1/√2 | +1/√2 |
| 01 | +1/√2 | −1/√2 |
| 10 | −1/√2 | +1/√2 |
| 11 | −1/√2 | −1/√2 |

The model assumes ideal timing and carrier synchronization. It does not implement the full hardware filtering, synchronization or RF converter chain.

| Source file | Function |
| :--- | :--- |
| [qpsk.py](simulation/qpsk.py) | Modulation, demodulation and AWGN |
| [run_demo.py](simulation/run_demo.py) | BER sweep and plot generation |
| [test_qpsk.py](simulation/test_qpsk.py) | Symbol mapping, input validation and noise scaling tests |

---

## Simulation results

The software reference model uses 200,000 bits per Eb/N0 point, with a fixed random seed for repeatability.

### QPSK constellation

![Software QPSK constellation at 6 dB](results/software_constellation.png)

### BER performance

![Simulated and theoretical QPSK BER](results/software_ber.png)

| Eb/N0 (dB) | Bit errors | Simulated BER |
| ---: | ---: | ---: |
| 0 | 15,786 | 0.078930 |
| 2 | 7,383 | 0.036915 |
| 4 | 2,470 | 0.012350 |
| 6 | 511 | 0.002555 |
| 8 | 33 | 0.000165 |
| 10 | 1 | 0.000005 |

[Download numerical simulation results (CSV)](results/software_ber.csv)

The simulated BER decreases with increasing Eb/N0 and follows the theoretical coherent QPSK trend. These are software reference results, not RF hardware measurements.

---

## Running the project

### Python simulation

From the repository root, install the two required Python libraries:

```bash
python -m pip install numpy matplotlib
python simulation/run_demo.py
python -m unittest discover -s simulation -p "test_*.py"
```

The simulation regenerates the CSV and plots in the results directory. Three Python unit tests were previously executed successfully during reference-model preparation.

### Verilog controller

With Icarus Verilog installed, run:

```bash
iverilog -g2012 -o led_sim hardware/rtl/led_control.v hardware/testbench/led_control_tb.v
vvp led_sim
```

The testbench checks all 16 button combinations. This reconstructed HDL testbench has not been executed in the preparation environment.

---

## Implementation scope

The repository documents the RFSoC architecture study, Zynq FPGA implementation exercise, Vivado hardware export and PetaLinux project setup, alongside a reproducible QPSK software model.

A complete deployed RFSoC transceiver, bootable custom Linux image and physical RF BER or SNR measurements are not established by the available implementation evidence. Proprietary IP, bitstreams and licensed development resources are not distributed.

---

[Back to top](#minimal-qpsk-transceiver-using-rfsoc)
