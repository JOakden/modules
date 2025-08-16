from scipy.stats import gaussian_kde
import numpy as np
import csv
import argparse
import matplotlib.pyplot as plt
import os

parser = argparse.ArgumentParser()
parser.add_argument("--rep", type=int, help ="replicate")
args = parser.parse_args()
rep=args.rep


def gaussiankde(num,inpath,outpath,outfile,fact,method):
    diction={1:'silverman'}
    data=[]
    with open(inpath,'r') as lines:
                for line in lines:
                    data.append(float(line.split()[0]))

    kde = gaussian_kde(data, bw_method=diction[method])
    extfact=fact
    rangext=(max(data)-min(data))*extfact
    emin=(min(data)-rangext)
    emax=(max(data)+rangext)

    x = np.linspace(emin,emax, num)
    density = kde(x)

    fulldirect=os.path.join(outpath,outfile)
    with open(fulldirect, "w", newline='') as archivo:
        writer = csv.writer(archivo)
        for rog,p in zip(x,density):

            writer.writerow([rog,p])
def avehist(numrep,inputs,path,outputfile):


    lists=[[] for i in range(numrep)]

    lisave=[]
    xaxis=[]
    SE=[]
    for rep in range(numrep):
        f=inputs
        with open(f,'r') as lines:
            for line in lines:
                listoflists[rep].append(float(line.strip().split(',')[1]))
                if rep==0:
                    xaxis.append(float(line.strip().split(',')[0]))
    fpath=os.path.join(path,outputfile)
    with open(fpath,"w") as f:
        for lis in lists:

        for i in range(len(lis1)):
        
            val=[lis1[i],lis2[i],lis3[i],lis4[i]]
            ave = ((lis1[i]+lis2[i]+lis3[i]+lis4[i])/4)
            diff=[(num - ave)**2 for num in val]
            SD= ((sum(diff)/(len(val)-1))**(0.5))
            se=SD/(len(val))**0.5
            lisave.append(ave)
            SE.append(se)
            lin=(f"{i+1},{xaxis[i]}, {ave}, {se}\n")
            f.write(lin)

def gkdeGRAPH():

    filepaths=["/home/joakden/data/folder/analysis_folder/analysis/histogram_data/newkde/avehist.out"]
    fig = plt.figure(figsize=(20,20),linewidth=.05)
    ax = fig.add_subplot(111)
    for i,f in enumerate(filepaths, start=1):

        ROG=[]
        P=[]
        SE=[]

        with open(f,'r') as lines:
            for line in lines:
                ROG.append((float(line.split(',')[1])))
                P.append(float(line.split(',')[2]))
                SE.append(float(line.split(',')[3]))

        ROG_upper = [p + se for p, se in zip(P, SE)]
        ROG_lower = [p - se for p, se in zip(P, SE)]
#    SE_offset = SE[i]
#    ROG_upper = [x + SE_offset for x in P]
#    ROG_lower = [x - SE_offset for x in P]

        ax.plot(ROG, P, color='green',label=f"Replicate {i}")
        ax.plot(ROG, ROG_upper,color='green',  alpha=0.5)
        ax.plot(ROG, ROG_lower,color='green', alpha=0.5)
        plt.fill_between(ROG,ROG_upper,ROG_lower,color='green', alpha=.5)
#plt.plot(i,label=("Replicate %i"%i))


#ax.legend(loc="")
    ax.tick_params(axis='both', labelsize=25)
    ax.set_xlabel(r"ROG ($/AA$)",fontsize=40)
    ax.set_ylabel("Probability",fontsize=40)
    plt.legend(loc="upper left",fontsize=30)
    fig.savefig("/home/joakden/data/folder/analysis_folder/analysis/histogram_plot/jul2525kdeplot_ROG.pdf")

