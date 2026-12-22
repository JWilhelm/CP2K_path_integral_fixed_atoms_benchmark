#!/usr/bin/env python3
"""Write all inputs of the test set into inputs/<case>/run.inp and the list inputs/cases.txt (case name, MPI ranks)."""
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "inputs"
FORCE_CONSTANT = 0.34329  # hartree/bohr^2, a hydrogen atom oscillates with 3000 cm^-1 about a fixed centre
N_PAIRS = 32
TEMPERATURE = 300.0

# thermostat name: (propagator, harmonic integrator, NRESPA, section)
THERMOSTATS = {
    "piglet": ("RPMD", "EXACT", 1, "&PIGLET\n      MATRICES_FILE_NAME ./PIGLET_P12_300K\n      SMATRIX_INIT DIAGONAL\n    &END PIGLET"),
    "pile": ("RPMD", "EXACT", 1, "&PILE\n      LAMBDA 0.5\n      TAU 100\n    &END PILE"),
    "pile_pimd": ("PIMD", "EXACT", 1, "&PILE\n      LAMBDA 0.5\n      TAU 100\n    &END PILE"),
    "nose": ("PIMD", "NUMERIC", 10, "&NOSE\n      NNOS 3\n    &END NOSE"),
    "qtb_fp0": ("RPMD", "EXACT", 1, "&QTB\n      FP 0\n      LAMBCUT 2.0\n      LAMBDA 0.5\n      NF 128\n      TAU 100.0\n      TAUCUT 1.0\n    &END QTB"),
    "qtb_fp1": ("RPMD", "EXACT", 1, "&QTB\n      FP 1\n      LAMBCUT 2.0\n      LAMBDA 0.5\n      NF 128\n      TAU 100.0\n      TAUCUT 1.0\n    &END QTB"),
    "cmd_pile": ("CMD", "EXACT", 1, "&NORMALMODE\n      GAMMA 8\n    &END NORMALMODE\n    &PILE\n      LAMBDA 0.5\n    &END PILE"),
    "cmd_nose": ("CMD", "NUMERIC", 10, "&NORMALMODE\n      GAMMA 8\n    &END NORMALMODE\n    &NOSE\n      NNOS 3\n    &END NOSE"),
    "bcmd": ("BCMD", "EXACT", 1, ""),
    "none": ("RPMD", "EXACT", 1, ""),
}


def constraint(fixed, components):
    if not fixed:
        return ""
    return (
        "  &CONSTRAINT\n    &FIXED_ATOMS\n"
        f"      COMPONENTS_TO_FIX {components}\n"
        f"      LIST {' '.join(str(i) for i in fixed)}\n"
        "    &END FIXED_ATOMS\n  &END CONSTRAINT\n"
    )


def motion(thermostat, beads, steps, fixed, components, init):
    propagator, integrator, nrespa, section = THERMOSTATS[thermostat]
    section = f"    {section}\n" if section else ""
    return f"""&GLOBAL
  PRINT_LEVEL LOW
  PROJECT run
  RUN_TYPE PINT
&END GLOBAL

&MOTION
{constraint(fixed, components)}  &PINT
    DT 0.25
    HARM_INT {integrator}
    NRESPA {nrespa}
    NUM_STEPS {steps}
    P {beads}
    PROPAGATOR {propagator}
    TEMP {TEMPERATURE}
    TRANSFORMATION NORMAL
    &INIT
{init}      THERMOSTAT_SEED 12
    &END INIT
{section}    &PRINT
      &CENTROID_GYR
        &EACH
          PINT 500
        &END EACH
      &END CENTROID_GYR
      &CENTROID_POS
        &EACH
          PINT 500
        &END EACH
      &END CENTROID_POS
      &CENTROID_VEL OFF
      &END CENTROID_VEL
    &END PRINT
  &END PINT
  &PRINT
    &RESTART OFF
    &END RESTART
    &RESTART_HISTORY OFF
    &END RESTART_HISTORY
    &TRAJECTORY OFF
    &END TRAJECTORY
  &END PRINT
&END MOTION

"""


