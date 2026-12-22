from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
i=Image.open('/home/claude/site/v2/assets/img/logo-m.webp').convert('RGBA');i=i.crop(i.getbbox());h=74;i=i.resize((round(i.width*h/i.height),h),Image.LANCZOS)
f=ImageFont.truetype('silk.ttf',32);d=ImageDraw.Draw(Image.new('L',(1,1)));w=int(d.textlength('DrSigma',font=f));gap=18;tw=i.width+gap+w;x=(1080-tw)//2;cy=1800
L=Image.new('RGBA',(1080,1920));L.paste(i,(x,cy-h//2),i);D=ImageDraw.Draw(L);D.fontmode='1';D.text((x+i.width+gap,cy),'DrSigma',font=f,fill=(246,250,248,255),anchor='lm')
a=L.split()[3];s=a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.2));o=Image.new('RGBA',L.size,(8,16,20,255));o.putalpha(s);g=Image.new('RGBA',L.size,(4,10,14,255));g.putalpha(a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.55)))
Image.alpha_composite(Image.alpha_composite(g,o),L).save('brand.png')
