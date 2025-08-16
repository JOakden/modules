import MDAnalysis as mda
import os
import argparse
import warnings
warnings.filterwarnings('ignore')
"""
parser = argparse.ArgumentParser()

parser.add_argument(
        '--psf',type=str,default="protein.psf",
        help='psf file'
        )
parser.add_argument(
        '--dcd',type=str,default="protein.dcd",
        help='dcd file'
        )
parser.add_argument(
        '--output',type=str,default="output.out",
        help='output file'
        )
parser.add_argument(
        '--amount',type=str,default="1",
        help='# amount'
        )
arg =parser.parse_args()

PSF =arg.psf
DCD =arg.dcd
n= arg.amount
out=arg.out
def dcdnframes(PSF,DCD):

    u=mda.Universe(PSF,DCD)
    print(len(u.trajectory))
    sizedcd=os.path.getsize(dcd)
    sizepsf=os.path.getsize(psf)
    print("dcd",sizedcd,"psf",sizepsf)
"""
def dcdpartition(PSF,DCD,n):
    totaltime=[]
    u=mda.Universe(PSF,DCD)
    for ts in u.trajectory:
        frame_time = ts.frame
        totaltime.append(float(frame_time))
    lendcd=len(u.trajectory)
    print(lendcd)
    parts=lendcd/n
    print(parts,n) # number of frames made by n amount of partitions of original file

    partitions=[]
    for i in range(n+1):
        section=i*parts
        partitions.append(int(section))
    for m in range(n):
        if m < len(partitions):
           selected_frames = u.trajectory[partitions[m]:partitions[m+1]]
           output=f"/home/joakden/data/folder/md/sin/five/produc_3_section{m+1}.dcd"
           with mda.Writer(output,u.select_atoms("all").n_atoms) as W:
               for fr in selected_frames:
                   W.write(u.select_atoms("all"))
        else:
            pass
#outputfile=f"/home/joakden/data/folder/md/sin/md/five/produc_1_section{m}.dcd"
psf="/home/joakden/data/5prosys/openmm/step4_input.psf"
dcd="/home/joakden/data/folder/md/sin/five/produc_3.dcd"
dcdpartition(psf,dcd,10)
#dcdnframes(psf,dcd)
#u=mda.Universe(psf,dcd)
#print(len(u.trajectory))
