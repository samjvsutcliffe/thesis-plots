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
import mpmplotter
import mpmplotter.load
import mpmplotter.plot

plt.style.use("seaborn-paper")
plt.rc('font', family='serif', serif='Times')
# plt.rc('text', usetex=True)
plt.rc('xtick', labelsize=8)
plt.rc('ytick', labelsize=8)
plt.rc('axes', labelsize=8)
mpl.rcParams.update(
    {
        "pgf.texsystem": "pdflatex",
        "font.family": "serif",
        "text.usetex": True,
        "pgf.rcfonts": False,
        'figure.constrained_layout.use':True
    }
)
width = 0.75*5.90666
height = width / 1.5
scale = 1
fig = plt.figure(figsize=(scale*width,scale*height),dpi=200)

analytic_f = [ 0.0  , 0.25 , 0.5  , 0.75 , 1.0  , 2.0  , 3.0  , 4.0  , 5.0  , 6.0  , 7.0  , 8.0  , 9.0  , 10.0 ]
analytic_v = [ 0    , 0.083, 0.162, 0.235, 0.302, 0.494, 0.603, 0.670, 0.714, 0.744, 0.767, 0.785, 0.799, 0.811]
analytic_h = [ 0    , 0.004, 0.016, 0.034, 0.056, 0.160, 0.255, 0.329, 0.388, 0.434, 0.472, 0.504, 0.531, 0.555]



top_dir = "./data-lstps/"

output_regex = re.compile("output-*")
output_list = list(filter(output_regex.match,os.listdir(top_dir)))
output_list.sort()
for i,out in enumerate(output_list):
    print("{}: {}".format(i,out))

L = 10
E = 12e6
P=-10e3

df = None


def extract_disp(data):
    global df
    length = len(data["frames"])
    v = np.zeros(length)
    u = np.zeros(length)
    load = np.zeros(length)
    for i in range(length):
        df = mpmplotter.load.get_data_all(data["folder"],data["frames"][i],extract_vals=["disp_x","disp_y","index"])
        df = df[df["index"]==1]
        u[i] = -1 * df["disp_x"].sum() * 0.5
        v[i] = -1 * df["disp_y"].sum() * 0.5
        load[i] = 10* P * (i)/(length-1) #-1 * P*i/(length-1)
    return (u,v,load)

ms_list = ["o","x","^","4"]
names = ["Dynamic relaxation lstps = 1",
         "Dynamic relaxation lstps = 10",
         "Newton Raphson lstps = 10",]
prop_cycle = plt.rcParams['axes.prop_cycle']
colour = prop_cycle.by_key()['color']
def plot(ax):
    ax.plot(analytic_h,analytic_f,label="Analytic $u_x$",c="black",ls="--",zorder =-1)
    ax.plot(analytic_v,analytic_f,label="Analytic $u_y$",c="black",zorder =-1)
    for ms,ddir,lab,c in zip(ms_list,output_list,names,colour):
        output_dir = "{}/{}/".format(top_dir,ddir)
        data = mpmplotter.load.load_folder("{}".format(output_dir))
        (u,v,load) = extract_disp(data)
        # df = pd.read_CVS(output_dir)
        # lab = "{} lstps={}".format(*ddir.split(".")[0].split("-"))
        ax.scatter(u/L,load/P,label=lab,marker=ms,c=c)
        ax.scatter(v/L,load/P,marker=ms,c=c)


ax = plt.gca()
w = 0.015
h = 0.02
x1, y1, = 0.810, 9.99
x2, y2 = (x1 + w), (y1+h)
r = w / h
scale = 2
axins = ax.inset_axes([0.65, 0.65, 0.2,0.2], xlim=(x1, x2), ylim=(y1, y2), xticklabels=[], yticklabels=[])
ax.indicate_inset_zoom(axins, edgecolor="black")
plot(ax)
plot(axins)

plt.legend()
plt.xlabel("Normalised displacement")
plt.ylabel("Normalised load")

# plt.tight_layout()
plt.savefig("load-disp.pdf")
plt.show()
