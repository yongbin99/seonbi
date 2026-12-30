import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# pack.py names... : jongno/data/NAME*.txt (gzip in base64) -> NAME.png: the bytes packed with LZMA, carried as grey pixels of a valid PNG. js/lzma.js unpacks them.
# pack.py -r names... : packs an existing NAME*.png again. The fingerprint of the unpacked bytes is kept in check/data_sha256.json
import fields,sys,glob,re,base64,gzip,zlib,struct,lzma,hashlib,json,fcntl
D=ROOT+'/jongno/data/';W=16384
def png(raw,side=b''): # side: values packed another way (fields.py), carried behind the rest
    mark=raw if not side else side[0]+side[1];z=lzma.compress(mark,lzma.FORMAT_ALONE,filters=[dict(id=lzma.FILTER_LZMA1,preset=9|lzma.PRESET_EXTREME,dict_size=1<<27,lc=3,lp=0,pb=2)])[13:]
    own=len(z);z+=side[2] if side else b'';n=len(z);h=-(-n//W);b=z+b'\0'*(h*W-n);C=zlib.compressobj(0);o=b''.join([C.compress(b'\0'+b[i*W:i*W+W]) for i in range(h)]+[C.flush()]);ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    return b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',W,h,8,0,0,0,0))+ch(b'leNg',struct.pack('>I',n))+ch(b'lzMa',struct.pack('>I',len(mark)))+(ch(b'fiLd',struct.pack('>II',own,len(side[0]))) if side else b'')+ch(b'IDAT',o)+ch(b'IEND',b'')
def unpng(b):
    i=8;d=b'';N=R=own=0
    while i<len(b):
        l,=struct.unpack('>I',b[i:i+4]);t=b[i+4:i+8];v=b[i+8:i+8+l];i+=12+l
        if t==b'IHDR':w,=struct.unpack('>I',v[:4])
        if t==b'leNg':N,=struct.unpack('>I',v)
        if t==b'lzMa':R,=struct.unpack('>I',v)
        if t==b'fiLd':own,ln=struct.unpack('>II',v)
        if t==b'IDAT':d+=v
    r=zlib.decompress(d);z=b''.join(r[k+1:k+1+w] for k in range(0,len(r),w+1))[:N]
    r=lzma.decompress(b'\x5d'+struct.pack('<I',1<<27)+struct.pack('<Q',R)+(z[:own] if own else z),lzma.FORMAT_ALONE) if R else z
    return fields.fill(r[:ln],r[ln:],z[own:]) if own else r
def files(name,ext):return sorted(f for f in glob.glob(D+name+'*'+ext) if re.fullmatch(name+r'\d?\.'+ext[1:],f[len(D):]))
def main(name,again):
    raw=b''.join(unpng(open(f,'rb').read()) for f in files(name,'.png')) if again else gzip.decompress(base64.b64decode(b''.join(open(f,'rb').read() for f in files(name,'.txt'))))
    if again:assert json.load(open(ROOT+'/check/data_sha256.json')).get(name)==hashlib.sha256(raw).hexdigest(),name+' differs from its fingerprint'
    if again and any(b'fiLd' in open(f,'rb').read(99) for f in files(name,'.png')):print(name,'is already packed this way');return # a second time would only add to the loss
    side=fields.split(raw);raw=side[3] if side else raw # light and movement: with loss, but far below what can be seen
    h=hashlib.sha256(raw).hexdigest();p=png(raw,side);assert unpng(p)==raw
    with open(ROOT+'/check/data_sha256.json','r+') as f:
        fcntl.flock(f,fcntl.LOCK_EX);d=json.load(f)
        d[name]=h;f.seek(0);f.truncate();json.dump(d,f,indent=1)
    old=files(name,'.png');open(D+name+'.png','wb').write(p);[_o.remove(f) for f in old if f!=D+name+'.png'];print(name,len(raw),'->',len(p),flush=True)
if __name__=='__main__':
    a=sys.argv[1:];again='-r' in a
    for n in a:
        if n!='-r':main(n,again)
