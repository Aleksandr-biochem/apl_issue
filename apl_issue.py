#! /usr/bin/env python
"""This script allows to reproduce the issue in `AreaPerLipid` class"""
import MDAnalysis as mda
from MDAnalysis import transformations

import lipyphilic as lpp

# load
system = mda.Universe(
    'mdrun_no_water.tpr',
    # trajecotry fragment
    'mdrun_no_water.xtc'

    # or just the problem frame
    # 'mdrun_no_water.gro'
)

# Commenting out the transformations section will allow AreaPerLipid to run smoothly
# transformations ########################
lipid = system.select_atoms("resname POPC")
ag = system.atoms

workflow = (
    transformations.unwrap(ag),
    transformations.center_in_box(lipid, center='mass'),
    transformations.wrap(ag, compound='residues')
)
system.trajectory.add_transformations(*workflow)
###########################################

# assign leaflets
leaflets = lpp.leaflets.assign_leaflets.AssignLeaflets(
  universe = system,
  lipid_sel = "name PO4"
)
leaflets.run(verbose=True)

# calculate areas
areas = lpp.analysis.area_per_lipid.AreaPerLipid(
  universe = system,
  lipid_sel = "name GL1 GL2",
  leaflets = leaflets.leaflets
)

areas.run(verbose=True)
