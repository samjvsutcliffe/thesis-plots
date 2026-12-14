import matplotlib as mpl
import os
from matplotlib.patches import Rectangle
from matplotlib.collections import PatchCollection
import matplotlib.pyplot as plt
import mpmplotter
import mpmplotter.load
import mpmplotter.plot
from matplotlib import cm
import matplotlib.ticker as plticker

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


top_dir = "./data/"
flist = os.listdir(top_dir)

flist = [flist[0]]

for fname in flist:
    folder_name = "{}/{}".format(top_dir,fname)
    print(fname)
    data = mpmplotter.load.load_folder("./{}/".format(folder_name))
    dpi = 100
    h = data["settings"]["RESOLUTION"]
    d_width = data["settings"]["DOMAIN-SIZE"][0]
    d_height = data["settings"]["DOMAIN-SIZE"][1]
    d_width = 16
    d_height = 8
    ratio = 1#d_height / d_width
    width = 0.5*5.90666
    height = width * ratio
    scale = 10
    fig = plt.figure(figsize=(width,height),dpi=dpi)
    for i in [-1]:#range(len(data["frames"])):
        p = mpmplotter.plot.plot(data,i,colour_name="sig_xy",extract_vals=["disp_x","disp_y"],outline=True)
        ax = plt.gca()
        # ax.add_patch(patch)
        loc = plticker.MultipleLocator(base=1)
        ax.xaxis.set_major_locator(loc)
        locy = plticker.MultipleLocator(base=1)
        ax.yaxis.set_major_locator(locy)
        ax.set_axisbelow(False)
        plt.xlim([0,16])
        plt.ylim([0,8])

        ax.set_yticklabels([])
        ax.set_xticklabels([])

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
        ax.grid(color='grey',which="both", linestyle='-',lw=0.5,zorder=100)
        # ax.grid(color='grey',which="both", linestyle='-',lw=0.5)
        # cmap = cm.get_cmap("viridis", 10)
        # p.set_cmap(cmap)
        # p.set_clim([0,0.5e6*ybar_scale])
        # plt.colorbar(p,label="Shear stress (kPa)")
        # plt.xlabel("(m)")
        # plt.ylabel("(m)")
        plt.savefig("outframes/frame_{}.pdf".format(fname,i),bbox_inches='tight')

# plt.close("all")
plt.show()
