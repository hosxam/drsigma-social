from PIL import Image
import sys
i=Image.open('/home/claude/px/vid/twocalendars/sheet.png');print(i.size);h=i.height//2
i.crop((0,0,2160,h)).save('/home/claude/px/vid/twocalendars/s1.png');i.crop((0,h,2160,2*h)).save('/home/claude/px/vid/twocalendars/s2.png')