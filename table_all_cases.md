# Table of all test cases

Kinetic energies in meV per atom (total divided by the number of all atoms), temperatures in K, distances in Å; ± is the standard error. `cur` = the current CP2K master, `PR` = this pull request. `moved` = largest displacement of a fixed coordinate of the centroid, `spread` = largest radius of gyration of a fixed atom. `-` = no reference or not defined.

## Cases with fixed atoms

| case | moved cur | moved PR | spread cur | spread PR | virial ref | virial cur | virial PR | primitive ref | primitive cur | primitive PR | T ref | T cur | T PR | cur | PR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pairs_piglet_p12_fixed01 | 16.780564 | 0.000000 | 0.086936 | 0.000000 | 164.3 ± 0.3 | 165.1 ± 0.4 | 164.2 ± 0.4 | 81.9 ± 0.5 | 81.0 ± 0.7 | 82.0 ± 0.7 | 360.8 ± 0.5 | 361.4 ± 0.7 | 361.0 ± 0.7 | fixed atoms move | right |
| pairs_piglet_p12_fixed08 | 32.796875 | 0.000000 | 0.111330 | 0.000000 | 158.8 ± 0.2 | 165.8 ± 0.4 | 158.8 ± 0.4 | 82.5 ± 0.4 | 74.0 ± 0.7 | 82.9 ± 0.6 | 363.0 ± 0.4 | 367.2 ± 0.6 | 362.8 ± 0.7 | fixed atoms move, virial, primitive, temperature | right |
| pairs_piglet_p12_fixed32 | 39.798196 | 0.000000 | 0.111330 | 0.000000 | 139.9 ± 0.2 | 167.9 ± 0.3 | 139.9 ± 0.2 | 84.3 ± 0.2 | 49.1 ± 0.7 | 84.8 ± 0.4 | 377.6 ± 0.5 | 387.4 ± 0.6 | 376.9 ± 0.7 | fixed atoms move, virial, primitive, temperature | right |
| pairs_piglet_p12_fixed32_X | 33.860026 | 0.000000 | - | - | 156.7 ± 0.2 | 166.0 ± 0.4 | 156.7 ± 0.4 | 82.7 ± 0.4 | 71.0 ± 0.7 | 82.7 ± 0.7 | 363.9 ± 0.4 | 369.7 ± 0.7 | 363.8 ± 0.8 | fixed atoms move, virial, primitive, temperature | right |
| pairs_piglet_p12_fixed32_Z | 39.798196 | 0.000000 | - | - | 156.7 ± 0.2 | 165.9 ± 0.3 | 156.5 ± 0.3 | 82.7 ± 0.4 | 71.4 ± 0.8 | 83.0 ± 0.7 | 363.9 ± 0.4 | 369.2 ± 0.7 | 364.0 ± 0.7 | fixed atoms move, virial, primitive, temperature | right |
| pairs_piglet_p12_fixed32_XY | 33.860026 | 0.000000 | - | - | 148.3 ± 0.1 | 167.0 ± 0.3 | 148.4 ± 0.3 | 83.5 ± 0.2 | 59.8 ± 0.7 | 84.0 ± 0.6 | 369.1 ± 0.4 | 378.7 ± 0.6 | 368.3 ± 0.9 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed01 | 7.099992 | 0.000000 | 0.085437 | 0.000000 | 142.5 ± 0.1 | 143.2 ± 0.1 | 142.5 ± 0.1 | 141.3 ± 0.2 | 141.8 ± 0.2 | 141.4 ± 0.2 | 299.8 ± 0.2 | 300.2 ± 0.3 | 300.0 ± 0.3 | fixed atoms move, virial | right |
| pairs_pile_p12_fixed08 | 18.046312 | 0.000000 | 0.099955 | 0.000000 | 137.5 ± 0.1 | 142.5 ± 0.1 | 137.5 ± 0.1 | 136.3 ± 0.1 | 139.6 ± 0.2 | 136.4 ± 0.2 | 299.7 ± 0.2 | 301.5 ± 0.3 | 299.9 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed32 | 18.046312 | 0.000000 | 0.102463 | 0.000000 | 120.1 ± 0.1 | 140.2 ± 0.1 | 120.3 ± 0.1 | 119.0 ± 0.1 | 132.1 ± 0.2 | 119.0 ± 0.1 | 299.4 ± 0.3 | 306.4 ± 0.3 | 299.9 ± 0.4 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed32_X | 15.638659 | 0.000000 | - | - | 135.5 ± 0.1 | 142.2 ± 0.1 | 135.6 ± 0.1 | 134.4 ± 0.1 | 138.8 ± 0.2 | 134.3 ± 0.2 | 299.7 ± 0.2 | 302.3 ± 0.3 | 300.4 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed32_Z | 15.446317 | 0.000000 | - | - | 135.5 ± 0.1 | 142.2 ± 0.1 | 135.6 ± 0.1 | 134.4 ± 0.1 | 138.7 ± 0.2 | 134.3 ± 0.2 | 299.7 ± 0.2 | 302.0 ± 0.3 | 299.7 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed32_XY | 18.046312 | 0.000000 | - | - | 127.8 ± 0.0 | 141.2 ± 0.1 | 127.9 ± 0.1 | 126.7 ± 0.1 | 135.5 ± 0.2 | 126.7 ± 0.1 | 299.6 ± 0.2 | 304.4 ± 0.3 | 300.3 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_pimd_p04_fixed01 | 11.965038 | 0.000000 | 0.081757 | 0.000000 | 87.1 ± 0.1 | 87.9 ± 0.2 | 87.3 ± 0.2 | 87.3 ± 0.2 | 87.7 ± 0.3 | 87.2 ± 0.2 | 299.8 ± 0.6 | 299.9 ± 0.7 | 299.3 ± 0.7 | fixed atoms move, virial | right |
| pairs_pile_pimd_p04_fixed08 | 11.965038 | 0.000000 | 0.096027 | 0.000000 | 82.7 ± 0.1 | 88.1 ± 0.2 | 82.9 ± 0.2 | 82.9 ± 0.2 | 86.5 ± 0.3 | 82.8 ± 0.2 | 299.7 ± 0.5 | 303.7 ± 0.6 | 299.1 ± 0.9 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_pimd_p04_fixed32 | 17.423319 | 0.000000 | 0.115992 | 0.000000 | 67.7 ± 0.2 | 88.8 ± 0.2 | 67.8 ± 0.1 | 67.8 ± 0.0 | 82.5 ± 0.3 | 67.8 ± 0.0 | 298.8 ± 0.9 | 315.8 ± 0.8 | 296.8 ± 1.2 | fixed atoms move, virial, primitive, temperature | right |
| pairs_nose_p04_fixed01 | 30.042951 | 0.000000 | 0.097718 | 0.000000 | 87.3 ± 0.1 | 87.8 ± 0.1 | 87.3 ± 0.1 | 87.0 ± 0.1 | 87.4 ± 0.2 | 87.0 ± 0.2 | 300.3 ± 0.4 | 300.7 ± 0.5 | 300.7 ± 0.4 | fixed atoms move | right |
| pairs_nose_p04_fixed08 | 30.881426 | 0.000000 | 0.097718 | 0.000000 | 82.9 ± 0.1 | 87.1 ± 0.2 | 82.6 ± 0.2 | 82.6 ± 0.1 | 86.6 ± 0.2 | 82.8 ± 0.2 | 300.3 ± 0.4 | 301.5 ± 0.5 | 300.0 ± 0.6 | fixed atoms move, virial, primitive | right |
| pairs_nose_p04_fixed32 | 30.881426 | 0.000000 | 0.114756 | 0.000000 | 67.9 ± 0.1 | 84.2 ± 0.1 | 67.1 ± 0.2 | 67.8 ± 0.0 | 83.3 ± 0.2 | 67.9 ± 0.0 | 300.6 ± 0.8 | 303.3 ± 0.4 | 295.5 ± 1.3 | fixed atoms move, virial, primitive | right |
| pairs_nose_p04_fixed32_X | 29.855714 | 0.000000 | - | - | 81.2 ± 0.1 | 86.6 ± 0.2 | 81.1 ± 0.2 | 81.0 ± 0.1 | 85.9 ± 0.2 | 81.1 ± 0.2 | 300.4 ± 0.4 | 301.3 ± 0.4 | 299.0 ± 0.6 | fixed atoms move, virial, primitive | right |
| pairs_nose_p04_fixed32_Z | 30.881426 | 0.000000 | - | - | 81.2 ± 0.1 | 86.6 ± 0.1 | 80.7 ± 0.1 | 81.0 ± 0.1 | 86.5 ± 0.2 | 81.3 ± 0.2 | 300.4 ± 0.4 | 301.1 ± 0.5 | 298.3 ± 0.6 | fixed atoms move, virial, primitive | right |
| pairs_nose_p04_fixed32_XY | 30.042951 | 0.000000 | - | - | 74.5 ± 0.1 | 85.4 ± 0.1 | 74.3 ± 0.2 | 74.4 ± 0.0 | 84.7 ± 0.2 | 74.6 ± 0.1 | 300.4 ± 0.5 | 302.7 ± 0.5 | 299.2 ± 0.8 | fixed atoms move, virial, primitive | right |
| pairs_nose_p12_fixed01 | 28.042346 | 0.000000 | 0.083149 | 0.000000 | 141.6 ± 0.1 | 142.1 ± 0.2 | 141.7 ± 0.2 | 141.9 ± 0.2 | 142.1 ± 0.4 | 141.7 ± 0.4 | 299.8 ± 0.1 | 300.0 ± 0.2 | 299.9 ± 0.2 | fixed atoms move | right |
| pairs_nose_p12_fixed08 | 29.607439 | 0.000000 | 0.093552 | 0.000000 | 136.7 ± 0.1 | 140.4 ± 0.2 | 136.8 ± 0.2 | 136.9 ± 0.2 | 139.2 ± 0.4 | 136.6 ± 0.4 | 299.9 ± 0.1 | 300.7 ± 0.3 | 300.0 ± 0.3 | fixed atoms move, virial, primitive | right |
| pairs_nose_p12_fixed32 | 30.217611 | 0.000000 | 0.097111 | 0.000000 | 119.7 ± 0.1 | 134.1 ± 0.2 | 119.3 ± 0.2 | 119.6 ± 0.1 | 130.4 ± 0.5 | 119.9 ± 0.1 | 300.1 ± 0.3 | 302.9 ± 0.3 | 299.1 ± 0.4 | fixed atoms move, virial, primitive, temperature | right |
| pairs_qtb_fp0_p12_fixed01 | 10.340373 | 0.000000 | 0.094938 | 0.000000 | 159.6 ± 0.1 | 160.5 ± 0.1 | 159.8 ± 0.1 | 94.5 ± 0.2 | 93.8 ± 0.3 | 94.2 ± 0.3 | 335.8 ± 0.3 | 336.5 ± 0.3 | 336.4 ± 0.3 | fixed atoms move, virial | right |
| pairs_qtb_fp0_p12_fixed08 | 12.206515 | 0.000000 | 0.094938 | 0.000000 | 154.2 ± 0.1 | 160.1 ± 0.2 | 154.4 ± 0.1 | 94.2 ± 0.1 | 90.7 ± 0.3 | 93.8 ± 0.3 | 337.1 ± 0.2 | 338.9 ± 0.3 | 337.9 ± 0.4 | fixed atoms move, virial, primitive, temperature | right |
| pairs_qtb_fp0_p12_fixed32 | 14.871992 | 0.000000 | 0.098172 | 0.000000 | 135.8 ± 0.1 | 158.9 ± 0.2 | 135.9 ± 0.1 | 93.1 ± 0.1 | 79.9 ± 0.3 | 93.1 ± 0.1 | 345.8 ± 0.4 | 346.6 ± 0.4 | 346.5 ± 0.5 | fixed atoms move, virial, primitive | right |
| pairs_qtb_fp0_p12_fixed32_X | 14.871992 | 0.000000 | - | - | 152.2 ± 0.1 | 160.0 ± 0.2 | 152.4 ± 0.1 | 94.1 ± 0.1 | 89.5 ± 0.3 | 94.0 ± 0.2 | 337.6 ± 0.2 | 339.7 ± 0.3 | 338.2 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_qtb_fp0_p12_fixed32_Z | 12.206515 | 0.000000 | - | - | 152.2 ± 0.1 | 160.1 ± 0.1 | 152.4 ± 0.1 | 94.1 ± 0.1 | 89.5 ± 0.2 | 93.6 ± 0.3 | 337.6 ± 0.2 | 339.6 ± 0.3 | 338.6 ± 0.4 | fixed atoms move, virial, primitive, temperature | right |
| pairs_qtb_fp0_p12_fixed32_XY | 14.871992 | 0.000000 | - | - | 144.0 ± 0.1 | 159.4 ± 0.2 | 144.1 ± 0.1 | 93.6 ± 0.1 | 84.7 ± 0.3 | 93.7 ± 0.2 | 340.7 ± 0.2 | 343.2 ± 0.4 | 341.1 ± 0.5 | fixed atoms move, virial, primitive, temperature | right |
| pairs_qtb_fp1_p04_fixed01 | 13.145457 | 0.000000 | 0.100638 | 0.000000 | 156.6 ± 0.3 | 157.0 ± 0.4 | 156.1 ± 0.4 | 65.8 ± 0.1 | 65.9 ± 0.2 | 65.8 ± 0.2 | 515.4 ± 0.9 | 513.5 ± 1.5 | 514.6 ± 1.5 | fixed atoms move | right |
| pairs_qtb_fp1_p04_fixed08 | 13.145457 | 0.000000 | 0.103427 | 0.000000 | 151.1 ± 0.2 | 157.8 ± 0.4 | 150.8 ± 0.4 | 63.3 ± 0.1 | 64.2 ± 0.2 | 63.4 ± 0.2 | 529.5 ± 0.8 | 520.1 ± 1.5 | 529.0 ± 1.8 | fixed atoms move, virial, primitive, temperature | right |
| pairs_qtb_fp1_p04_fixed32 | 16.207920 | 0.000000 | 0.103427 | 0.000000 | 132.5 ± 0.2 | 160.1 ± 0.4 | 132.5 ± 0.4 | 54.6 ± 0.1 | 58.3 ± 0.2 | 54.6 ± 0.1 | 624.9 ± 1.4 | 541.6 ± 1.4 | 625.9 ± 2.4 | fixed atoms move, virial, primitive, temperature | right |
| pairs_cmd_pile_p04_fixed08 | 60.820786 | 0.000000 | 0.091103 | 0.000000 | 84.8 ± 0.0 | 90.1 ± 0.1 | 84.8 ± 0.1 | 82.5 ± 0.1 | 86.1 ± 0.1 | 82.5 ± 0.1 | - | 308.5 ± 0.2 | 307.1 ± 0.2 | fixed atoms move, virial, primitive | right |
| pairs_cmd_nose_p04_fixed08 | 20.273595 | 0.000000 | 0.062861 | 0.000000 | 82.7 ± 0.2 | 86.3 ± 0.3 | 82.5 ± 0.3 | 82.2 ± 0.3 | 86.6 ± 0.4 | 82.2 ± 0.3 | - | 300.7 ± 1.0 | 302.7 ± 1.0 | fixed atoms move, virial, primitive | right |
| pairs_bcmd_p04_fixed08 | 60.820786 | 0.000000 | 0.093180 | 0.000000 | 84.3 ± 0.0 | 88.5 ± 0.1 | 84.3 ± 0.1 | 82.8 ± 0.2 | 87.0 ± 0.2 | 83.0 ± 0.2 | - | 305.2 ± 0.1 | 306.9 ± 0.1 | fixed atoms move, virial, primitive | right |
| pairs_none_p04_fixed08 | 60.820786 | 0.000000 | 0.068032 | 0.000000 | - | 63.1 ± 0.0 | 57.1 ± 0.0 | - | 122.7 ± 0.0 | 112.5 ± 0.0 | - | 189.7 ± 0.0 | 184.2 ± 0.0 | fixed atoms move | right |
| pairs_piglet_p12_fixed08_2ranks | 32.796875 | 0.000000 | 0.111330 | 0.000000 | 158.8 ± 0.2 | 165.8 ± 0.4 | 158.8 ± 0.4 | 82.5 ± 0.4 | 74.0 ± 0.7 | 82.9 ± 0.6 | 363.0 ± 0.4 | 367.2 ± 0.6 | 362.8 ± 0.7 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed08_2ranks | 18.046312 | 0.000000 | 0.099955 | 0.000000 | 137.5 ± 0.1 | 142.5 ± 0.1 | 137.5 ± 0.1 | 136.3 ± 0.1 | 139.6 ± 0.2 | 136.4 ± 0.2 | 299.7 ± 0.2 | 301.5 ± 0.3 | 299.9 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_nose_p04_fixed08_2ranks | 30.881426 | 0.000000 | 0.097718 | 0.000000 | 82.9 ± 0.1 | 87.1 ± 0.2 | 82.6 ± 0.2 | 82.6 ± 0.1 | 86.6 ± 0.2 | 82.8 ± 0.2 | 300.3 ± 0.4 | 301.5 ± 0.5 | 300.0 ± 0.6 | fixed atoms move, virial, primitive | right |
| pairs_qtb_fp0_p12_fixed08_2ranks | 12.206515 | 0.000000 | 0.094938 | 0.000000 | 154.2 ± 0.1 | 160.1 ± 0.2 | 154.4 ± 0.1 | 94.2 ± 0.1 | 90.7 ± 0.3 | 93.8 ± 0.3 | 337.1 ± 0.2 | 338.9 ± 0.3 | 337.9 ± 0.4 | fixed atoms move, virial, primitive, temperature | right |
| pairs_piglet_p12_fixed08_2ranks_per_bead | 32.796875 | 0.000000 | 0.111330 | 0.000000 | 158.8 ± 0.2 | 165.8 ± 0.4 | 158.8 ± 0.4 | 82.5 ± 0.4 | 74.0 ± 0.7 | 82.9 ± 0.6 | 363.0 ± 0.4 | 367.2 ± 0.6 | 362.8 ± 0.7 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed08_levy | 18.046312 | 0.000000 | 0.099955 | 0.000000 | 137.5 ± 0.1 | 142.5 ± 0.1 | 137.5 ± 0.1 | 136.3 ± 0.1 | 139.6 ± 0.2 | 136.4 ± 0.2 | 299.7 ± 0.2 | 301.5 ± 0.3 | 299.9 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed08_randomize | 18.665936 | 0.000000 | 1.519545 | 0.000000 | 137.5 ± 0.1 | 142.5 ± 0.1 | 137.5 ± 0.1 | 136.3 ± 0.1 | 139.6 ± 0.2 | 136.4 ± 0.2 | 299.7 ± 0.2 | 301.6 ± 0.3 | 300.0 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| pairs_pile_p12_fixed08_centroid_speed | 19.862063 | 0.000000 | 0.099955 | 0.000000 | 137.5 ± 0.1 | 142.5 ± 0.1 | 137.5 ± 0.1 | 136.3 ± 0.1 | 139.6 ± 0.2 | 136.4 ± 0.2 | 299.7 ± 0.2 | 301.5 ± 0.3 | 299.9 ± 0.3 | fixed atoms move, virial, primitive, temperature | right |
| water_piglet_p12_fixed08 | 2.290046 | 0.000000 | 0.062127 | 0.000000 | 113.8 ± 0.2 | - | 113.8 ± 0.2 | - | - | 50.5 ± 0.9 | - | - | 351.3 ± 0.7 | stops at step 2092 | right |
| water_piglet_p12_fixed32 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 102.2 ± 0.2 | - | 102.2 ± 0.2 | - | - | 53.0 ± 0.6 | - | - | 354.3 ± 0.8 | stops at step 308 | right |
| water_pile_p12_fixed08 | 1.556271 | 0.000000 | 0.077562 | 0.000000 | 103.7 ± 0.1 | - | 103.9 ± 0.1 | 103.0 ± 0.2 | - | 103.1 ± 0.2 | 299.9 ± 0.3 | - | 299.9 ± 0.3 | stops at step 1071 | right |
| water_pile_p12_fixed32 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 92.2 ± 0.1 | - | 92.2 ± 0.1 | 91.6 ± 0.2 | - | 91.6 ± 0.1 | 300.0 ± 0.3 | - | 300.3 ± 0.4 | stops at step 241 | right |
| water_nose_p04_fixed08 | 13.496162 | 0.000000 | 0.076566 | 0.000000 | 72.0 ± 0.1 | - | 71.9 ± 0.1 | 72.0 ± 0.2 | - | 71.7 ± 0.3 | 299.8 ± 0.4 | - | 300.1 ± 0.4 | stops at step 15783 | right |
| water_nose_p04_fixed32 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 61.4 ± 0.1 | - | 61.4 ± 0.2 | 61.3 ± 0.3 | - | 61.5 ± 0.2 | 300.2 ± 0.4 | - | 298.9 ± 0.7 | stops at step 389 | right |
| water_qtb_fp0_p12_fixed08 | 2.747012 | 0.000000 | 0.066755 | 0.000000 | 113.2 ± 0.1 | - | 113.0 ± 0.1 | - | - | 60.4 ± 0.3 | - | - | 331.4 ± 0.3 | stops at step 2920 | right |
| water_qtb_fp0_p12_fixed32 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 101.2 ± 0.2 | - | 101.2 ± 0.2 | - | - | 59.8 ± 0.3 | - | - | 334.1 ± 0.5 | stops at step 178 | right |