def pairs():
    """32 independent C-H pairs, each held together by the harmonic potential 0.5*K*r^2 (equilibrium distance 0)."""
    coord = []
    bonds = [f"          ATOMS {2 * i + 1} {2 * i + 2}" for i in range(N_PAIRS)]
    for i in range(N_PAIRS):
        x, y, z = 3.0 * (i % 4), 3.0 * ((i // 4) % 4), 3.0 * (i // 16)
        coord.append(f"      C {x:.3f} {y:.3f} {z:.3f}")
        coord.append(f"      H {x + 0.05:.3f} {y:.3f} {z:.3f}")
    return f"""&FORCE_EVAL
  METHOD FIST
  &MM
    &FORCEFIELD
      DO_NONBONDED F
      &BOND
        ATOMS C H
        K {FORCE_CONSTANT}
        KIND HARMONIC
        R0 0.0
      &END BOND
      &CHARGE
        ATOM C
        CHARGE 0.0
      &END CHARGE
      &CHARGE
        ATOM H
        CHARGE 0.0
      &END CHARGE
    &END FORCEFIELD
    &POISSON
      &EWALD
        EWALD_TYPE NONE
      &END EWALD
    &END POISSON
  &END MM
  &SUBSYS
    &CELL
      ABC 12.0 12.0 12.0
    &END CELL
    &COORD
{chr(10).join(coord)}
    &END COORD
    &TOPOLOGY
      CONNECTIVITY GENERATE
      &GENERATE
        BONDLENGTH_MAX 1.0
        &BOND ADD
{chr(10).join(bonds)}
        &END BOND
      &END GENERATE
    &END TOPOLOGY
  &END SUBSYS
&END FORCE_EVAL
"""


def oscillators():
    """32 independent hydrogen atoms in the external potential 0.5*K*r^2: no centre atom, nothing is fixed."""
    coord = [f"      H {0.03 * ((i * 7) % 5 - 2):.3f} {0.03 * ((i * 3) % 5 - 2):.3f} {0.03 * ((i * 11) % 7 - 3):.3f}" for i in range(N_PAIRS)]
    return f"""&FORCE_EVAL
  METHOD FIST
  &EXTERNAL_POTENTIAL
    FUNCTION {0.5 * FORCE_CONSTANT}*(X*X+Y*Y+Z*Z)
  &END EXTERNAL_POTENTIAL
  &MM
    &FORCEFIELD
      DO_NONBONDED F
      &CHARGE
        ATOM H
        CHARGE 0.0
      &END CHARGE
    &END FORCEFIELD
    &POISSON
      &EWALD
        EWALD_TYPE NONE
      &END EWALD
    &END POISSON
  &END MM
  &SUBSYS
    &CELL
      ABC 30.0 30.0 30.0
    &END CELL
    &COORD
{chr(10).join(coord)}
    &END COORD
    &TOPOLOGY
      CONNECTIVITY OFF
    &END TOPOLOGY
  &END SUBSYS
&END FORCE_EVAL
"""


def water(heavy):
    """32 flexible water molecules; heavy: these oxygen atoms get the mass 1E9 amu (kind OF) instead of being fixed."""
    coord = []
    for i, line in enumerate((HERE / "start_structures" / "water_32.txt").read_text().splitlines(), start=1):
        element, x, y, z = line.split()[:4]
        first_atom = 3 * ((i - 1) // 3) + 1
        molecule = "HEAVY" if first_atom in heavy else "H2O"
        coord.append(f"      {'OF' if i in heavy else element + 'T'} {x} {y} {z} {molecule}")
    heavy_charge = "      &CHARGE\n        ATOM OF\n        CHARGE -0.8476\n      &END CHARGE\n" if heavy else ""
    heavy_kind = "    &KIND OF\n      ELEMENT O\n      MASS 1.0E9\n    &END KIND\n" if heavy else ""
    return f"""&FORCE_EVAL
  METHOD FIST
  &MM
    &FORCEFIELD
      PARMTYPE CHM
      PARM_FILE_NAME ./water.pot
      &CHARGE
        ATOM OT
        CHARGE -0.8476
      &END CHARGE
      &CHARGE
        ATOM HT
        CHARGE 0.4238
      &END CHARGE
{heavy_charge}      &SPLINE
        RCUT_NB 4.9
      &END SPLINE
    &END FORCEFIELD
    &POISSON
      &EWALD
        ALPHA 0.6
        EWALD_TYPE SPME
        GMAX 24
        O_SPLINE 6
      &END EWALD
    &END POISSON
  &END MM
  &SUBSYS
    &CELL
      ABC 9.865 9.865 9.865
    &END CELL
    &COORD
{chr(10).join(coord)}
    &END COORD
    &KIND OT
      ELEMENT O
    &END KIND
    &KIND HT
      ELEMENT H
    &END KIND
{heavy_kind}    &TOPOLOGY
      CONNECTIVITY GENERATE
    &END TOPOLOGY
  &END SUBSYS
&END FORCE_EVAL
"""


cases = []


def add(name, text, ranks=1):
    folder = OUT / name
    folder.mkdir(parents=True)
    (folder / "run.inp").write_text(text)
    if "PIGLET_P12_300K" in text:
        shutil.copy(HERE / "start_structures" / "PIGLET_P12_300K", folder)
    if "water.pot" in text:
        shutil.copy(HERE / "start_structures" / "water.pot", folder)
    cases.append(f"{name} {ranks}")


shutil.rmtree(OUT, ignore_errors=True)
REFERENCE_STEPS = 60000  # cases without fixed atoms
STEPS = 30000
CMD_NOSE_STEPS = 10000  # propagator CMD with NOSE needs about 0.06 s for one step


def steps(thermostat, n_fixed):
    if thermostat == "cmd_nose":
        return CMD_NOSE_STEPS
    return STEPS if n_fixed else REFERENCE_STEPS

MAIN = [("piglet", 12), ("pile", 12), ("pile_pimd", 4), ("nose", 4), ("nose", 12), ("qtb_fp0", 12), ("qtb_fp1", 4)]
carbon = list(range(1, 2 * N_PAIRS, 2))
for thermostat, beads in MAIN + [("cmd_pile", 4), ("cmd_nose", 4), ("bcmd", 4)]:
    add(f"oscillators_{thermostat}_p{beads:02d}", motion(thermostat, beads, steps(thermostat, 0), [], "XYZ", "") + oscillators())
for thermostat, beads in MAIN:
    for n in (0, 1, 8, 32):
        add(f"pairs_{thermostat}_p{beads:02d}_fixed{n:02d}", motion(thermostat, beads, steps(thermostat, n), carbon[:n], "XYZ", "") + pairs())
    for components in ("X", "Z", "XY"):
        if (thermostat, beads) in (("nose", 12), ("pile_pimd", 4), ("qtb_fp1", 4)):
            continue
        add(f"pairs_{thermostat}_p{beads:02d}_fixed32_{components}", motion(thermostat, beads, STEPS, carbon, components, "") + pairs())
for thermostat, beads in (("cmd_pile", 4), ("cmd_nose", 4), ("bcmd", 4), ("none", 4)):
    for n in (0, 8):
        add(f"pairs_{thermostat}_p{beads:02d}_fixed{n:02d}", motion(thermostat, beads, steps(thermostat, n), carbon[:n], "XYZ", "") + pairs())
for thermostat, beads in (("piglet", 12), ("pile", 12), ("nose", 4), ("qtb_fp0", 12)):
    add(f"pairs_{thermostat}_p{beads:02d}_fixed08_2ranks", motion(thermostat, beads, STEPS, carbon[:8], "XYZ", "") + pairs(), 2)
add("pairs_piglet_p12_fixed08_2ranks_per_bead", motion("piglet", 12, STEPS, carbon[:8], "XYZ", "").replace("  &PINT\n", "  &PINT\n    PROC_PER_REPLICA 2\n") + pairs(), 2)
for init, keyword in (("levy", "LEVY_POS_SAMPLE T"), ("randomize", "RANDOMIZE_POS T"), ("centroid_speed", "CENTROID_SPEED T")):
    add(f"pairs_pile_p12_fixed08_{init}", motion("pile", 12, STEPS, carbon[:8], "XYZ", f"      {keyword}\n") + pairs())
oxygen = list(range(1, 97, 3))
WATER_STEPS = 20000
for thermostat, beads in (("piglet", 12), ("pile", 12), ("nose", 4), ("qtb_fp0", 12)):
    for n in (0, 8, 32):
        add(f"water_{thermostat}_p{beads:02d}_fixed{n:02d}", motion(thermostat, beads, WATER_STEPS, oxygen[:n], "XYZ", "") + water([]))
        if n:
            add(f"water_{thermostat}_p{beads:02d}_heavy{n:02d}", motion(thermostat, beads, WATER_STEPS, [], "XYZ", "") + water(oxygen[:n]))

# Further checks, judged by hand (see README.md): not part of the statistics
def further(name, text):
    folder = HERE / "inputs_further_checks" / name
    folder.mkdir(parents=True)
    (folder / "run.inp").write_text(text)
    for extra in ("PIGLET_P12_300K", "water.pot"):
        if extra in text:
            shutil.copy(HERE / "start_structures" / extra, folder)


shutil.rmtree(HERE / "inputs_further_checks", ignore_errors=True)
RESTART = "    &RESTART OFF\n    &END RESTART\n"
WRITE_RESTART = "    &RESTART\n      &EACH\n        PINT 200\n      &END EACH\n    &END RESTART\n"
GLE = "&GLE\n      A_LIST 1.0\n      A_SCALE [ps^-1] 1.0\n      NDIM 1\n    &END GLE"
for thermostat, beads in (("piglet", 12), ("pile", 12), ("nose", 4), ("qtb_fp0", 12)):
    for steps in (400, 200):
        text = motion(thermostat, beads, steps, carbon[:8], "XYZ", "").replace("PINT 500", "PINT 1").replace(RESTART, WRITE_RESTART) + pairs()
        further(f"restart_{thermostat}_{steps}steps", text)
thermostat_none = motion("none", 4, 100, carbon[:8], "XYZ", "").replace("    &PRINT\n", f"    {GLE}\n    &PRINT\n", 1)
further("gle_thermostat", thermostat_none + pairs())
further("all_atoms_fixed", motion("pile", 4, 100, list(range(1, 2 * N_PAIRS + 1)), "XYZ", "") + pairs())
restraint = "      &RESTRAINT\n        K 0.1\n      &END RESTRAINT\n    &END FIXED_ATOMS\n"
further("restraint_instead_of_constraint", motion("pile", 12, 2000, carbon[:8], "XYZ", "").replace("    &END FIXED_ATOMS\n", restraint) + pairs())
rigid = "    &G3X3\n      ATOMS 1 2 3\n      DISTANCES [angstrom] 0.9572 0.9572 1.5139\n      MOLNAME H2O\n    &END G3X3\n  &END CONSTRAINT\n"
further("rigid_water_and_fixed_oxygen", motion("pile", 4, 2000, oxygen[:8], "XYZ", "").replace("  &END CONSTRAINT\n", rigid) + water([]))
(OUT / "cases.txt").write_text("\n".join(cases) + "\n")
print(len(cases), "cases")
