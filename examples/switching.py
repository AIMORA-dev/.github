"""Generate study views from an archived public result. No network solver required."""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
import imageio_ffmpeg
import numpy as np

source, out = map(Path, sys.argv[1:])
out.mkdir(exist_ok=True)
with source.open() as stream:
    rows = list(csv.DictReader(stream))
def channel(key):
    return np.array([float(r[key]) for r in rows])
t = 1000 * channel("time_s")
assert len(t) == 1001 and np.allclose(t, .05*np.arange(1001), rtol=0, atol=1e-10)
navy, teal, amber, blue = "#102f45", "#006e74", "#b54917", "#4955ac"
plt.rcParams.update({"font.size": 13, "text.color": navy, "axes.labelcolor": navy,
                     "xtick.color": navy, "ytick.color": navy, "svg.hashsalt": "aimora",
                     "path.simplify": False, "animation.ffmpeg_path": imageio_ffmpeg.get_ffmpeg_exe()})
def axes(ax):
    ax.set(xlim=(0,50), ylim=(-3,3), xlabel="Time (ms)", ylabel="Voltage (pu)")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8)
    ax.grid(color="#dce6eb")
    ax.set_axisbelow(True)
    ax.axvline(1, color="#637986", ls=":", lw=1.6)

poles = []
for k, phase in enumerate("ABC"):
    bus, bank = channel(f"BUS  {phase}_v_pu"), channel(f"BANK {phase}_v_pu")
    pole = channel(f"switch_voltage_switch_fixed_{k+1}_pu")
    assert np.max(abs(bus-bank-pole)) < 1e-8
    idx = np.argmax(abs(pole))
    assert round(t[idx], 2) == [50,30.55,44.45][k]
    assert round(abs(pole[idx]), 5) == [1.88091,1.85059,2.51504][k]
    poles.append(pole)
    fig, ax = plt.subplots(figsize=(9,5))
    fig.subplots_adjust(left=.11,right=.965,top=.82,bottom=.16)
    axes(ax)
    for y, name, color, style in [(bus,"Bus",teal,"--"),(bank,"Bank",amber,":"),(pole,"Bus − bank",blue,"-")]:
        ax.plot(t,y,style,color=color,lw=2.4,label=name)
    ax.scatter(t[idx],pole[idx],color=blue,s=74,clip_on=False,zorder=6)
    ax.legend(loc="lower left",bbox_to_anchor=(0,1.02),frameon=False,ncol=3)
    ax.set_title(f"Pole {phase}",loc="right",pad=20,fontweight="bold")
    fig.savefig(out/f"pole-{phase}.svg",metadata={"Date":None})
    plt.close(fig)
    print(phase, t[idx], bus[idx], bank[idx], pole[idx])

fig, ax = plt.subplots(figsize=(12.8,7.2))
fig.subplots_adjust(left=.095,right=.95,top=.72,bottom=.23)
axes(ax)
fig.text(.065,.918,"A I M O R A     /     ELECTROMAGNETIC TRANSIENTS",color=teal,weight="bold")
fig.text(.065,.824,"Capacitor bank switching",fontsize=30,weight="bold")
fig.text(.065,.052,"Case 0007    /    Archived simulation    /    60 Hz    /    50 µs sample interval",fontsize=13)
fig.text(.94,.052,"aimora-dev.github.io",ha="right",weight="bold",fontsize=13)
lines = [ax.plot([],[],color=c,lw=2.7,label=f"Pole {p}")[0] for c,p in zip([teal,amber,blue],"ABC")]
ax.legend(loc="lower right",bbox_to_anchor=(1,1.01),frameon=False,ncol=3)
caption = fig.text(.065,.124,"",fontsize=17,color=teal,weight="bold")
clock = fig.text(.94,.835,"",fontsize=22,ha="right")
marker, = ax.plot([],[],"o",color=blue,ms=10)
writer = FFMpegWriter(fps=20,codec="libx264",extra_args=["-pix_fmt","yuv420p","-movflags","+faststart"])
with writer.saving(fig,str(out/"switching.mp4"),100):
    for frame in range(300):
        i = min(1000,5*frame)
        for line, y in zip(lines,poles):
            line.set_data(t[:i+1],y[:i+1])
        clock.set_text(f"{t[i]:.2f} ms")
        caption.set_text("All three poles receive an opening command at 1 ms." if frame<75 else
                         "The bank retains charge as the supply voltage swings." if frame<178 else
                         "Pole C reaches 2.515 pu at 44.45 ms." if frame<245 else
                         "Pole A peaks at the last sample. Extend the record to check the next crest.")
        if frame>=178:
            j = np.argmax(abs(poles[2]))
            marker.set_data([t[j]],[poles[2][j]])
        writer.grab_frame()
