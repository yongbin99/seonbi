import pyarrow.parquet as pq,shapely,collections
def L(t): 
    tb=pq.read_table(f'raw/{t}.parquet').to_pylist()
    for r in tb: r['g']=shapely.from_wkb(r['geometry']); r['n']=(r.get('names') or {}).get('primary')
    return tb
if __name__=='__main__':
    for t in ['infrastructure','water','land','land_use']:
        a=L(t);print(t,collections.Counter((r['subtype'],r['class']) for r in a).most_common(45))
    for r in L('infrastructure'):
        if 'wall' in str(r['class']): print(r['class'],r['n'],r['g'].geom_type,r['g'].length,r['g'].centroid.coords[0]) if r['class']=='city_wall' else 0
    for r in L('water'):
        if r['n'] : print(r['subtype'],r['class'],r['n'],round(r['g'].centroid.x,4),round(r['g'].centroid.y,4),r['g'].geom_type,round(r['g'].length,4))
