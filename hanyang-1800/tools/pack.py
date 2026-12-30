# data/*.bin are not served to visitors on a public link: ship them gzipped, as base64 text. Run after plant.py, trees.py or export_people.py
import gzip,base64,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../jongno/data/')
for f in('people','plants','trees'):
    b=open(D+f+'.bin','rb').read();t=base64.b64encode(gzip.compress(b,9,mtime=0));open(D+f+'.txt','wb').write(t);print(f,len(b),len(t))
