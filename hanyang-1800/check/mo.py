import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
import sys
from PIL import Image
d=WORK+'/';im=[Image.open(d+k+'.png').convert('RGB') for k in sys.argv[2:]];c=int(sys.argv[1]);w,h=im[0].size
o=Image.new('RGB',(c*w,h*((len(im)+c-1)//c)));[o.paste(m,((i%c)*w,(i//c)*h)) for i,m in enumerate(im)];o.save(d+'m.png')
