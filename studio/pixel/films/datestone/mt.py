import sys
from PIL import Image
f=sys.argv[2:];a=[Image.open(x).convert('RGB') for x in f];W=max(i.width for i in a);c=Image.new('RGB',(W,sum(i.height for i in a)));y=0
for i in a:c.paste(i,(0,y));y+=i.height
c.save(sys.argv[1]);print(c.size)
