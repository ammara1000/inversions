import image_matplotlib
import math
base_color=(255,255,255)
mode_is_invertable=True
uses_tab=False
dir1=(750,0)
dir2=(750,1)
#rapport=2*math.pi
#rapport=50
mode_id="plis"
#mode="oskar1((x,y),center,dir1,dir2)"
#mode="oskar3((x,y),center,dir1,dir2)"
#mode="invert(center,radius,(x,y))"
#mode="baptiste2((x,y),center,rapport)"
#mode="oskar3((x,y),center, dir1, dir2)"
mode="plis(tab,dir1,dir2,dir3,dir4)"
file="baptiste"
image_matplotlib.main(file,base_color,mode_is_invertable,uses_tab,mode,mode_id)