import matplotlib.pyplot as plt
import os
filepaths=["/home/joakden/data/folder/af/analysis/hbond.data/KDEsilv.hbond.5pro.txt"]
fig = plt.figure(figsize=(20,20),linewidth=.05)
ax = fig.add_subplot(111)
for i,f in enumerate(filepaths, start=1):

    Hbond=[]
    P=[]
    SE=[]

    with open(f,'r') as lines:
        for line in lines:
            Hbond.append((float(line.split(',')[0])))
            P.append(float(line.split(',')[1]))
    ax.plot(Hbond, P, color='green')
"""           SE.append(float(line.split(',')[3]))

    ROG_upper = [p + se for p, se in zip(P, SE)]
    ROG_lower = [p - se for p, se in zip(P, SE)]
#    SE_offset = SE[i]
#    ROG_upper = [x + SE_offset for x in P]
#    ROG_lower = [x - SE_offset for x in P]

    ax.plot(Hbond, P, color='green')    
    ax.plot(ROG, ROG_upper,color='green',  alpha=0.5)
   ax.plot(ROG, ROG_lower,color='green', alpha=0.5)
    plt.fill_between(ROG,ROG_upper,ROG_lower,color='green', alpha=.5)
#plt.plot(i,label=("Replicate %i"%i))
"""

#ax.legend(loc="")
ax.tick_params(axis='both', labelsize=25)
ax.set_xlabel(r"Hydrogen bond #",fontsize=40)
ax.set_ylabel("Probability",fontsize=40)
#plt.legend(loc="upper left",fontsize=30)
fig.savefig("/home/joakden/data/folder/af/analysis/hbond.plot/5pro.hbond.kdesilv.pdf")

