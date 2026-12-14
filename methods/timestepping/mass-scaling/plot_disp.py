import matplotlib as mpl
import matplotlib.pyplot as plt
import json
import pandas as pd
import numpy as np
import re
import os
import mpmplotter
import mpmplotter.load
import mpmplotter.plot

plt.style.use("seaborn-paper")
plt.rc('font', family='serif', serif='Times')
plt.rc('text', usetex=True)
plt.rc('xtick', labelsize=8)
plt.rc('ytick', labelsize=8)
plt.rc('axes', labelsize=8)
plt.rcParams['figure.constrained_layout.use'] = True


# plt.rc('font', family='serif', serif='Times')
# plt.rc('xtick', labelsize=8)
# plt.rc('ytick', labelsize=8)
# plt.rc('axes', labelsize=8)

mpl.rcParams.update(
    {
        # "pgf.texsystem": "pdflatex",
        "font.family": "serif",
        "text.usetex": True,
        # "pgf.rcfonts": False,
        'figure.constrained_layout.use':True
    }
)
width = 5.90666
height = width / 1.7
fig = plt.figure(figsize=(width,height))

top_dir = "./data/"
output_regex = re.compile("output-*")
output_list = list(filter(output_regex.match,os.listdir(top_dir)))
output_list.sort()
for i,out in enumerate(output_list):
    print("{}: {}".format(i,out))

# output_list = ["output-qs"]

ax = fig.gca()
lines = ["dotted","dashed","dashdot",":","-"]
for ls,outdir in zip(lines,output_list):
    output_dir = "{}./{}/".format(top_dir,outdir)
    data = mpmplotter.load.load_folder("./{}/".format(output_dir))

    df_timestep = pd.read_csv(output_dir+"timesteps.csv")
    time =   df_timestep["time"].values
    step =   df_timestep["steps"].values
    damage = df_timestep["damage"].values
    disp = np.zeros(len(time))
    for i in range(0,len(data["frames"])):
        df = mpmplotter.load.get_data_all(data["folder"],data["frames"][i],colour_name="damage",extract_vals=["damage","damage-ybar","disp_x"])
        disp[i] = df["disp_x"].mean()
        print(df["disp_x"].mean())
    # plt.plot(time,damage ,label=outdir,ls=ls,marker=m)
    plt.plot(time,disp ,label=outdir,ls=ls,marker="x")

plt.xlabel("Time (s)")
plt.ylabel("Average displacement $u_x$ (m)")
plt.legend(["Mass scaling: $m^{\\mathrm{scale}} = 1$",
            "Mass scaling: $m^{\\mathrm{scale}} = 10$",
            "Mass scaling: $m^{\\mathrm{scale}} = 100$",
            "Adaptive mass scaling",
            "Quasi-static stepping",
])
plt.savefig("disp-time.pdf")
plt.show()
