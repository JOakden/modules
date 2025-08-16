from scipy.stats import gaussian_kde
import numpy as np
import csv
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument("--rep", type=int, help ="replicate")
args = parser.parse_args()
rep=args.rep
f="/home/joakden/data/folder/af/analysis/hbond.data/bdoutput4.txt"

data=[]

with open(f,'r') as lines:
            for line in lines:
                data.append(float(line.split()[1]))

kde = gaussian_kde(data, bw_method='silverman')
extfact=0.2
rangext=(max(data)-min(data))*extfact
emin=(min(data)-rangext)
emax=(max(data)+rangext)

x = np.linspace(emin,emax, 32500)
density = kde(x)
path="/home/joakden/data/folder/af/analysis/hbond.data"
newfile = f"kdesilv.hbond.5pro.txt"
fulldirect=os.path.join(path,newfile)
with open(fulldirect, "w", newline='') as archivo:
    writer = csv.writer(archivo)
    for xi,di in zip(x,density):

        writer.writerow([xi,di])

