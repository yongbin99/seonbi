import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# pack.py names... : jongno/data/NAME*.txt (gzip in base64) -> NAME.png: the bytes packed with LZMA, carried as grey pixels of a valid PNG. js/lzma.js unpacks them.
# pack.py -r names... : packs an existing NAME*.png again. The fingerprint of the unpacked bytes is kept in check/data_sha256.json
import sys,glob,re,base64,gzip,zlib,struct,lzma,hashlib,json,fcntl
D=ROOT+'/jongno/data/';W=16384
def png(raw):
    z=lzma.compress(raw,lzma.FORMAT_ALONE,filters=[dict(id=lzma.FILTER_LZMA1,preset=9|lzma.PRESET_EXTREME,dict_size=1<<27,lc=3,lp=0,pb=2)])[13:]
    n=len(z);h=-(-n//W);b=z+b'\0'*(h*W-n);C=zlib.compressobj(0);o=b''.join([C.compress(b'\0'+b[i*W:i*W+W]) for i in range(h)]+[C.flush()]);ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    return b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',W,h,8,0,0,0,0))+ch(b'leNg',struct.pack('>I',n))+ch(b'lzMa',struct.pack('>I',len(raw)))+ch(b'IDAT',o)+ch(b'IEND',b'')
def unpng(b):
    i=8;d=b'';N=R=0
    while i<len(b):
        l,=struct.unpack('>I',b[i:i+4]);t=b[i+4:i+8];v=b[i+8:i+8+l];i+=12+l
        if t==b'IHDR':w,=struct.unpack('>I',v[:4])
        if t==b'leNg':N,=struct.unpack('>I',v)
        if t==b'lzMa':R,=struct.unpack('>I',v)
        if t==b'IDAT':d+=v
    r=zlib.decompress(d);z=b''.join(r[k+1:k+1+w] for k in range(0,len(r),w+1))[:N]
    return lzma.decompress(b'\x5d'+struct.pack('<I',1<<27)+struct.pack('<Q',R)+z,lzma.FORMAT_ALONE) if R else z
def files(name,ext):return sorted(f for f in glob.glob(D+name+'*'+ext) if re.fullmatch(name+r'\d?\.'+ext[1:],f[len(D):]))
def main(name,again):
    raw=b''.join(unpng(open(f,'rb').read()) for f in files(name,'.png')) if again else gzip.decompress(base64.b64decode(b''.join(open(f,'rb').read() for f in files(name,'.txt'))))
    h=hashlib.sha256(raw).hexdigest();p=png(raw);assert unpng(p)==raw
    with open(ROOT+'/check/data_sha256.json','r+') as f:
        fcntl.flock(f,fcntl.LOCK_EX);d=json.load(f)
        if again:assert d.get(name,h)==h,name+' differs from its fingerprint'
        d[name]=h;f.seek(0);f.truncate();json.dump(d,f,indent=1)
    old=files(name,'.png');open(D+name+'.png','wb').write(p);[_o.remove(f) for f in old if f!=D+name+'.png'];print(name,len(raw),'->',len(p),flush=True)
if __name__=='__main__':
    a=sys.argv[1:];again='-r' in a
    for n in a:
        if n!='-r':main(n,again)
