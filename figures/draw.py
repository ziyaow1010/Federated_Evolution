"""Redraw all paper figures with Python, matplotlib and numpy.

Run python figures/draw.py from the repository root. Values are success
percentages (or integer task counts) from the reported experiments.
"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import (FancyBboxPatch, Rectangle, Circle,
                                FancyArrowPatch)
from matplotlib.colors import LinearSegmentedColormap

OUT = Path(__file__).resolve().parent
mpl.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42, "font.size": 8,
                     "font.family": "DejaVu Sans", "axes.linewidth": .6,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.spines.left": False, "axes.spines.bottom": False})
ink, muted, line = "#132D46", "#475D70", "#D6E0E7"
blue, teal, orange, gold = "#19578E", "#007976", "#B7550C", "#E58931"
ice, mint, pale = "#EEF5FB", "#E6F5F1", "#FFF3E2"
mpl.rcParams.update({"text.color": ink, "axes.labelcolor": ink,
                     "xtick.color": muted, "ytick.color": muted})


def canvas(w, h):
    global fig, ax
    fig = plt.figure(figsize=(w/72, h/72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, w), ylim=(h, 0))
    ax.set_axis_off()


def save(name):
    fig.savefig(OUT / (name + ".pdf"), metadata={"CreationDate": None})
    plt.close(fig)


def label(x, y, s, size=8, c=ink, bold=False, ha="center", **kw):
    return ax.text(x, y, s, fontsize=size, ha=ha, va="center", color=c,
                   weight="bold" if bold else "normal", zorder=8, **kw)


def path(points, c=ink, width=1.15, zorder=3, **kw):
    ax.plot(*zip(*points), lw=width, color=c, solid_capstyle="round",
            solid_joinstyle="round", zorder=zorder, **kw)


def rect(x, y, w, h, fill, edge="none", r=0, lw=.85, z=1):
    if r:
        p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}")
    else:
        p = Rectangle((x, y), w, h)
    p.set(facecolor=fill, edgecolor=edge, linewidth=lw, zorder=z)
    ax.add_patch(p)


def dot(x, y, r, c, edge="none", lw=.8, z=5):
    ax.add_patch(Circle((x, y), r, fc=c, ec=edge, lw=lw, zorder=z))


def arrow(x, y, u, v, c=ink, lw=1.2, ms=7):
    ax.add_patch(FancyArrowPatch((x, y), (u, v), arrowstyle="-|>",
                                 mutation_scale=ms, lw=lw, color=c,
                                 shrinkA=0, shrinkB=0, zorder=6))


def heatmap():
    canvas(233, 142)
    a = np.array([[32.3,72.9,22.4,15.2,5.1,34.1,32.5],
                  [87.1,72.9,36.2,4.3,7.7,14.6,37.2],
                  [58.1,76.3,20.7,21.7,7.7,29.3,36.5],
                  [67.7,84.7,86.2,32.6,0,63.4,59.1],
                  [45.2,69.5,63.8,73.9,0,31.7,50.7],
                  [64.5,76.3,58.6,30.4,59,39,55.5],
                  [58.1,76.3,25.9,19.6,5.1,51.2,40.1],
                  [87.1,83.1,84.5,76.1,56.4,65.9,76.3]])
    n = np.array([31,59,58,46,39,41])
    counts = np.rint(a[:, :6]*n/100).astype(int)
    assert np.allclose(counts.sum(1)*100/sum(n), a[:,6], atol=.051)
    assert np.trace(counts[1:7]) == 200 and counts[-1].sum() == 209
    cmap = LinearSegmentedColormap.from_list("success",
                ["#F3F7FB","#C4DFEF","#76B9D1","#226E9F","#0B365F"])
    tasks = ["Look","Pick","Clean","Cool","Heat","Two"]
    label(0, 7, "Source", 7.4, muted, True, "left")
    for j, name in enumerate(tasks+["Total"]):
        label(47+j*26.3+3*(j==6), 7, name, 7.45, muted, j==6)
    for i, name in enumerate(["Base"]+tasks+["FedEvo"]):
        y = 22 + i*15.4 + (i>0)*2.4 + (i==7)*3.4
        label(0, y, name, 7.75, teal if i==7 else ink, i in [0,7], "left")
        for j, val in enumerate(a[i]):
            x = 47+j*26.3+3*(j==6)
            rect(x-12.75, y-7.25, 25.5, 14.5, cmap(val/95))
            if i == j+1 and j < 6:
                rect(x-12.3,y-6.8,24.6,13.6,"none",gold,0,1.55,5)
            label(x, y+.2, f"{val:.1f}", 7.7,
                  "white" if val>=60 else ink, i==7 or j==6)
    save("coverage")


def partitions():
    canvas(233, 115)
    xx = lambda x: 56 + (x-30)*3.06
    dot(10,7,2.65,orange)
    label(16,7,"One source (mean)",7.6,ink,False,"left")
    ax.scatter([116],[7],marker="D",s=18,color=blue,zorder=6)
    label(123,7,"All sources",7.6,ink,False,"left")
    for x in range(30,81,10):
        path([(xx(x),17),(xx(x),91)],line,.65)
        label(xx(x),99,x,7.2,muted)
    for i,(name,one,full) in enumerate(zip(
            ["IID","Dirichlet","Room","Task type"],
            [62.3,51.2,51.7,46.5], [69.3,69.3,73.7,76.3])):
        y = 26+19*i
        label(0,y,name,8,ink,False,"left")
        path([(xx(one),y),(xx(full),y)],"#98ACBC",1.8)
        dot(xx(one),y,3,orange)
        ax.scatter([xx(full)],[y],marker="D",s=19,color=blue,zorder=6)
        label(xx(one)-5,y,f"{one:.1f}",7.6,orange,False,"right")
        label(xx(full)+5,y,f"{full:.1f}",7.6,blue,True,"left")
    label(132,110,"Test success (%)",7.7)
    save("partitions")


def public():
    canvas(233, 119)
    x = lambda p: 65+1.765*p
    rect(24,3,6,6,orange)
    label(35,6,"Unguided",7.65,ink,False,"left")
    rect(108,3,6,6,teal)
    label(119,6,"Skill-guided",7.65,ink,False,"left")
    for p in range(0,81,20):
        path([(x(p),15),(x(p),95)],line,.6,zorder=0)
        label(x(p),102,p,7.3,muted)
    for i,(task,n,raw,skill) in enumerate([
            ("ALFWorld",480,134,347),("WebShop",190,10,34),
            ("AppWorld",75,19,32),("ScienceWorld",501,163,256)]):
        y = 24+20.4*i
        label(0,y,task,7.85,ink,False,"left")
        for wins,offset,c in [(raw,-4.1,orange),(skill,4.1,teal)]:
            u=x(100*wins/n)
            rect(65,y+offset-3.45,u-65,6.9,c)
            label(u+3,y+offset,f"{wins}/{n}",7.1,c,False,"left")
    label(138,113,"Public tasks solved (%)",7.7)
    save("public")



def training_tasks():
    """ALFWorld seed 0, different tasks represented in the training archive."""
    canvas(233, 123)
    xs = lambda n: 65 + (n - 340)*1.78
    ys = [29, 51, 73, 95]
    colors = [muted, orange, blue]

    def mark(x, y, j):
        ax.scatter([x], [y], marker=["o", "s", "D"][j],
                   s=[24, 22, 24][j], color=colors[j], edgecolors="white",
                   linewidths=.55, zorder=6)
    for j, x in enumerate([22, 91, 160]):
        mark(x, 5, j)
        label(x + 7, 5, f"Round {j+1}", 7.6, ink, False, "left")
    for n in [340, 360, 380, 400, 420]:
        path([(xs(n), 15), (xs(n), 103)], line, .6, zorder=0)
        label(xs(n), 109, n, 7.1, muted)
    label(141, 119, "Distinct training tasks", 7.7)
    for i, (method, values) in enumerate([
            ("Centralized", (350,392,408)), ("FedIT", (363,398,417)),
            ("FLoRA", (363,414,421)), ("FedEvo", (347,395,416))]):
        y = ys[i]
        label(0, y, method, 7.95, blue if i==3 else ink, i==3, "left")
        path([(xs(values[0]),y), (xs(values[-1]),y)], "#A9BCCB", 1.25)
        for j, n in enumerate(values):
            mark(xs(n), y, j)
            dx = [-5.2, -5.2, 5.2][j]
            label(xs(n) + dx, y, str(n), 7.45, colors[j], j==2,
                  "right" if j!=2 else "left", bbox=dict(
                      boxstyle="square,pad=0.075", linewidth=0, facecolor="white"))
    save("training_tasks")


def rounds():
    canvas(485, 119)
    datasets = [
        ("ALFWorld",274,[[32.5,76.3,78.8,74.8],[32.8,65.7,71.9,80.7],
                        [30.3,76.3,75.5,81.4]],69.7),
        ("WebShop",500,[[6.8,25.4,32.6,39.2,40.4,42.2],
                       [6.6,30.2,32.6,41,43.4,41.2],
                       [7.4,35.2,45.2,50.8,52,52.8]],25),
        ("AppWorld",168,[[26.8,41.7,42.9,48.2],[28.6,32.1,35.7,28.6],
                       [23.8,23.8,33.3,43.5]],29.2),
        ("ScienceWorld",271,[[30.6,45.4,47.6,48.3]],49.8)]
    path([(108,6),(124,6)],blue,1.45)
    dot(116,6,2,blue)
    label(128,6,"Deployed model",7.8,ink,False,"left")
    path([(207,6),(223,6)],orange,1.2,ls=(0,(3,1.8)))
    label(227,6,"Base + final skills",7.8,ink,False,"left")
    rect(314,2,14,8,"#C7E3F0")
    label(332,6,"±1 SD",7.8,ink,False,"left")
    label(5,63,"Success (%)",8,ink,False,rotation=90)
    yy = lambda v: 95-v*.74
    for i,(name,n,values,ref) in enumerate(datasets):
        a = np.rint(np.array(values)*n/100)*100/n
        m = a.mean(0)
        x0 = 31+114*i
        xs = np.linspace(x0,x0+86,len(m))
        label(x0+43,20,name,8.6,ink,True)
        for p in range(0,81,20):
            path([(x0,yy(p)),(xs[-1],yy(p))],line,.6)
            if i==0:
                label(x0-5,yy(p),p,7.15,muted,False,"right")
        for r,x in enumerate(xs):
            label(x,103,r,7.4,muted)
        if a.shape[0]>1:
            s = a.std(0,ddof=1)
            ax.fill_between(xs,yy(m-s),yy(m+s),lw=0,color="#C7E3F0",zorder=2)
        path([(x0,yy(ref)),(xs[-1],yy(ref))],orange,1.15,ls=(0,(3,1.8)))
        path(list(zip(xs,yy(m))),blue,1.55)
        for x,y in zip(xs,yy(m)):
            dot(x,y,2.15,blue,"white",.45)
        label(xs[-1]+3.3,yy(m[-1]),f"{m[-1]:.1f}",7.3,blue,True,"left")
    label(248,114,"Communication round",8)
    save("rounds")

def sheet(x, y, c, scale=1, check=True, order=2):
    s=scale
    rect(x-8*s,y-10*s,16*s,20*s,"white",c,1.6*s,1.1,order)
    for dy,dx in [(-5,4),(-1,4),(3,1)]:
        path([(x-4*s,y+dy*s),(x+dx*s,y+dy*s)],c,1.05*s,zorder=order+.5)
    if check:
        dot(x+7*s,y+7*s,5.5*s,c,"white",.7)
        path([(x+4.5*s,y+7*s),(x+6.4*s,y+8.8*s),(x+9.5*s,y+5.4*s)],
             "white",1.15*s,zorder=7)


def task_icon(x, y, i, c):
    if i==0:
        rect(x-11,y-6,22,14,"white",c,2,1.25)
        rect(x-8,y-3,11,8,ice,c,1,1)
        for dy in [-2,2]:
            dot(x+7,y+dy,1.1,c)
        for dx in [-4,0,4]:
            path([(x+dx,y-8),(x+dx-1,y-10),(x+dx,y-12)],c,1)
    if i==1:
        path([(x-11,y+1),(x-9,y+6),(x-6,y+8),(x+6,y+8),
              (x+9,y+6),(x+11,y+1),(x-11,y+1)],c,1.4)
        path([(x-7,y+1),(x-7,y-8),(x-5,y-10),(x-1,y-10),
              (x+1,y-8),(x+1,y-6)],c,1.5)
        dot(x+1,y-2.3,1.15,c)
        dot(x+8,y-5,1.55,"white",c,.95)
        dot(x+5,y-9,1.1,"white",c,.85)
    if i==2:
        rect(x-7,y-10,14,20,"white",c,1.7,1.35)
        path([(x-7,y-2.5),(x+7,y-2.5)],c,1)
        for yy in [-7,1]:
            path([(x-4, y+yy),(x-4,y+yy+2.2)],c,1.25)


def overview():
    canvas(485,159)
    rect(0,0,176,132,mint,"none",6)
    rect(257,0,228,132,ice,"none",6)
    label(88,12,"Clients",10.1,teal,True)
    label(88,25,"Non-parametric learning",8.5,ink)
    label(371,12,"Server",10.1,blue,True)
    label(371,25,"Parametric learning",8.5,ink)
    for i,(name,c) in enumerate(zip(["Heat","Clean","Cool"],[orange,teal,blue])):
        y=50+i*31
        rect(7,y-13,120,26,"white","none",4)
        task_icon(24,y,i,c)
        label(42,y,name,8.1,ink,False,"left")
        arrow(72,y,90,y,muted,1,6)
        sheet(105,y,c,.87)
        path([(128,y),(137,y),(147,81)],teal,1)
    dot(148,81,2.3,teal)
    label(216,59,"Validated skills",8.35,teal,True)
    label(216,70,"+ counts",8,muted)
    arrow(148,81,272,81,teal,1.4,8)
    arrow(270,96,151,96,muted,.95,6)
    label(217,106,"Peer checks",7.65,muted)
    for idx,(x,y,c) in enumerate([(284,74,orange),(289,78,teal),(294,82,blue)]):
        sheet(x,y,c,1.07,False,2+idx)
    label(288,47,"Skill library",8.15,ink,True)
    label(288,111,"Select",7.85,muted)
    arrow(308,81,334,81,blue,1.2)
    label(355,47,"Public tasks",8.15,ink,True)
    rect(337,63,36,31,"white",blue,3,1)
    path([(337,70),(373,70)],blue,.85)
    for x in [341,344,347]:
        dot(x,66.5,.78,blue)
    path([(343,86),(350,78),(357,86),(367,76)],teal,1.25)
    for x,y in [(343,86),(350,78),(357,86),(367,76)]:
        dot(x,y,2.15,teal,"white",.55)
    label(355,111,"Execute",7.85,muted)
    arrow(378,81,421,81,blue,1.2)
    label(399,71,"Success",7.55,blue)
    label(441,47,"Shared model",8.15,ink,True)
    rect(428,65,26,26,"white",blue,3,1.3)
    for dd in [-7,-2.4,2.4,7]:
        for sign in [-1,1]:
            path([(441+sign*13,78+dd),(441+sign*16,78+dd)],blue,1)
            path([(441+dd,78+sign*13),(441+dd,78+sign*16)],blue,1)
    label(441,78,"θ",13,blue,True)
    label(441,106,"Train without",7.85,muted)
    label(441,116,"skill text",7.85,muted)
    path([(441,132),(441,147),(312,147)],blue,1.25)
    label(252,147,"Updated model API",8.65,blue,True)
    path([(192,147),(67,147)],blue,1.25)
    arrow(67,147,67,132,blue,1.25)
    save("overview")


if __name__ == "__main__":
    heatmap()
    overview()
    partitions()
    public()
    training_tasks()
    rounds()
