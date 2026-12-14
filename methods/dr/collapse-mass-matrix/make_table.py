import matplotlib as mpl
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle
from matplotlib.collections import PatchCollection
from matplotlib import cm
import re
import os
import json
import numpy as np
import pandas as pd
import json
import sys
from vtk import vtkUnstructuredGridReader
from vtk.util import numpy_support as VN
from vtk.util.numpy_support import vtk_to_numpy, numpy_to_vtk
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle
from matplotlib.collections import PatchCollection
from matplotlib import cm
from multiprocessing import Pool


plt.style.use("seaborn-paper")
plt.rc('font', family='serif', serif='Times')
# plt.rc('text', usetex=True)
plt.rc('xtick', labelsize=8)
plt.rc('ytick', labelsize=8)
plt.rc('axes', labelsize=8)
plt.rc('hatch', linewidth=0.1)

mpl.rcParams.update(
    {
        "pgf.texsystem": "pdflatex",
        "font.family": "serif",
        "text.usetex": True,
        "pgf.rcfonts": False,
        'figure.constrained_layout.use':True
    }
)

ratio = 2
width = 5.9006*1
height = width / ratio
scale = 1
fig = plt.figure(figsize=(scale*width,scale*height),dpi=200)


top_dir = "./data/"
output_regex = re.compile("output-*")
output_list = list(filter(output_regex.match,os.listdir(top_dir)))
output_list.sort()

# for i,out in enumerate(output_list):
#     print("{}: {}".format(i,out))

# for out in output_list:
#     output_dir = "{}./{}/".format(top_dir,out)
#     df = pd.read_csv(output_dir+"conv.csv")
#     iters = df["iters"].values
#     oobf = df["residual"].values
#     plt.plot(iters,oobf,label=out)

print(output_list)
lss = ["-","-.",":","--","-","-","-","-"]
names = ['K-0', 'K updated', 'P-wave elastic', 'P-wave scalar', 'P-wave tangent']
for n,out,ls in zip(names,output_list,lss):
    output_dir = "{}./{}/".format(top_dir,out)
    df = pd.read_csv(output_dir+"conv.csv")
    c = None
    iter_count = []#np.zeros(df["step"].nunique())
    for name,group in df.groupby("step"):
        iters = group["iter"].values
        oobf = group["oobf"].values
        iter_count.append(iters[-1]-iters[0])
    iter_count = np.array(iter_count)
    print(n)
    print("Total iterations {}".format(df["iter"].values[-1]))
    print("Max per-loadstep iterations {}".format(iter_count.max()))
    print("Total time {}".format(df["real-time"].values[-1] - df["real-time"].values[0]))

for n,out,ls in zip(names,output_list,lss):
    output_dir = "{}./{}/".format(top_dir,out)
    df = pd.read_csv(output_dir+"conv.csv")
    c = None
    iter_count = []#np.zeros(df["step"].nunique())
    for name,group in df.groupby("step"):
        iters = group["iter"].values
        oobf = group["oobf"].values
        iter_count.append(iters[-1]-iters[0])
    iter_count = np.array(iter_count)
    print("{} & \\num{{{}}} & \\num{{{}}} & \\SI{{{}}}{{\second}} \\\\".format(n,df["iter"].values[-1],iter_count.max(),df["real-time"].values[-1] - df["real-time"].values[0]))
