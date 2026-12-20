from PIL import Image, ImageFilter
def blur(im,box,r=7):
    reg=im.crop(box).filter(ImageFilter.GaussianBlur(r)); im.paste(reg,box)
jobs={
 'gains.png':[(62,636,365,690)],
 'recap.png':[(18,536,372,684)],
 'enl.jpg':[(36,318,452,352)],
 'rech.jpg':[(170,785,330,825)],
 'bo.jpg':[(52,708,155,738),(1312,664,1468,690),(1296,704,1446,726),(1286,615,1350,634)],
}
import os
os.makedirs('c',exist_ok=True)
for f in os.listdir('.'):
    if not f.endswith(('.png','.jpg')): continue
    im=Image.open(f).convert('RGB')
    for b in jobs.get(f,[]): blur(im,b,9)
    if im.size==(486,1080): im=im.crop((0,48,486,1050))
    im.save('c/'+f.rsplit('.',1)[0]+'.png')