Right: 0 of 53 with the current CP2K master, 53 of 53 with this pull request. Fixed atoms move in 49 of 53 cases with the current CP2K master and in 0 of 53 with this pull request.

## Controls without fixed atoms

| case | virial cur | primitive cur | T cur | exact at this number of beads | energy file with this pull request |
|---|---|---|---|---|---|
| oscillators_piglet_p12 | 279.8 ± 0.3 | 168.6 ± 0.5 | 377.6 ± 0.5 | - | identical in all digits |
| oscillators_pile_p12 | 240.3 ± 0.1 | 237.9 ± 0.1 | 299.4 ± 0.3 | 239.3 | identical in all digits |
| oscillators_pile_pimd_p04 | 135.5 ± 0.3 | 135.6 ± 0.1 | 298.8 ± 0.9 | 135.6 | identical in all digits |
| oscillators_nose_p04 | 135.7 ± 0.3 | 135.6 ± 0.1 | 300.6 ± 0.8 | 135.6 | identical in all digits |
| oscillators_nose_p12 | 239.4 ± 0.3 | 239.2 ± 0.3 | 300.1 ± 0.3 | 239.3 | identical in all digits |
| oscillators_qtb_fp0_p12 | 271.5 ± 0.3 | 186.2 ± 0.2 | 345.8 ± 0.4 | - | identical in all digits |
| oscillators_qtb_fp1_p04 | 265.0 ± 0.5 | 109.2 ± 0.1 | 624.9 ± 1.4 | - | identical in all digits |
| oscillators_cmd_pile_p04 | 139.1 ± 0.1 | 134.9 ± 0.0 | 380.5 ± 0.2 | - | identical in all digits |
| oscillators_cmd_nose_p04 | 135.5 ± 0.9 | 135.5 ± 0.2 | 372.6 ± 2.1 | - | identical in all digits |
| oscillators_bcmd_p04 | 138.5 ± 0.1 | 135.0 ± 0.0 | 380.7 ± 0.1 | - | identical in all digits |
| pairs_piglet_p12_fixed00 | 165.1 ± 0.3 | 81.9 ± 0.5 | 360.5 ± 0.5 | - | identical in all digits |
| pairs_pile_p12_fixed00 | 143.3 ± 0.1 | 142.0 ± 0.2 | 299.8 ± 0.2 | 142.6 | identical in all digits |
| pairs_pile_pimd_p04_fixed00 | 87.7 ± 0.1 | 88.0 ± 0.2 | 299.8 ± 0.6 | 87.8 | identical in all digits |
| pairs_nose_p04_fixed00 | 87.9 ± 0.1 | 87.6 ± 0.1 | 300.3 ± 0.4 | 87.8 | identical in all digits |
| pairs_nose_p12_fixed00 | 142.4 ± 0.1 | 142.7 ± 0.2 | 299.8 ± 0.1 | 142.6 | identical in all digits |
| pairs_qtb_fp0_p12_fixed00 | 160.4 ± 0.1 | 94.6 ± 0.2 | 335.6 ± 0.3 | - | identical in all digits |
| pairs_qtb_fp1_p04_fixed00 | 157.3 ± 0.3 | 66.1 ± 0.1 | 513.6 ± 0.9 | - | identical in all digits |
| pairs_cmd_pile_p04_fixed00 | 89.8 ± 0.0 | 87.5 ± 0.1 | 304.7 ± 0.1 | - | identical in all digits |
| pairs_cmd_nose_p04_fixed00 | 87.7 ± 0.3 | 87.0 ± 0.4 | 301.4 ± 0.9 | - | identical in all digits |
| pairs_bcmd_p04_fixed00 | 89.3 ± 0.0 | 87.9 ± 0.2 | 304.5 ± 0.1 | - | identical in all digits |
| pairs_none_p04_fixed00 | 62.6 ± 0.0 | 124.3 ± 0.0 | 184.8 ± 0.0 | - | identical in all digits |
| water_piglet_p12_fixed00 | 118.0 ± 0.2 | 49.6 ± 0.7 | 351.3 ± 0.6 | - | identical in all digits |
| water_piglet_p12_heavy08 | 117.0 ± 0.2 | 50.4 ± 1.0 | 349.7 ± 0.7 | - | identical in all digits |
| water_piglet_p12_heavy32 | 115.1 ± 0.2 | 49.5 ± 0.7 | 350.4 ± 0.6 | - | identical in all digits |
| water_pile_p12_fixed00 | 107.3 ± 0.1 | 106.7 ± 0.2 | 299.3 ± 0.2 | - | identical in all digits |
| water_pile_p12_heavy08 | 107.0 ± 0.1 | 106.3 ± 0.2 | 299.9 ± 0.3 | - | identical in all digits |
| water_pile_p12_heavy32 | 105.1 ± 0.1 | 104.5 ± 0.2 | 300.0 ± 0.3 | - | identical in all digits |
| water_nose_p04_fixed00 | 75.2 ± 0.1 | 75.1 ± 0.2 | 300.2 ± 0.5 | - | identical in all digits |
| water_nose_p04_heavy08 | 75.3 ± 0.1 | 75.2 ± 0.2 | 299.8 ± 0.4 | - | identical in all digits |
| water_nose_p04_heavy32 | 74.3 ± 0.1 | 74.3 ± 0.3 | 300.2 ± 0.4 | - | identical in all digits |
| water_qtb_fp0_p12_fixed00 | 117.2 ± 0.1 | 60.7 ± 0.3 | 330.5 ± 0.3 | - | identical in all digits |
| water_qtb_fp0_p12_heavy08 | 116.4 ± 0.1 | 59.8 ± 0.3 | 331.1 ± 0.3 | - | identical in all digits |
| water_qtb_fp0_p12_heavy32 | 114.2 ± 0.2 | 58.3 ± 0.4 | 330.6 ± 0.3 | - | identical in all digits |
