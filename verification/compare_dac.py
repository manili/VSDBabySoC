import math

def read_vcd(filename):
    scopes = []
    ids = {}
    state = {}
    samples = []

    input_id = None
    output_id = None

    with open(filename) as f:
        lines = f.readlines()

    for line in lines:
        p = line.split()

        if not p:
            continue

        if p[0] == "$scope":
            scopes.append(p[2])

        elif p[0] == "$upscope":
            scopes.pop()

        elif p[0] == "$var":
            name = p[4]
            ident = p[3]

            if name == "RV_TO_DAC" and scopes == [
                "vsdbabysoc_tb", "uut"
            ]:
                input_id = ident

            if name == "OUT" and scopes == ["vsdbabysoc_tb"]:
                output_id = ident

        elif p[0] == "$enddefinitions":
            break

    current_time = 0
    input_changed = False

    def save_sample():
        if input_changed and input_id in state and output_id in state:
            try:
                code = int(state[input_id], 2)
                voltage = float(state[output_id])
                samples.append((current_time, code, voltage))
            except ValueError:
                pass

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if line.startswith("#"):
            save_sample()
            current_time = int(line[1:])
            input_changed = False

        elif line.startswith("b") or line.startswith("B"):
            p = line.split()
            if len(p) == 2:
                state[p[1]] = p[0][1:]
                if p[1] == input_id:
                    input_changed = True

        elif line.startswith("r") or line.startswith("R"):
            p = line.split()
            if len(p) == 2:
                state[p[1]] = p[0][1:]

        elif line[0] in "01xzXZ":
            ident = line[1:]
            state[ident] = line[0]
            if ident == input_id:
                input_changed = True

    save_sample()
    return samples


s6 = read_vcd("dac_6bit.vcd")
s10 = read_vcd("dac_10bit.vcd")

print("6-bit samples:", len(s6))
print("10-bit samples:", len(s10))

if not s6 or not s10:
    raise SystemExit("ERROR: Could not extract samples.")

if len(s6) != len(s10):
    raise SystemExit("ERROR: Sample counts differ.")

errors = []

for a, b in zip(s6, s10):
    if a[0] != b[0] or a[1] != b[1]:
        raise SystemExit("ERROR: Input sequences do not match.")

    errors.append(a[2] - b[2])

rms = math.sqrt(sum(e * e for e in errors) / len(errors))
maximum = max(abs(e) for e in errors)

print("\nActual 6-bit vs 10-bit comparison")
print("----------------------------------")
print("Number of samples:", len(errors))
print("RMS error:", rms, "V")
print("Maximum absolute error:", maximum, "V")
print("RMS error:", rms * 1000, "mV")
print("Maximum error:", maximum * 1000, "mV")

print("\nTheoretical 6-bit LSB/sqrt(12):",
      (3.3 / 63) / math.sqrt(12), "V")
