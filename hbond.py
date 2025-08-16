import MDAnalysis
from MDAnalysis.analysis.hydrogenbonds.hbond_analysis import HydrogenBondAnalysis as HBA
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

def Hbond(psf,dcd,outfile):

    u = MDAnalysis.Universe(psf, dcd)
    
    hbonds = HBA(universe=u)
 
    hbonds.run()
    hbonds.hydrogens_sel=hbonds.guess_hydrogens("protein")
    hbonds.hydrogens_sel=hbonds.guess_acceptors("protein")
    hbondcount=hbonds.count_by_time
    with open(outfile,'w') as f:
        for count in hbondcount:
            f.write(count)
    return hbondcount

psf="/home/joakden/data/charmm-gui-Human-5098320743/openmm/step3_input.psf"
dcd="/home/joakden/data/folder/md/replicates/rep_4/produc_all_4.dcd"
outfile="output4.txt"
Hbond(psf,dcd,outfile)
