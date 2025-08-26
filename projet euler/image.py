from PIL import Image
import calc
import numpy
import math


def run(radius=1,center=(0,0),file="result",base_color=(0,0,0),mode_is_invertable=False,mode="invert(center,radius,(x,y))",dir1=(0,0),dir2=(0,1),dir3=(0,0),dir4=(0,1),rapport=1,uses_tab=False,mode_id="invert"):
    print("transformation en cours")
    if mode_id=="oskar1":
        radius=calc.distpd(center,dir1,dir2)
    if mode_id == "oskar3":
        radius = calc.distpd(center, dir1, dir2)
    if mode_id=="invert":
        mode_is_invertable=True
    if mode_id=="baptiste2":
        mode_is_invertable=True
        radius = 0
    if mode_id=="plis":
        mode_is_invertable=False
        uses_tab=True
    im = Image.open("./assets/"+file+".png") # Can be many different formats.


    if im.mode!="RGB":
        im=im.convert("RGB")
    #print(list(im.getdata()))
    pix = im.load()
    #print (im.size)  # Get the width and hight of the image for iterating over
    if not uses_tab:
        result=[]
        for x in range(im.size[0]):
            sub_result=[]
            for y in range(im.size[1]):
                sub_result.append(base_color)
            result.append(sub_result)
        for x in range(im.size[0]):
            for y in range(im.size[1]):
                r=eval(f"calc.{mode}")
                if r is not None:
                    color = pix[x,y]
                    try:
                        result[int(r[0])][int(r[1])]=color
                    except IndexError:
                        pass#print(IndexError,(x,y),r)
        if mode_is_invertable:
            for x in range(im.size[0]):
                for y in range(im.size[1]):
                    r=eval(f"calc.{mode}")
                    #r=(x,y)
                    if result[x][y]==base_color and calc.distance(center,(x,y))>radius:
                        if r is not None:
                            color=base_color
                            try:
                                color = pix[int(r[0]),int(r[1])]
                            except IndexError:
                                pass#print(IndexError,(x,y),r)
                            result[x][y]=color
                                #print(result)
                                #input()
        #print(numpy.array(result))
    if uses_tab:
        tab=[]
        for x in range(im.size[0]):
            sub_tab=[]
            for y in range(im.size[1]):
                sub_tab.append(pix[x,y])
            tab.append(sub_tab)
        result=eval(f"calc.{mode}")
    for x in range(len(result)):
        for y in range(len(result[x])):
            #print(x,y,result[x][y])
            #print(x,y)
            #print(result[x][y])
            #print(result[x][y])
            pix[x,y]=result[x][y]
    im.save("./assets/result.png")
    print("done")
    return

#run()