from PIL import Image, ImageFilter
def bl(im,b,r=14):
  b=tuple(int(v*im.width/2000) for v in b) if im.width==2880 else b
  im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(r)),b)
c=Image.open('/root/.claude/uploads/e6955bd2-e5a1-5b40-8724-f60036697d1d/bf5479f4-image.png').convert('RGB')
for y in (425,625,822,1020): bl(c,(1555,y,1740,y+32))
for y in (452,1050): bl(c,(1555,y,1800,y+34))
k=Image.open('/root/.claude/uploads/e6955bd2-e5a1-5b40-8724-f60036697d1d/10b85c6b-image.png').convert('RGB')
for y in (468,553,923): bl(k,(1165,y,1250,y+34))
r=Image.open('/root/.claude/uploads/e6955bd2-e5a1-5b40-8724-f60036697d1d/7a8faa6d-image.png').convert('RGB')
bl(r,(1275,595,1670,1160));bl(r,(1855,1100,1940,1140))
i=Image.open('/root/.claude/uploads/e6955bd2-e5a1-5b40-8724-f60036697d1d/ffb6bc7e-image.png').convert('RGB');print(c.size,i.size)
S=1.44;Q=lambda *v:tuple(int(x*S) for x in v)
n=Image.new('RGB',Q(2000,990));n.paste(i.crop(Q(0,0,2000,190)),(0,0));n.paste(i.crop(Q(0,450,2000,1250)),Q(0,190))
n.paste(i.crop(Q(0,190,345,990)),Q(0,190))
n.paste(n.crop(Q(408,945,560,978)).filter(ImageFilter.GaussianBlur(14)),Q(408,945));n.paste(n.crop(Q(790,915,870,975)).filter(ImageFilter.GaussianBlur(14)),Q(790,915))
import os
for nm,im in [('bo-carte',c),('bo-cmd',k),('bo-ctrl',r),('bo-ind',n),('bo-carte1',Image.open('c/bo.png'))]:
  im=im.convert('RGB');im.thumbnail((1200,1200),Image.LANCZOS);im.save('../site/assets/story/tara-'+nm+'.webp',quality=82)
