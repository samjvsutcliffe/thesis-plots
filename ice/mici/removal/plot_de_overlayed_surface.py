import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
import json
import os,re

# plt.style.use("seaborn-paper")

plt.rc('font', family='serif', serif='Times')
plt.rc('xtick', labelsize=8)
plt.rc('ytick', labelsize=8)
plt.rc('axes', labelsize=8)

mpl.rcParams.update(
    {
        # "pgf.texsystem": "pdflatex",
        "font.family": "serif",
        "text.usetex": True,
        # "pgf.rcfonts": False,
        'figure.constrained_layout.use':True
    }
)
plt.rcParams["lines.markeredgewidth"] = 1

width = 0.75*5.90666
height = width / 1.7
# scale = 2
# width = 3.487*scale
# # height = width / 1.400
# height = width / 1.618

# top_dir = "./data/"
top_dir = "/mnt/c/Temp/new-mici/mici-remove/"

# output_regex = re.compile("output-PAPERJ-1.0.*")
output_regex = re.compile("output-PAPERJ_SURFACE-1.0.*")
# output_regex = re.compile("output-PAPERJ_SURFACE-.*")
output_list = list(filter(output_regex.match,os.listdir(top_dir)))
output_list.sort(key=lambda x: float(x.split("-")[-3]))
fig,ax = plt.subplots(figsize=(width,height),dpi=200)

for outdir in output_list:
    output_dir = "{}./{}/".format(top_dir,outdir)
    df = pd.read_csv(output_dir+"timesteps.csv")
    day_in_second = 60*60*24
    time = df["time"].values/day_in_second
    step = df["steps"].values
    damage = df["damage"].values
    height = int(float(outdir.split("-")[-3]))
    plt.plot(time,damage ,label="H={} (m)".format(height))

# plt.xlim([0,45e3])
plt.xlabel("Time (d)")
lines, labels = ax.get_legend_handles_labels()
ax.legend(lines, labels, loc=0)
ax.set_ylim(bottom=0)
ax.set_ylabel("Mass-Damage (kg)")
# plt.tight_layout()
plt.savefig("de_over.pdf",bbox_inches='tight')
plt.show()
