import MDAnalysis as mda
from MDAnalysis.tests.datafiles import PDB_small
from MDAnalysis.analysis import distances
from MDAnalysis.analysis.hydrogenbonds.hbond_analysis import HydrogenBondAnalysis as HBA
from pylab import *
import numpy as np
import matplotlib.pyplot as plt
import os,sys
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    '--traj_path',type=str, default='md.dcd',
    help='Trajectory path.')
parser.add_argument(
    '--psf_path',type=str, default='protein.psf',
    help='PSF path.')
parser.add_argument(
    '--out_path',type=str, default='hbond.dat',
    help='Output path.')
arg = parser.parse_args()

def hbond_mda(u):
  sela = "((segid P03A and resid 1109 and name O) or (segid P03A and resid 1112 and name O))"
  selh = "((segid P03A and resid 1109 and name HN) or (segid P03A and resid 1112 and name HN))"
  
  hbonds_ah = HBA(universe=u,acceptors_sel=sela,hydrogens_sel=selh)

  hbonds_ah.run()
  count_ah = hbonds_ah.count_by_time()

  return count_ah

dcds = arg.traj_path
U = mda.Universe(arg.psf_path, dcds, in_memory=True)
count_ah = hbond_mda(U)
outputfile = open(arg.out_path,"w")
for i in range(len(count_at)):
  print(i+1,count_ah[i],file=outputfile)
outputfile.close()

