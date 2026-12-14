import matplotlib as mpl
import os
from matplotlib.patches import Rectangle
from matplotlib.collections import PatchCollection
import matplotlib.pyplot as plt
import mpmplotter
import mpmplotter.load
import mpmplotter.plot
from matplotlib import cm

plt.style.use("seaborn-paper")
plt.rc('font', family='serif', serif='Times')
# plt.rc('text', usetex=True)
plt.rc('xtick', labelsize=8)
plt.rc('ytick', labelsize=8)
plt.rc('axes', labelsize=8)
plt.rc('hatch', linewidth=0.1)
plt.rcParams['figure.constrained_layout.use'] = True
mpl.rcParams.update(
    {
        "pgf.texsystem": "pdflatex",
        "font.family": "serif",
        "text.usetex": True,
        "pgf.rcfonts": False,
        'figure.constrained_layout.use':True
    }
)
# 'font.size': 10.0,
# 'axes.labelsize': 8.0,
# 'axes.titlesize': 9.6,
# 'xtick.labelsize': 8.0,
# 'ytick.labelsize': 8.0,
# 'legend.fontsize': 8.0,
# 'lines.linewidth': 1.4,
# 'axes.linewidth': 0.8,

# SMALL_SIZE = 9
# MEDIUM_SIZE = 9
# BIGGER_SIZE = 9

# plt.rc('font', size=SMALL_SIZE)          # controls default text sizes
# plt.rc('axes', titlesize=SMALL_SIZE)     # fontsize of the axes title
# plt.rc('axes', labelsize=MEDIUM_SIZE)    # fontsize of the x and y labels
# plt.rc('xtick', labelsize=SMALL_SIZE)    # fontsize of the tick labels
# plt.rc('ytick', labelsize=SMALL_SIZE)    # fontsize of the tick labels
# plt.rc('legend', fontsize=SMALL_SIZE)    # legend fontsize
# plt.rc('figure', titlesize=BIGGER_SIZE)

top_dir = "./data/"
flist = os.listdir(top_dir)

for fname in flist:
    folder_name = "{}/{}".format(top_dir,fname)
    print(fname)
    data = mpmplotter.load.load_folder("./{}/".format(folder_name))
    offset = 0
    dpi = 100
    h = data["settings"]["RESOLUTION"]
    d_width = data["settings"]["DOMAIN-SIZE"][0]
    d_height = data["settings"]["DOMAIN-SIZE"][1] - (offset * h)
    d_width = 1700
    d_height = 500
    true_ratio = d_height / d_width
    # ratio = 1
    # print(ratio)
    ratio = 0.35
    width = 0.6*5.90666
    height = width * ratio
    scale = 10
    def transform(df):
        return df
    fig = plt.figure(figsize=(width,height))
    for i in [-1]:#range(len(data["frames"])):
        p = mpmplotter.plot.plot(data,i,colour_name="disp_x",extract_vals=["disp_x","disp_y"],df_transform=transform)
        water_height = data["settings"]["OCEAN-HEIGHT"] - (h * offset)
        patch = Rectangle(xy=(0,0),
                          width=d_width,
                          height=water_height,
                          color="dodgerblue",
                          lw=0,
                          ec="black",
                          hatch="xxx",
                          zorder=-5)
        ax = plt.gca()
        ax.add_patch(patch)
        plt.xlim([0,d_width])
        plt.ylim([0,d_height])
        cmap = cm.get_cmap("viridis", 10)
        p.set_cmap(cmap)
        # p.set_clim([-0.3,0.8])
        # shrink =1
        plt.colorbar(p,label = "Longitudinal disp. (m)",ax=ax,shrink=0.8)
        plt.xlabel("(m)")
        plt.ylabel("(m)")
        plt.savefig("outframes/frame_{}.png".format(fname,i),bbox_inches='tight')
        plt.savefig("outframes/frame_{}.pdf".format(fname,i),bbox_inches='tight')
plt.show()

