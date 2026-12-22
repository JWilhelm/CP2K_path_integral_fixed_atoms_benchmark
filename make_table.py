#!/usr/bin/env python3
"""Compare outputs_current_master and outputs_pull_request with the reference; writes table_all_cases.md.

Usage: make_table.py [folder with the two output folders]   (only the Python standard library is used)
"""
import lzma
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
MEV = 27211.386
KT = 300.0 * 3.166811563e-6 * MEV  # meV
FORCE_CONSTANT = 0.34329
AMU = 1822.888486
MASS_H, MASS_C = 1.00794 * AMU, 12.0107 * AMU
N_BLOCKS = 20
N_SIGMA = 4.0
MOVED = 1.0e-6  # angstrom
COLUMNS = {"virial": 3, "primitive": 2, "temperature": 4}


def read_output(path):
    """Text of an output file, plain or compressed with xz."""
    return path.read_text() if path.exists() else lzma.open(f"{path}.xz", "rt").read()


def mean_and_error(values):
    size = len(values) // N_BLOCKS
    blocks = [sum(values[i * size:(i + 1) * size]) / size for i in range(N_BLOCKS)]
    mean = sum(blocks) / N_BLOCKS
    return mean, math.sqrt(sum((b - mean) ** 2 for b in blocks) / (N_BLOCKS - 1) / N_BLOCKS)


def read_input(case):
    text = (HERE / "inputs" / case / "run.inp").read_text()
    steps = int(re.search(r"NUM_STEPS (\d+)", text).group(1))
    block = re.search(r"&FIXED_ATOMS(.*?)&END", text, re.S)
    atoms, components = [], ""
    if block:
        components = re.search(r"COMPONENTS_TO_FIX (\w+)", block.group(1)).group(1)
        atoms = [int(i) for i in re.search(r"LIST ([\d ]+)", block.group(1)).group(1).split()]
    coordinates = [[float(x) for x in line.split()[1:4]] for line in re.search(r"&COORD\n(.*?)&END COORD", text, re.S).group(1).splitlines() if line.strip()]
    return steps, atoms, components, coordinates


