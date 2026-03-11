# apl_issue

**This repository was created to back up files allowing to reproduce an issue with `AreaPerLipid` class of `lipyphilic` library**

Contents:
- `mdrun_no_water.tpr/xtc` topology and trajectory fragment from Martini3 simulation of POPC bilayer. Simulated using `gromacs2021.1`
- `mdrun_no_water.gro` problematic frame crashing the `AreaPerLipid` run.
- `pip_list.txt` output of `pip list` in the test environment.
- `apl_issue.py` script to run `AreaPerLipid` and reproduce the issue. See comments in the script for more details.

The issue was reconstituted in a clean environment:

```
python -m venv venv
source venv/bin/activate
pip install lipyphilic
```

Running the test script should produce the following:

```
./apl_issue.py
100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 6/6 [00:00<00:00, 28.93it/s]
 50%|█████████████████████████████████████████████████████████████████████████████▌                                                                             | 3/6 [00:00<00:00,  5.96it/s]Duplicate: 145 (15.8806,1.38231,0) matches 81 (15.8806,1.38231,0)
```


Notes:
- Running code from `jupyter notebook` does not produce the "Duplicate" message, and the kernel just crashes. 

- XTC fragment and GRO frame were extracted using `gromacs2021.1`. Interestingly, resaving the fragment (or a singular frame) with an `XTCWriter` from `MDAnalysis` produces a file which is analysed without any issues. This suggests that this is a precision issue that is hitting `freud` dependency.

- The issue seems to be dependent on `MDAnalysis.transformations` being applied to the trajectory. Without this step, test files (and all the other trajectories in the project) run smoothly.

- Which version of lipyphilic are you using? 0.12.1 (freud 3.4.0)
- Which version of Python are you using? 3.11.15
- Which OS are you using? Ubuntu 22.04.5 LTS
