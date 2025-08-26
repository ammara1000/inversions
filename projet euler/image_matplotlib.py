from PIL import Image

import matplotlib.pyplot as plt
import numpy as np
import math
import image
from matplotlib.widgets import Slider,Button


def setup(file,mode_id_):
    global mode_id
    global r
    global C,dir1,dir2,dir3,dir4,dragging_point,xlim,ylim,summet,x_size,y_size,r_slider,rapport
    #file = "lion"
    mode_id=mode_id_


    img_= Image.open("./assets/"+file+".png").convert("RGB")
    img = np.asarray(img_)


    y_size,x_size,_ = img.shape
    #print(img.shape)


    C = (x_size/2,y_size/2)
    r,r_min,r_max = 20,0,max(x_size,y_size)
    dir1 = (x_size/2,y_size/2)
    dir2 = (x_size/2,y_size/2+1)
    dir3 = (x_size/2+1,y_size/2)
    dir4 = (x_size/2+1,y_size/2+1)

    rapport=0
    
    xlim = (0,x_size)
    ylim = (0,y_size)

    summet = (x_size/2,y_size/2)
    a,a_min,a_max = 1,0,5



    dragging_point = 0
    
    global centre_dragging,summet_dragging
    centre_dragging = False
    dragging_point = 0
    summet_dragging = False

    global fig
    global ax
    fig, ax = plt.subplots()
    plt.subplots_adjust(bottom=0.25)
    global imgplot
    imgplot = ax.imshow(img)

    if mode_id=="invert":
        ax_r_slider = plt.axes((0.25, 0.1, 0.65, 0.03))

        r_slider = Slider(
            ax=ax_r_slider,
            label="rayon",
            valmin=r_min,
            valmax=r_max,
            valinit=r,
            valstep=0.01
        )
    elif mode_id=="baptiste2":
        rapport=1
        ax_r_slider = plt.axes((0.25, 0.1, 0.65, 0.03))
        r_slider = Slider(
            ax=ax_r_slider,
            label="rapport",
            valmin=0,
            valmax=r_max/10,
            valinit=rapport,
            valstep=0.01
        )
    elif mode_id=="oskar2":
        ax_a_slider = plt.axes((0.25, 0.1, 0.65, 0.03))
        global a_slider
        a_slider = Slider(
            ax=ax_a_slider,
            label="rayon",
            valmin=a_min,
            valmax=a_max,
            valinit=a,
            valstep=0.01
        )

        
def update_r_slider(val):
    global r
    r = val
    update()

def update_rapport_slider(val):
    global rapport
    rapport = val
    #print(rapport)
    update()

def update_a_slider(val):
    global a
    a = val
    update()

def update():
    global C
    if mode_id=="invert":
        centre_plot.set_data([C[0]],[C[1]])
        angle = np.linspace(0,math.pi*2,400)
        x = np.cos(angle)*r+C[0]
        y = np.sin(angle)*r+C[1]
        cercle_plot.set_data(x,y)

    elif mode_id in ("oskar1","oskar3"):
        centre_plot.set_data([C[0]],[C[1]])
        dir1_plot.set_data([dir1[0]],[dir1[1]])
        dir2_plot.set_data([dir2[0]],[dir2[1]])
    # DROITE_PLOT
        if dir1[0] == dir2[0]:
            d_equ = {"a":1,"b":0,"c":-dir1[0]}
            #print(d_equ)
            x_vals = [dir1[0], dir1[0]]
            y_vals = ylim
        else:
            m = (dir2[1]-dir1[1]) / (dir2[0]-dir1[0])
            h = dir1[1] - m * dir1[0]
            d_equ = {"a":m, "b":-1, "c":h}
            x_vals = np.array(xlim)
            y_vals = m * x_vals + h

        droite_plot.set_data(x_vals, y_vals)
    elif mode_id=="oskar2":
        #parabole
        summet_plot.set_data([summet[0]],[summet[1]])
        x_data = np.linspace(0,x_size,400)
        y_data = a*x_data**2
        
        ...

    elif mode_id=="baptiste2":
        #spirale
        centre_plot.set_data([C[0]],[C[1]])
        angle = np.linspace(0,math.pi*2,400)
        x_data = rapport * angle * np.cos(angle) + C[0]
        y_data = -(rapport * angle * np.sin(angle)) + C[1]
        spiral_plot.set_data(x_data,y_data)

    elif mode_id=="plis":
        dir1_plot.set_data([dir1[0]],[dir1[1]])
        dir2_plot.set_data([dir2[0]],[dir2[1]])
        dir3_plot.set_data([dir3[0]],[dir3[1]])
        dir4_plot.set_data([dir4[0]],[dir4[1]])

        if dir1[0] == dir2[0]:
            d_equ = {"a":1,"b":0,"c":-dir1[0]}
            #print(d_equ)
            x_vals = [dir1[0], dir1[0]]
            y_vals = ylim
        else:
            m = (dir2[1]-dir1[1]) / (dir2[0]-dir1[0])
            h = dir1[1] - m * dir1[0]
            d_equ = {"a":m, "b":-1, "c":h}
            x_vals = np.array(xlim)
            y_vals = m * x_vals + h
        droite1_plot.set_data(x_vals, y_vals)

        if dir3[0] == dir4[0]:
            d_equ = {"a":1,"b":0,"c":-dir3[0]}
            #print(d_equ)
            x_vals = [dir3[0], dir3[0]]
            y_vals = ylim
        else:
            m = (dir4[1]-dir3[1]) / (dir4[0]-dir3[0])
            h = dir3[1] - m * dir3[0]
            d_equ = {"a":m, "b":-1, "c":h}
            x_vals = np.array(xlim)
            y_vals = m * x_vals + h
        droite2_plot.set_data(x_vals, y_vals)


    fig.canvas.draw_idle()
    
    #print("update")
