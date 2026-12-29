# Draws the tab icon: the orange potion from the shelf on a 16x16 grid -> icon.png (64x64, whole-pixel scaling)
from PIL import Image, ImageDraw
im=Image.new("RGBA",(16,16),(0,0,0,0)); d=ImageDraw.Draw(im)
def R(x,y,w,h,c): d.rectangle([x,y,x+w-1,y+h-1],fill=c)
R(4,0,8,2,"#9a7440"); R(4,1,8,1,"#7a5a30")        # cork
R(5,2,6,2,"#c9a227"); R(5,2,2,2,"#ffd24a")        # gold neck
R(3,4,10,12,"#6b564a"); R(2,5,12,10,"#6b564a")    # glass
R(3,5,10,10,"#ff8c1a"); R(3,5,10,2,"#ffb066")     # orange brew, light along the top
R(3,7,2,8,"#ff9f3d"); R(3,5,2,2,"#ffd9a8"); R(4,8,1,4,"#fff1d6")  # shine
im.resize((64,64),0).save("icon.png",optimize=True)
