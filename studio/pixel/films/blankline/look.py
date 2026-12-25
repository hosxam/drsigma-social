import sys
from PIL import Image
ims=[Image.open(f'/home/claude/px/vid/{n}/sheet.png').convert('RGB') for n in sys.argv[2:]]
w=980
ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
o=Image.new('RGB',(w*len(ims),max(i.height for i in ims)))
for k,i in enumerate(ims):o.paste(i,(k*w,0))
o.save(sys.argv[1])
