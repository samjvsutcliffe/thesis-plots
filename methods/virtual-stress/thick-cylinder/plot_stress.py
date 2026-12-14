PDF_OUTPUT = True
import matplotlib as mpl
# if PDF_OUTPUT:
#     mpl.use('pdf')
# else:
#     mpl.use('Agg')
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle
from matplotlib.collections import PatchCollection
from matplotlib import cm
import matplotlib.ticker as plticker
from matplotlib.ticker import (AutoMinorLocator, MultipleLocator)
import re
import os
import json
import numpy as np
import pandas as pd
import json
from vtk import vtkUnstructuredGridReader
from vtk.util import numpy_support as VN
from vtk.util.numpy_support import vtk_to_numpy, numpy_to_vtk
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle
from matplotlib.collections import PatchCollection
from matplotlib import cm
from multiprocessing import Pool
import mpmplotter.load
import mpmplotter.plot

plt.style.use("seaborn-paper")
plt.rc('font', family='serif', serif='Times')
plt.rc('text', usetex=True)
plt.rc('xtick', labelsize=8)
plt.rc('ytick', labelsize=8)
plt.rc('axes', labelsize=8)
plt.rcParams['figure.constrained_layout.use'] = True

width = 3.487
height = width / 1.618

# NO_OVERWRITE = False
NO_OVERWRITE = True


reader = None



import subprocess

plt.rc('font', family='serif', serif='Times')
# plt.rc('text', usetex=True)
plt.rc('xtick', labelsize=8)
plt.rc('ytick', labelsize=8)
plt.rc('axes', labelsize=8)
width = 0.49*5.90666
height = width / 1

chalk_dir ="./data-stress/"
output_regex = re.compile("output*")
output_list = list(filter(output_regex.match,os.listdir(chalk_dir)))
output_list.sort()

dfg = None
for output_name in output_list:
    output_dir = chalk_dir + "./{}/".format(output_name)
    plt.close("all")

    data = mpmplotter.load.load_folder(output_dir)

    xlim = [0,5]
    ylim = [0,5]

    aspect = (xlim[1]-xlim[0])/(ylim[1]-ylim[0])

    def transform(df):
        global dfg
        dfg = df
        x = df["coord_x"]
        y = df["coord_y"]
        # n = np.vstack([x,y]).transpose()
        sig_xx = df["sig_xx"]
        sig_yy = df["sig_yy"]
        sig_xy = df["sig_xy"]
        theta = np.arctan2(y,x)
        radial_stress = (sig_xx * np.cos(theta)**2) + (sig_yy * np.sin(theta)**2) + (2 * sig_xy * np.sin(theta) * np.cos(theta))
        df["colour"] = radial_stress * 1e-3 # df["colour"]
        return df

    def get_plot(i):
        fig = plt.figure(figsize=(width,height),dpi=200)
        print("Plot frame {}".format(i),flush=True)
        p = mpmplotter.plot.plot(data,i,colour_name="sig_xy",extract_vals=["disp_x","disp_y","sig_xx","sig_yy","sig_xy"],df_transform=transform)
        # ax = fig.add_subplot(111,aspect="equal")
        # loc = plticker.MultipleLocator(base=0.25)
        # ax.xaxis.set_major_locator(loc)
        # locy = plticker.MultipleLocator(base=0.25)
        # ax.yaxis.set_major_locator(locy)
        # ax.set_axisbelow(True)
        # patch_list=[]
        # for a_x, a_y,lx,ly,damage in zip(df["coord_x"],
        #                                  df["coord_y"],
        #                                  df["lx"],
        #                                  df["ly"],
        #                                  df["damage"]):
        #     patch = Rectangle(
        #         xy=(a_x-lx/2, a_y-ly/2) ,width=lx, height=ly,
        #         fill=damage)
        #     patch_list.append(patch)
        # #p = PatchCollection(patch_list,fc="none",ec="black")
        # p = PatchCollection(patch_list, cmap=cm.jet, alpha=1)
        # p.set_array(df["damage"])
        # p.set_clim([-1e6,1e6])
        ax = plt.gca()
        # ax.add_collection(p)
        fig.colorbar(p,location="bottom",label="$\sigma_{r}$ (kPa)")
        # ax.set_xlim(xlim)
        # ax.set_ylim(ylim)

        # ax.set_yticklabels([])
        # ax.set_xticklabels([])

        ax.xaxis.set_major_locator(MultipleLocator(data["settings"]["RESOLUTION"]))
        ax.yaxis.set_major_locator(MultipleLocator(data["settings"]["RESOLUTION"]))

        for tick in ax.xaxis.get_major_ticks():
            tick.tick1line.set_visible(False)
            tick.tick2line.set_visible(False)
            tick.label1.set_visible(False)
            tick.label2.set_visible(False)
        for tick in ax.yaxis.get_major_ticks():
            tick.tick1line.set_visible(False)
            tick.tick2line.set_visible(False)
            tick.label1.set_visible(False)
            tick.label2.set_visible(False)
        ax.grid(color='grey',which="both", linestyle='-',lw=0.1)
        #plt.tight_layout()
        # plt.savefig("outframes/frame_{}_{:05}.pgf".format(output_name,i),dpi=1000)
        # plt.savefig("outframes/frame_{}_{:05}.png".format(output_name,i),dpi=1000)
        plt.savefig("outframes/frame_{}_{:05}.pdf".format(output_name,i),dpi=1000)
        # plt.clf()
        # plt.show()
    if not os.path.isdir("./outframes/"):
        os.mkdir("./outframes/")
    get_plot(1);
    plt.show()
# plt.close("all")
# plt.show()
