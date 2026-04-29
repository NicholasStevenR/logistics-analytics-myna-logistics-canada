"""
Myna Logistics Canada -- Project 2
Cargo Insurance & Claims Analysis: Wine & Spirits
Author: Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
GitHub: github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
SEED=1723
rng=np.random.default_rng(SEED)

bcr=1.5
y1=np.array([1.58,1.45,1.28,1.42])
y2=np.array([1.42,1.30,1.15,1.28])
q1=(y1+rng.normal(0,0.08,4)).clip(0.3)
q2=(y2+rng.normal(0,0.08,4)).clip(0.3)
quarters=["Q1","Q2","Q3","Q4"]

fig,ax=plt.subplots(figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY); ax.set_facecolor(LGREY)
x=np.arange(4); bw=0.32
ax.bar(x-bw/2,q1,bw,label="Year 1",color=TEAL,edgecolor=NAVY,linewidth=0.6)
ax.bar(x+bw/2,q2,bw,label="Year 2",color=AMBER,edgecolor=NAVY,linewidth=0.6)
ax.axhline(bcr,color=RED,linestyle="--",linewidth=1.4,label=f"Base Claims Rate {bcr}%")
ax.set_xticks(x); ax.set_xticklabels(quarters)
ax.set_title("Myna Logistics Canada -- Cargo Insurance & Claims Rate by Quarter",
             color=NAVY,fontweight="bold",fontsize=11)
ax.set_ylabel("Claims Rate (%)",color=SLATE); ax.legend(fontsize=9)
for i,(a,b) in enumerate(zip(q1,q2)):
    ax.text(i-bw/2,a+0.03,f"{a:.2f}%",ha="center",fontsize=7.5,color=NAVY)
    ax.text(i+bw/2,b+0.03,f"{b:.2f}%",ha="center",fontsize=7.5,color=NAVY)
plt.tight_layout()
plt.savefig("chart_p2.png",dpi=150,bbox_inches="tight"); plt.close()
print("chart_p2.png saved.")
