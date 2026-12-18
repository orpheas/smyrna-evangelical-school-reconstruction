"""Test pairwise order of mounts against proposed folio locations without filling blanks."""
def side(f):
    return int(f[:-1])*2+(f[-1]=='v')
def assess(rows,ep):
    known=sorted((int(x['mount']),ep[x['occurrence']]['folio'],x['occurrence']) for x in rows if x['mount'] and ep[x['occurrence']]['folio'])
    inversions=[(x,y) for i,x in enumerate(known) for y in known[i+1:] if x[0]<y[0] and side(x[1])>side(y[1])]
    bounds={}
    for x in rows:
        if x['mount'] and not ep[x['occurrence']]['folio']:
            m=int(x['mount'])
            bounds[x['occurrence']]=(max((r for r in known if r[0]<m),default=None),min((r for r in known if r[0]>m),default=None))
    return inversions,bounds
if __name__=='__main__':
    from check import read,index
    ep=index(read('epigrams'),'occurrence')
    for s,rows in [('Active',read('links')),('Including withdrawn',read('links')+read('withdrawn'))]:
        inversions,bounds=assess(rows,ep)
        print(s,'reversals',inversions,'unplaced between',bounds)
