"""PixelDrishti — photographic ASCII art, particle motion, and simulated blinking."""
from pathlib import Path
import math
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
RAMP = " .:-=+*#%@"
FPS = 30
LOOP_SECONDS = 14.0
CELL_W, CELL_H = 7, 11
COLS = 180
INK = (235, 232, 224)

def smooth(a):
    a = np.clip(a, 0, 1)
    return a*a*(3-2*a)

def font_for_cells():
    for name in ("consolab.ttf", "DejaVuSansMono-Bold.ttf", "consola.ttf", "DejaVuSansMono.ttf"):
        try:
            return ImageFont.truetype(name, 11)
        except OSError:
            pass
    return ImageFont.load_default()

class PixelDrishtiAnimation:
    def __init__(self, photo=ROOT / "assets" / "eyes.png"):
        img = Image.open(photo).convert("L")
        self.aspect = img.width / img.height
        self.source = np.asarray(img.resize((1000, round(1000/self.aspect)),
                                            Image.Resampling.LANCZOS),
                                 dtype=np.float32) / 255
        self.cols = COLS
        self.rows = max(1, round(COLS * CELL_W / CELL_H / self.aspect))
        self.width = self.cols * CELL_W
        self.height = self.rows * CELL_H
        yy, xx = np.mgrid[0:self.rows, 0:self.cols]
        self.u = (xx + .5) / self.cols
        self.v = (yy + .5) / self.rows
        rng = np.random.default_rng(31)
        self.scatter_x = rng.normal(0, self.width*0.36, self.u.shape)
        self.scatter_y = rng.normal(0, self.height*0.67, self.u.shape)
        self.phase = rng.uniform(0, 2*math.pi, self.u.shape)
        self.noise = rng.random(self.u.shape)
        self.random_chars = rng.integers(1, len(RAMP), self.u.shape)
        font = font_for_cells()
        masks = []
        for char in RAMP:
            mask = Image.new("L", (CELL_W, CELL_H))
            d = ImageDraw.Draw(mask)
            if char != " ":
                box = d.textbbox((0,0), char, font=font)
                x = (CELL_W-(box[2]-box[0]))/2-box[0]
                y = (CELL_H-(box[3]-box[1]))/2-box[1]
                d.text((round(x),round(y)),char,255,font=font)
            masks.append(mask)
        self.masks = masks
        self.atlas = np.stack([np.asarray(a) for a in masks])

    def sample(self, t, blink):
        # Warp the photographic eye band, leaving eyebrows and nose intact.
        u = self.u + .003 * math.sin(t*1.6)
        v = self.v.copy()
        strength = np.maximum(
            np.exp(-((u-.247)/.18)**6),
            np.exp(-((u-.777)/.18)**6))
        b = np.clip(blink*strength, 0, .995)
        a, z = .30, .87
        old_top, old_bottom = .43, .73
        new_top = old_top + .267*b
        new_bottom = old_bottom - .029*b
        v = np.where((v>=a)&(v<new_top),
                     a+(v-a)*(old_top-a)/np.maximum(.001,new_top-a), v)
        # Use original coordinates for the remaining piecewise conditions.
        q = self.v
        v = np.where((q>=new_top)&(q<new_bottom),
                     old_top+(q-new_top)*(old_bottom-old_top)/
                     np.maximum(.003,new_bottom-new_top), v)
        v = np.where((q>=new_bottom)&(q<z),
                     old_bottom+(q-new_bottom)*(z-old_bottom)/
                     np.maximum(.001,z-new_bottom), v)
        h,w = self.source.shape
        xs = np.clip(u, 0, 1)*(w-1)
        ys = np.clip(v, 0, 1)*(h-1)
        x0,y0 = xs.astype(int),ys.astype(int)
        x1,y1 = np.minimum(x0+1,w-1),np.minimum(y0+1,h-1)
        dx,dy = xs-x0,ys-y0
        gray = (self.source[y0,x0]*(1-dx)*(1-dy)
                + self.source[y0,x1]*dx*(1-dy)
                + self.source[y1,x0]*(1-dx)*dy
                + self.source[y1,x1]*dx*dy)
        gray = np.clip((gray-.045)/.60, 0, 1)**.52
        return np.rint(gray*(len(RAMP)-1)).astype(np.uint8)

    def draw(self, seconds, width=1400, height=650):
        t = seconds % LOOP_SECONDS
        canvas = Image.new("RGB",(width,height),(9,10,13))
        xoff=(width-self.width)//2
        yoff=(height-self.height)//2
        blink = max(math.exp(-((t-6.8)/.13)**2),
                    math.exp(-((t-10.9)/.15)**2))
        ids = self.sample(t, blink)
        if t < 1.2:
            return canvas
        progress = float(smooth((t-1.2)/3.0))
        if progress >= .9999:
            tiles = self.atlas[ids]
            mask = tiles.transpose(0,2,1,3).reshape(self.height,self.width)
            art = Image.new("RGB",(self.width,self.height),(9,10,13))
            art.paste(INK,(0,0,self.width,self.height),Image.fromarray(mask))
            canvas.paste(art,(xoff,yoff))
        else:
            # Randomly scattered ASCII characters flow into a regular grid.
            sx = (1-progress)*self.scatter_x + (1-progress)*24*np.sin(t*8+self.phase)
            sy = (1-progress)*self.scatter_y + (1-progress)*18*np.cos(t*7+self.phase)
            gx = xoff + self.u*self.width - CELL_W/2 + sx
            gy = yoff + self.v*self.height - CELL_H/2 + sy
            chosen = np.where(self.noise < progress, ids, self.random_chars)
            appear = self.noise < min(1, (t-1.2)*3)
            for x,y,i in zip(gx[appear],gy[appear],chosen[appear]):
                x,y,i = int(x),int(y),int(i)
                if i and -CELL_W < x < width and -CELL_H < y < height:
                    canvas.paste(INK,(x,y,x+CELL_W,y+CELL_H),self.masks[i])
        return canvas

