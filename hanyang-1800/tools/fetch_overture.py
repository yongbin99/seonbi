import sys,pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.parquet as pq,pyarrow.fs as fs,os,time
R='2026-12-16.0'
px=os.environ['HTTPS_PROXY']
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=px,tls_ca_file_path='/root/.ccr/ca-bundle.crt') if 'tls_ca_file_path' in fs.S3FileSystem.__init__.__doc__ or True else None
T={'infrastructure':'base','water':'base','land':'base','land_use':'base','segment':'transportation','place':'places','building':'buildings'}
t=sys.argv[1];b=[float(x) for x in sys.argv[2].split(',')]
d=ds.dataset(f'overturemaps-us-west-2/release/{R}/theme={T[t]}/type={t}/',filesystem=s3,format='parquet')
f=(pc.field('bbox','xmin')<b[2])&(pc.field('bbox','xmax')>b[0])&(pc.field('bbox','ymin')<b[3])&(pc.field('bbox','ymax')>b[1])
t0=time.time();tb=d.to_table(filter=f);pq.write_table(tb,f'raw/{t}.parquet');print(t,tb.num_rows,time.time()-t0)