def read_run(folder, case):
    """Means (total over all atoms, meV or K), largest displacement and largest bead spread of the fixed atoms (angstrom)."""
    steps, atoms, components, coordinates = read_input(case)
    result = {"atoms": len(coordinates), "fixed": len(atoms) * len(components)}
    energy = folder / case / "run-energy-1.dat"
    if not (energy.exists() or pathlib.Path(f"{energy}.xz").exists()):
        return {**result, "last_step": 0, "finished": False}
    rows = [line.split() for line in read_output(energy).splitlines() if line.strip() and "#" not in line]
    result["last_step"] = int(rows[-1][0])
    result["finished"] = "PROGRAM ENDED" in read_output(folder / case / "run.out")
    if result["finished"]:
        kept = rows[steps // 10 if case.startswith(("pairs", "osc")) else steps // 5:]
        for name, column in COLUMNS.items():
            unit = 1.0 if name == "temperature" else MEV
            mean, error = mean_and_error([float(r[column]) for r in kept])
            result[name] = (mean * unit, error * unit)
    if atoms:
        moved = 0.0
        frame = []
        for line in read_output(folder / case / "run-centroid-pos-1.xyz").splitlines():
            words = line.split()
            if len(words) == 4 and words[0].isalpha():
                frame.append([float(x) for x in words[1:]])
            else:
                frame = []
            if len(frame) == len(coordinates):
                moved = max(moved, max(abs(frame[a - 1]["XYZ".index(c)] - coordinates[a - 1]["XYZ".index(c)]) for a in atoms for c in components))
        result["moved"] = moved
        if components == "XYZ":
            gyration = [[float(x) for x in line.split()] for line in read_output(folder / case / "run-centroid-gyr-1.dat").splitlines() if "#" not in line]
            result["spread"] = max(row[a - 1] for row in gyration if len(row) == len(coordinates) for a in atoms)
    return result


def combine(terms):
    """Sum of factor*(mean, error) for independent runs."""
    return sum(f * m for f, (m, _) in terms), math.sqrt(sum((f * e) ** 2 for f, (_, e) in terms))


def reference(case, runs):
    """Kinetic energies (total, meV) and temperature expected for this case, from runs of the current CP2K master without fixed atoms."""
    run = runs[case]
    n_fixed = run["fixed"]
    if case.startswith("water"):
        number = re.search(r"fixed(\d+)", case).group(1)
        if number == "00":
            return {name: runs[case].get(name) for name in COLUMNS}
        heavy = runs[case.replace("fixed", "heavy")]
        classical = any(t in case for t in ("pile", "nose"))
        ref = {"virial": (heavy["virial"][0] - 0.5 * KT * n_fixed, heavy["virial"][1])}
        ref["primitive"] = (heavy["primitive"][0] - 0.5 * KT * n_fixed, heavy["primitive"][1]) if classical else None
        ref["temperature"] = heavy["temperature"] if classical else None
        return ref
    method = re.search(r"pairs_(\w+?_p\d\d)", case).group(1)
    if method.startswith("none"):
        return {name: None for name in COLUMNS}
    oscillator, pair = runs[f"oscillators_{method}"], runs[f"pairs_{method}_fixed00"]
    ref = {}
    for name in ("virial", "primitive"):
        ref[name] = combine([(n_fixed / 96, oscillator[name]), (1 - n_fixed / 96, pair[name])])
    n_free = 192 - n_fixed
    # CMD and BCMD have no thermostat on the centroid: its temperature depends on the start positions and velocities
    centroid_has_thermostat = not method.startswith(("cmd", "bcmd"))
    ref["temperature"] = combine([(n_fixed / n_free, oscillator["temperature"]), ((192 - 2 * n_fixed) / n_free, pair["temperature"])]) if centroid_has_thermostat else None
    return ref


def verdict(run, ref):
    if not run["finished"]:
        return f"stops at step {run['last_step']}"
    problems = []
    if run.get("moved", 0.0) > MOVED or run.get("spread", 0.0) > MOVED:
        problems.append("fixed atoms move")
    for name in COLUMNS:
        if ref[name] is None:
            continue
        sigma = math.hypot(run[name][1], ref[name][1])
        if abs(run[name][0] - ref[name][0]) > N_SIGMA * sigma:
            problems.append(name)
    return ", ".join(problems) if problems else "right"


def exact_per_coordinate(omega, beads):
    """Kinetic energy of a one-dimensional harmonic oscillator with this number of beads, meV."""
    kt = KT / MEV
    return 0.5 * KT * (1 + sum(omega**2 / (omega**2 + (2 * beads * kt * math.sin(math.pi * k / beads)) ** 2) for k in range(1, beads)))


def text(value, scale=1.0, digits=1):
    return "-" if value is None else f"{value[0] / scale:.{digits}f} ± {value[1] / scale:.{digits}f}"


cases = [line.split()[0] for line in (HERE / "inputs" / "cases.txt").read_text().splitlines()]
old = {c: read_run(ROOT / "outputs_current_master", c) for c in cases if (ROOT / "outputs_current_master" / c).exists()}
new = {c: read_run(ROOT / "outputs_pull_request", c) for c in cases if (ROOT / "outputs_pull_request" / c).exists()}
lines = [
    "# Table of all test cases", "",
    "Kinetic energies in meV per atom (total divided by the number of all atoms), temperatures in K, distances in Å; ± is the standard error. `cur` = the current CP2K master, `PR` = this pull request. `moved` = largest displacement of a fixed coordinate of the centroid, `spread` = largest radius of gyration of a fixed atom. `-` = no reference or not defined.", "",
    "## Cases with fixed atoms", "",
    "| case | moved cur | moved PR | spread cur | spread PR | virial ref | virial cur | virial PR | primitive ref | primitive cur | primitive PR | T ref | T cur | T PR | cur | PR |",
    "|" + "---|" * 16,
]
count = {"cur": 0, "PR": 0}
moving = {"cur": 0, "PR": 0}
n_cases = 0
for case in cases:
    if case not in old or not old[case]["fixed"]:
        continue
    n_cases += 1
    ref = reference(case, old)
    row, verdicts = [case], []
    a, b = old[case], new.get(case, {"finished": False, "last_step": 0, "atoms": 1})
    for key in ("moved", "spread"):
        row += [f"{r[key]:.6f}" if key in r else "-" for r in (a, b)]
    for name in COLUMNS:
        scale = 1.0 if name == "temperature" else a["atoms"]
        row += [text(ref[name], scale)] + [text(r.get(name), scale) for r in (a, b)]
    for label, r in (("cur", a), ("PR", b)):
        v = verdict(r, ref)
        verdicts.append(v)
        count[label] += v == "right"
        moving[label] += r.get("moved", 0.0) > MOVED
    lines.append("| " + " | ".join(row + verdicts) + " |")
lines += ["", f"Right: {count['cur']} of {n_cases} with the current CP2K master, {count['PR']} of {n_cases} with this pull request. Fixed atoms move in {moving['cur']} of {n_cases} cases with the current CP2K master and in {moving['PR']} of {n_cases} with this pull request.", ""]
lines += ["## Controls without fixed atoms", "", "| case | virial cur | primitive cur | T cur | exact at this number of beads | energy file with this pull request |", "|---|---|---|---|---|---|"]
for case in cases:
    if case not in old or old[case]["fixed"]:
        continue
    run = old[case]
    exact = "-"
    beads = int(re.search(r"_p(\d\d)", case).group(1))
    if re.search(r"_(pile|pile_pimd|nose)_p", case) and "cmd" not in case and not case.startswith("water"):
        relative = math.sqrt(FORCE_CONSTANT * (1 / MASS_H + 1 / MASS_C))
        value = 3 * exact_per_coordinate(math.sqrt(FORCE_CONSTANT / MASS_H), beads) if case.startswith("osc") else 1.5 * (0.5 * KT + exact_per_coordinate(relative, beads))
        exact = f"{value:.1f}"
    same = "-"
    if case in new:
        files = [ROOT / d / case / "run-energy-1.dat" for d in ("outputs_current_master", "outputs_pull_request")]
        without_time = [["".join(line.split()[:-1]) for line in read_output(f).splitlines()] for f in files]
        same = "identical in all digits" if without_time[0] == without_time[1] else "DIFFERENT"
    lines.append(f"| {case} | {text(run.get('virial'), run['atoms'])} | {text(run.get('primitive'), run['atoms'])} | {text(run.get('temperature'))} | {exact} | {same} |")
(ROOT / "table_all_cases.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
