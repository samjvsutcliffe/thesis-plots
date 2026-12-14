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

# flist = [flist[0]]

for fname in flist:
    folder_name = "{}/{}".format(top_dir,fname)
    print(fname)
    data = mpmplotter.load.load_folder("./{}/".format(folder_name))
    offset = 2
    dpi = 100
    h = data["settings"]["RESOLUTION"]
    d_width = data["settings"]["DOMAIN-SIZE"][0]
    d_height = data["settings"]["DOMAIN-SIZE"][1] - (offset * h)
    d_width = 1700
    d_height = 500
    ratio = d_height / d_width
    width = 0.6*5.90666
    height = width * ratio
    scale = 10
    ybar_scale = 1e-3
    def transform(df):
        df["coord_y"] = df["coord_y"] - (offset*h)
        df["colour"] = df["colour"] * ybar_scale
        return df
    fig = plt.figure(figsize=(width,height),dpi=dpi)
    for i in [-1]:#range(len(data["frames"])):
        p = mpmplotter.plot.plot(data,i,colour_name="damage-ybar",extract_vals=["disp_x","disp_y"],df_transform=transform)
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
        p.set_clim([0,0.5e6*ybar_scale])
        plt.colorbar(p,label="Eq. stress (kPa)")
        plt.xlabel("(m)")
        plt.ylabel("(m)")
        plt.savefig("outframes/frame_{}.png".format(fname,i),bbox_inches='tight')
        plt.savefig("outframes/frame_{}.pdf".format(fname,i),bbox_inches='tight')
plt.close("all")
# plt.show()

