# CP2K benchmark: fixed atoms in path-integral molecular dynamics

CP2K issue 176: the quantum kinetic energy of a PIGLET run is unphysical when atoms are held by
`&CONSTRAINT &FIXED_ATOMS`.

## What is wrong

A path-integral run (`RUN_TYPE PINT`) replaces every atom by P copies ("beads") that are coupled by springs.
With `&FIXED_ATOMS`, CP2K only sets the physical force on the fixed atom to zero. The velocities, the springs and
the thermostat still act on its beads. The "fixed" atom therefore moves like a free quantum particle, its beads
spread, and it is counted in the kinetic energies and in the temperature. This holds for every thermostat that
can be combined with constraints (PIGLET, PILE, QTB, NOSE, none); GLE stops with an error message.

With the fix all beads of a fixed coordinate stay at one point with zero velocity, no thermostat acts on them, and the
kinetic energies and the temperature count only the free coordinates.

## Test set

Fixed before the runs; nothing was removed afterwards: 86 test cases (`make_inputs.py`), 53 of them with fixed atoms.
(The number of steps of the cases with fixed C atoms was halved from 60000 to 30000 to save time, and those of the slow
combination CMD with NOSE to 10000, before any of them was evaluated.)

- **oscillators** (reference): 32 H atoms, each in its own harmonic potential of 3000 cm⁻¹. The kinetic energy at a
  given number of beads is known exactly.
- **pairs**: 32 pairs of a C and an H atom, each pair with a harmonic bond of the same force constant and length zero.
  An H atom whose C atom is fixed is exactly one of the oscillators above. The first 0, 1, 8 or 32 C atoms are
  fixed, completely or only X, Z or X and Y. The expected energy follows exactly from the "oscillators" run and from the
  "pairs" run without fixed atoms (both with the current CP2K master, where they are right).
- **water**: 32 flexible water molecules (force field), 0, 8 or 32 O atoms fixed. Reference: the same run with
  O atoms of 10⁹ atomic mass units instead of fixed ones, minus kT/2 for each of their coordinates.
- Thermostats PIGLET (12 beads), PILE (4 and 12), NOSE (4 and 12), QTB (`FP 0` and `FP 1`), none; the propagators PIMD,
  RPMD, CMD and BCMD; three ways to set the start positions; 1 and 2 MPI ranks (also 2 ranks for one bead).

A case with fixed atoms is right when the run finishes, no fixed coordinate moves by more than 10⁻⁶ Å, the beads of a fixed atom do not
spread by more than 10⁻⁶ Å, and the virial kinetic energy, the primitive kinetic energy and the temperature agree with
the reference within 4 standard errors (block averages, 20 blocks). Where no reference exists (marked `-` in the table), only the
other criteria count. The temperature has no reference with CMD and BCMD: there the centroid has no thermostat, so that its
temperature depends on the start positions and velocities, which differ between the two systems (380 K in the "oscillators" runs, 305 K in the "pairs"
runs, both without fixed atoms). This was noticed after the first evaluation, in which `pairs_cmd_pile_p04_fixed08` with the fix
differed only in the temperature; the temperatures stay in the table.

## Result

| | with the current CP2K master | with the fix |
|---|---|---|
| cases with fixed atoms: right | 0 of 53 | 53 of 53 |
| cases without fixed atoms: energy file | reference | 33 of 33 identical in all digits |

With the current CP2K master the fixed atoms move by up to 61 Å, and each of them adds up to 3/2 kT (39 meV at 300 K) to the virial kinetic energy.
All 8 water runs with fixed O atoms stop before the end because atoms come too close to each other.

`table_all_cases.md` lists every test case.

Further checks with the fix (`inputs_further_checks`, `further_checks_pull_request`): 200 steps, restart and 200 steps give
the same energies in all digits as 400 steps (PIGLET, PILE, NOSE, QTB); a run with all atoms fixed gives zero kinetic
energy; an atom held by a restraint instead of a constraint still moves and gives the same numbers as with the current CP2K master; rigid
water next to a fixed O atom runs; GLE with fixed atoms still stops with its error message.

Not a consequence of fixed atoms: with PIGLET and QTB the column "Kinetic" (primitive estimator) of the energy file is not the
quantum kinetic energy also without fixed atoms, because these thermostats do not keep the beads at the temperature P·T
that this estimator assumes. The column "VirialKin" is the one to use.

## How to run

```
python3 make_inputs.py
./run_all.sh <cp2k.psmp> $PWD/outputs_current_master 4
./run_all.sh <cp2k.psmp with the fix> $PWD/outputs_pull_request 4
./run_further_checks.sh <cp2k.psmp with the fix> $PWD/further_checks_pull_request 4
python3 make_table.py
```

CP2K: the current CP2K master of 22 December 2026 (commit 45d27ec; the fix on aba92eb989, same path-integral code), GCC 14.3,
one core for one MPI rank, login nodes of the Otus cluster (PC2 Paderborn). Larger output files are compressed with xz (`make_table.py` reads them); the
output files of the replicas (`run-r-0.out`) are kept only for runs that stopped. In the outputs the account name and the
scratch path were replaced by neutral words (`neutral_paths.py`).