def on_press(event):
    global centre_dragging,dragging_point

    if mode_id=="invert":
        if centre_plot.contains(event)[0]:
            centre_dragging = True

    elif mode_id in ("oskar1","oskar3"):
        if centre_plot.contains(event)[0]:
            centre_dragging = True
        elif dir1_plot.contains(event)[0]:
            dragging_point = 1
        elif dir2_plot.contains(event)[0]:
            dragging_point = 2  
    elif mode_id=="oskar2":
        if summet_plot.contains(event)[0]:
            summet_dragging = True

    elif mode_id=="baptiste2":
        if centre_plot.contains(event)[0]:
            centre_dragging = True

    elif mode_id=="plis":
        if dir1_plot.contains(event)[0]:
            dragging_point = 1
        elif dir2_plot.contains(event)[0]:
            dragging_point = 2  
        elif dir3_plot.contains(event)[0]:
            dragging_point = 3
        elif dir4_plot.contains(event)[0]:
            dragging_point = 4

def on_release(event):
    global centre_dragging,summet_dragging,dragging_point
    centre_dragging = False
    dragging_point = 0
    summet_dragging = True

def on_motion(event):
    global C,dir1,dir2,dir3,dir4
    if event.xdata is not None and event.ydata is not None:
        if centre_dragging:
            C = (event.xdata,event.ydata)
        elif dragging_point==1:
            dir1 = (event.xdata,event.ydata)
        elif dragging_point==2:
            dir2 = (event.xdata,event.ydata)
        elif dragging_point==3:
            dir3 = (event.xdata,event.ydata)
        elif dragging_point==4:
            dir4 = (event.xdata,event.ydata)
        update()
        
def setup2(mode_id):
    global cercle_plot
    global centre_plot,dir1_plot,dir2_plot,dir3_plot,dir4_plot,summet_plot,spiral_plot,droite1_plot,droite2_plot
    global button,droite_plot

    if mode_id in ("baptiste2","invert","oskar1","oskar3"):
        centre_plot, = ax.plot([], [],"o")

    if mode_id=="invert":
        centre_plot, = ax.plot([], [],"o")
        r_slider.on_changed(update_r_slider)
        cercle_plot, = ax.plot([], [],"o")
    elif mode_id in ("oskar1","oskar3"):
        centre_plot, = ax.plot([], [],"o")
        dir1_plot, = ax.plot([], [],"o")
        dir2_plot, = ax.plot([], [],"o")
        droite_plot, = ax.plot([], [])
        
    elif mode_id=="oskar2":
        summet_plot, = ax.plot([],[],"o")
        a_slider.on_changed(update_a_slider)
        parabole_plot, = ax.plot([],[],"o")
    
    elif mode_id=="baptiste2":
        centre_plot, = ax.plot([], [],"o")
        spiral_plot, = ax.plot([], [], "o")
        r_slider.on_changed(update_rapport_slider)
        
    elif mode_id=="plis":
        dir1_plot, = ax.plot([], [],"o")
        dir2_plot, = ax.plot([], [],"o")
        dir3_plot, = ax.plot([], [],"o")
        dir4_plot, = ax.plot([], [],"o")
        droite1_plot, = ax.plot([], [])
        droite2_plot, = ax.plot([], [])
    
    
    
    ax.set_aspect('equal', adjustable='box')

    ax_button = fig.add_axes([0.5, 0.03, 0.1, 0.075])
    button = Button(ax_button,"Transform")
def on_clicked(event,file,base_color,mode_is_invertable,mode,rapport,uses_tab,mode_id):
    image.run(r,C,file,base_color,mode_is_invertable,mode,dir1,dir2,dir3,dir4,rapport,uses_tab,mode_id)
    
    display_result()

def display_result():
    img_= Image.open("./assets/result.png")
    img = np.asarray(img_)
    imgplot = ax.imshow(img)
    fig.canvas.draw_idle()
#display_result()

def main(file,base_color,mode_is_invertable,uses_tab,mode,mode_id):
    setup(file,mode_id)
    setup2(mode_id)

    button.on_clicked(lambda event:on_clicked(event,file,base_color,mode_is_invertable,mode,rapport,uses_tab,mode_id))
    update()

    fig.canvas.mpl_connect('button_press_event', on_press)
    fig.canvas.mpl_connect('button_release_event', on_release)
    fig.canvas.mpl_connect('motion_notify_event', on_motion)

    plt.show()
#main()
