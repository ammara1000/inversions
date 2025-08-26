import math
import cmath
import numpy as np
from PIL import Image
def is_mandelbrot(a,b,max_iteration):
    c=complex(a,b)
    z=0
    for i in range(max_iteration):
        z=iteration(z,c)
        #print(z,z.real,z.imag)
        if math.isnan(z.real) or math.isnan(z.imag):
            return False
    return True
def iteration(z,c):
    return z*z+c

def run(size,precision,max_itration):
    im = Image.open("./assets/mandelbrot.png").convert("RGB")
    im=im.resize((size*precision*2,size*precision*2))
    im.save("./assets/mandelbrot.png")
    im = Image.open("./assets/mandelbrot.png").convert("RGB")
    pix = im.load()
    #list_=[]
    percent=0
    print("progress:",percent,"%")
    for x in range(-(size*precision),(size*precision)):
        #sublist=[]
        for y in range(-(size*precision),(size*precision)):
            point=is_mandelbrot(y/precision,x/precision,max_itration)
            if point:
                pix[y+(size*precision),x+(size*precision)]=(0,0,0)
            else:
                pix[y+(size*precision),x+(size*precision)]=(255,255,255)
            #sublist.append(point)
        #list_.append(sublist)
        old_percent=percent
        percent=int((x+(size*precision))*100/(2*precision*size))
        if percent>old_percent:
            print("progress:",percent,"%")
    #print(np.array(list_))
    im.save("./assets/mandelbrot.png")
run(2,200,200)