from itertools import product
from math import factorial

def pairings(indices):
    if not indices:
        yield ()
        return
    x=indices[0]
    for i,y in enumerate(indices[1:],1):
        for rest in pairings(indices[1:i]+indices[i+1:]):
            yield ((x,y),)+rest

def good(bits,M):
    return all(bits[a]!=bits[b] for a,b in M)

for m in range(1,6):
    matches=list(pairings(tuple(range(2*m))))
    colors=[(0,)+x for x in product((0,1),repeat=2*m-1)]
    refs=[x for x in colors if good(x,matches[0])]
    assert len(refs)==2**(m-1)
    assert all(any(good(x,M) for x in refs) for M in matches)
    assert all(sum(good(x,M) for M in matches)==factorial(m) for x in refs)
    if m==2:
        assert sum(all(good(x,M) for M in matches[:2]) for x in colors)==1
        assert not any(all(good(x,M) for M in matches) for x in colors)
print('cover verified through ten bonds')
