"""Reproduce the public banner artwork and the separate, quantitative study video."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg

root, out = map(Path, sys.argv[1:])
out.mkdir(exist_ok=True)
data = np.loadtxt(root/"inverter/outputs/inverter_timeseries.csv", delimiter=",", skiprows=1)
phase = np.loadtxt(root/"balanced_three_phase_sine/outputs/balanced_three_phase.csv", delimiter=",", skiprows=1)
t, p = data[:,0]*1000, data[:,5]
assert len(p) == 7501 and abs(p.max()-.865314122)<1e-8
assert np.isclose(phase[-1,0],.02)

def banner(name, width, height):
    # Decorative envelope and phase shifts. This artwork is not a measurement.
    w, h = width*2, height*2
    x = np.arange(w)/w
    def wave(cycles):
        return np.interp(cycles % 1, phase[:,0]/.02, phase[:,1])
    y = (np.arange(h)/h)[:,None]
    light = np.exp(-((y-.54)/.21)**2)*(0.4+0.6*wave(1.7*x-.1)**2)
    field = np.zeros((h,w,3), dtype=np.uint8)
    for i,(base,gain) in enumerate([(2,0),(13,19),(23,22)]):
        field[:,:,i] = base + gain*light
    base = Image.fromarray(field)
    def line(draw, values, color, size=1):
        draw.line(list(zip(range(w),np.rint(h*values).astype(int).tolist())),color,size)
    # The envelope follows a smooth transition. A few faint parallel traces
    # broaden the shoulders without obscuring the principal line.
    upper = 0.13 + .59/(1+np.exp(-24*(x-.485))) - .30*np.exp(-((x-.83)/.075)**2)
    lower = .27 + .59/(1+np.exp(-25*(x-.53))) - .25/(1+np.exp(-32*(x-.88)))
    layers = Image.new("RGB",(w,h))
    glow = ImageDraw.Draw(layers)
    line(glow, upper, (56,176,174), 5)
    line(glow, lower, (35,118,156), 4)
    line(glow, x*0+.535, (20,170,165), 4)
    traces = []
    for k in range(36):
        f = k/35
        envelope = (.025+.12*np.exp(-((x-.21)/.095)**2)+.105*np.exp(-((x-.385)/.07)**2)
                    +.29*np.exp(-((x-.80)/.13)**2)+.055*np.exp(-((x-.97)/.15)**2))
        trace = .535 + envelope*wave((7.5+f*.7)*x-.44*f+.23*wave(x*.77))*(.2+.8*f)
        traces.append(trace)
        line(glow,trace,(6,74,79),2)
    from PIL import ImageChops
    for radius in (8,30,85):
        base = ImageChops.add(base,layers.filter(ImageFilter.GaussianBlur(radius)),scale=1)
    draw = ImageDraw.Draw(base,"RGBA")
    for j in range(20):
        line(draw,upper+(j-7)*.006*wave(1.8*x), (44,159,166,45))
        line(draw,lower+(j-8)*.005*wave(1.7*x), (56,166,178,38))
    for j,trace in enumerate(traces):
        line(draw,trace,(69,216,197,58+j*2),1 if j%5 else 2)
    for path in (upper,lower):
        line(draw,path,(140,221,214,178),2)
    line(draw,traces[-1],(139,245,219,172),2)
    line(draw,x*0+.535,(110,232,218,120),1)
    for pos, a, b in ((.21,upper,lower),(.71,upper,lower),(.90,upper,lower)):
        xx=int(pos*w)
        draw.line((xx,h*a[xx],xx,h*b[xx]),fill=(162,223,220,117),width=1)
        for value in (a[xx],b[xx]):
            yy=h*value
            draw.ellipse((xx-3,yy-3,xx+3,yy+3),fill=(191,243,235,215))
    base.resize((width,height),Image.Resampling.LANCZOS).save(out/name)

banner("cover.png",1512,256)
banner("waveform.png",1920,384)
matplotlib.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
fig, ax = plt.subplots(figsize=(12.8,7.2),dpi=100)
fig.subplots_adjust(left=.11,right=.95,top=.75,bottom=.22)
fig.text(.065,.918,"AIMORA    /    POWER SYSTEM SIMULATION",color="#006a79",size=13,weight="bold")
fig.text(.065,.815,"Inverter response to a power step",color="#10273c",size=27,weight="bold")
fig.text(.065,.05,"Average-value model   ·   1 MVA   /   4.16 kV   /   60 Hz   ·   20 µs time step",size=13,color="#455b70")
ax.set(xlim=(49,60),ylim=(.4,.91),xlabel="Time (ms)",ylabel="Active power (pu)")
ax.spines[["top","right"]].set_visible(False)
ax.grid(color="#dde6ea")
ax.step(t,data[:,7],where="post",color="#ac4915",lw=2,ls="--",label="Setpoint")
curve, = ax.plot([],[],color="#006a79",lw=3,label="Output")
dot, = ax.plot([],[],"o",color="#006a79")
ax.legend(loc="lower right",frameon=False,fontsize=13)
note = ax.text(52,.67,"",size=15,color="#10273c")
def frame(i):
    end = int(np.searchsorted(t, min(60,49+i*11/192),side="right"))
    curve.set_data(t[:end],p[:end])
    dot.set_data(t[end-1:end],p[end-1:end])
    note.set_text("At 50 ms the command rises\nfrom 0.45 to 0.85 pu." if i<42 else
                  "The output peaks at 0.86531 pu,\n1.30 ms after the step." if i<136 else
                  "The output approaches 0.85 pu.\nReactive power stays at 0.10 pu.")
    if i==42:
        ax.annotate("0.86531 pu",xy=(51.3,p.max()),xytext=(51.9,.755),
                    arrowprops=dict(arrowstyle="->",color="#006a79"),fontsize=12)
writer=FFMpegWriter(fps=24,codec="libx264",extra_args=["-pix_fmt","yuv420p","-movflags","+faststart"])
with writer.saving(fig,str(out/"inverter.mp4"),100):
    for i in range(264):
        frame(i)
        if i==192: fig.savefig(out/"study.png")
        writer.grab_frame()
