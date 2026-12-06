# DAC Resolution Study: 10-bit vs 8-bit vs 6-bit

## 1. Hand-Drawn Block Diagram / Pictorial Explanation

The photograph below shows the hand-drawn block diagram explaining the DAC resolution study.

<img width="1116" height="1600" alt="block diagram" src="https://github.com/user-attachments/assets/45716bfd-280b-43fe-aa34-828d49e03c94" />


## 2. Handwritten Predictions, Calculations and Step 4

### Predictions and calculations

![Handwritten calculations](images/step_3.jpeg)

### Step 4 solution

![Handwritten Step 4 solution](images/step_4.jpeg)

## 3. All Source Code

The complete Verilog, TL-Verilog, testbench and Python comparison source files are included in this repository.

| Source file | Purpose |
|---|---|
| `src/module/avsddac.v` | 8-bit DAC implementation |
| `src/module/avsddac_6bit.v` | 6-bit DAC implementation |
| `backup/original/avsddac.v` | Original 10-bit DAC implementation |
| `src/module/vsdbabysoc.v` | SoC wrapper used in the experiment |
| `src/module/vsdbabysoc_10bit_backup.v` | 10-bit SoC wrapper backup |
| `src/module/rvmyth.tlv` | RVMYTH TL-Verilog source |
| `src/module/testbench.v` | Main simulation testbench |
| `verification/dac_8bit_tb.v` | 8-bit DAC testbench |
| `verification/dac_6bit_tb.v` | 6-bit DAC testbench |
| `verification/compare_dac.py` | RMS error comparison script |

Supporting RTL, PLL, library and required project files are included in `src/`.

## 4. Simulation Inputs and Outputs

### Simulation Inputs

- Reference voltage: 0 V to 3.3 V.
- 8-bit input codes: 0, 1, 128, 255.
- 6-bit input codes: 0, 1, 32, 63.
- Delay between testbench input codes: 10 ns.
- Full SoC testbench: REF toggles every 100 ns and VCO_IN every 41.665 ns.
- Full SoC simulation runs for 600 iterations.

### Simulation Commands

Run the standalone simulations from the verification directory.

- 8-bit: `iverilog -g2012 -s dac_8bit_tb -o dac_8bit_test.out ../src/module/avsddac.v dac_8bit_tb.v`
- 6-bit: `iverilog -g2012 -s dac_6bit_tb -o dac_6bit_test.out ../src/module/avsddac_6bit.v dac_6bit_tb.v`
- Run simulations using `vvp` and save output using `tee`.
- Compare results using `python3 compare_dac.py`.

### Simulation Waveforms

**10-bit DAC**

![10-bit waveform](images/dac_10bit_waveform.png)

**8-bit DAC**

![8-bit waveform](images/dac_8bit_waveform.png)

**6-bit DAC**

![6-bit waveform](images/dac_6bit_waveform.png)

### Error Analysis

![8-bit error analysis](images/dac_8bit_error_analysis.png)

![DAC error comparison](images/dac_error_analysis.png)

### Simulation Files and Logs

- `verification/dac_10bit.vcd`
- `verification/dac_8bit.vcd`
- `verification/dac_6bit.vcd`
- `verification/dac_8bit_simulation.log`
- `verification/dac_6bit_simulation.log`
- `verification/dac_comparison.log`
- `verification/dac_8bit_tb.v`
- `verification/dac_6bit_tb.v`
- `verification/compare_dac.py`
- `verification/dac_6bit.gtkw`

VCD waveforms can be opened using GTKWave.

## 5. Conclusion

The 10-bit DAC provides finer voltage resolution than the 8-bit and 6-bit DACs.
Reducing the resolution increases the LSB size and quantization error.
The measured RMS difference between the 6-bit and 10-bit DAC outputs was 22.781 mV.
The theoretical 6-bit quantization RMS error is 15.121 mV, calculated as LSB/sqrt(12).
These values represent different quantities: the measured value compares two DAC outputs, while the theoretical value estimates quantization error relative to an ideal signal.