def main():
    import tkinter as tk
    from PIL import ImageTk
    animation=PixelDrishtiAnimation()
    root=tk.Tk()
    root.title("PixelDrishti")
    root.configure(bg="#090a0d")
    root.geometry("1350x620")
    root.attributes("-fullscreen", True)
    label=tk.Label(root,bg="#090a0d",borderwidth=0,highlightthickness=0)
    label.pack(fill="both",expand=True)
    clock=time.perf_counter()
    state={"full":True,"start":clock,"paused":False,"pause":0.0}
    def toggle(_=None):
        state["full"]=not state["full"]
        root.attributes("-fullscreen",state["full"])
    def restart(_=None):
        state["start"]=time.perf_counter()
        state["pause"]=0.0
    def pause(_=None):
        now=time.perf_counter()
        if state["paused"]:
            state["start"]=now-state["pause"]
        else:
            state["pause"]=now-state["start"]
        state["paused"]=not state["paused"]
    root.bind("<Escape>",lambda _:root.destroy())
    root.bind("<F11>",toggle)
    root.bind("<space>",pause)
    root.bind("r",restart)
    def tick():
        elapsed=state["pause"] if state["paused"] else time.perf_counter()-state["start"]
        w=max(1,label.winfo_width())
        h=max(1,label.winfo_height())
        frame=animation.draw(elapsed)
        ratio=min(w/frame.width,h/frame.height)
        frame=frame.resize((max(1,round(frame.width*ratio)),
                            max(1,round(frame.height*ratio))),Image.Resampling.NEAREST)
        label.image=ImageTk.PhotoImage(frame)
        label.configure(image=label.image)
        root.after(max(1,1000//FPS),tick)
    root.after(100,tick)
    root.mainloop()

if __name__ == "__main__":
    main()
