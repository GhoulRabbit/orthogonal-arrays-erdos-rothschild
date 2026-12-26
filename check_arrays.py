"""Optional arithmetic checks for the array and packing theorems.
Python >= 3.9. The proofs do not depend on this script.
"""
from fractions import Fraction as F
from functools import cache
from itertools import combinations,permutations,product
from math import comb,factorial,prod

def strength(s):
    # b_i and B_i are represented by their exponentials.
    e=[F(1)]+[prod(F(s,s-j)**((-1)**(i-j)*comb(i,j)) for j in range(i+1)) for i in range(1,s)]
    assert all(x>1 for x in e[1:])
    h=F(1)
    for d in range(1,s):
        assert h!=s
        if h*e[d]**comb(s,d)>s: break
        h*=e[d]**comb(s,d)
    assert 1<F(s,h)<e[d]**comb(s,d)
    return d

def latin():
    letters=range(4)
    opts=[tuple(letters)]
    normalized=[]
    def visit():
        if len(opts)==4:
            normalized.append(sum(opts,()))
            return
        for r in permutations(letters):
            if all(x[i]!=r[i] for x in opts for i in letters):
                opts.append(r)
                visit()
                opts.pop()
    visit()
    x=tuple(i//4 for i in range(16))
    y=tuple(i%4 for i in range(16))
    ortho=lambda a,b:len(set(zip(a,b)))==16
    pairs=[(z,w) for z,w in permutations(normalized,2) if ortho(z,w)]
    triples=[(z,w,h) for z,w in pairs for h in normalized if ortho(z,h) and ortho(w,h)]
    assert len(normalized)==24 and len(pairs)==len(triples)==12
    assert all(sum(zz==z and ww==w for zz,ww,_ in triples)==1 for z,w in pairs)
    r=factorial(16)//factorial(4)**2*len(pairs)
    assert r==factorial(16)//48
    return [(x,y,z,w,t) for z,w,t in triples]

def pack(lines):
    # For each normalized array and free-color set, test all link assignments.
    base=3**12*4**3
    one=F(2**11,3**6)
    two=F(2**13,3**6)
    three=F(2**18,3**8)
    four=F(2**26,3**12)
    best=[0,one,two,three,four]
    assert four==two*two and four>one*three and two>one*one
    for size in range(1,5):
        for cols in combinations(range(4),4-size):
            outcomes=[]
            for choices in product(range(4),repeat=4-size):
                lists=[4-sum(lines[c][i]==v for c,v in zip(cols,choices)) for i in range(16)]
                outcomes.append((F(prod(lists),base),min(lists)))
            assert max(val for val,_ in outcomes)==best[size]
            assert min(m for val,m in outcomes if val==best[size])>=2

@cache
def moments(z):
    # Sum the first and second moments over all partitions without using
    # one- and two-pair event probabilities.
    if not z: return (1,0,0)
    n=b=b2=0
    for ind in combinations(range(1,len(z)),3):
        s=(z[0]+sum(z[i] for i in ind))**2
        c,m,m2=moments(tuple(z[i] for i in range(1,len(z)) if i not in ind))
        n+=c
        b+=m+c*s
        b2+=m2+2*m*s+c*s*s
    return n,b,b2

def pack_five(lines):
    # Products give exp(16*(h_u-Q)) exactly.
    one,two,three,four,five=(
        F(3**comb(p,2)*4**(4*p-2*comb(p,2))*5**(16-4*p+comb(p,2)),4**15)
        for p in (4,3,2,1,0)
    )
    assert two*three > max(five,two*two*one,two*one**3,one**5,four*one,three*one**2)
    for size,upper in enumerate((one,two,three,four,five),1):
        for cols in combinations(range(5),5-size):
            out=[]
            for choices in product(range(4),repeat=5-size):
                lists=[5-sum(lines[c][i]==v for c,v in zip(cols,choices)) for i in range(16)]
                out.append(F(prod(lists),4**15))
            assert max(out)<=upper
            if size in (2,3):
                assert out.count(upper)==(48 if size==2 else 16)

def main():
    ds=[strength(s) for s in range(4,11)]
    assert ds[:7]==[2,2,3,3,4,4,4]
    print("d for s=4,...,10:",ds)
    arrays=latin()
    for lines in arrays:
        pack(lines)
        pack_five(lines)
    print("12 ordered pairs and 12 ordered triples of orthogonal normalized Latin squares.")
    print("Every free-color subset tested on all 12 arrays. Four- and five-color packing gains verified.")
    for z in [(-1,)*8+(1,)*8,(-15,)+(1,)*15,(-4,-3,-2,-1)+(0,)*8+(1,2,3,4)]:
        assert len(z)==16 and sum(z)==0
        s=sum(x*x for x in z)
        n,m,t=moments(z)
        assert n==factorial(16)//factorial(4)**5
        assert F(m,n)==F(4,5)*s
        assert F(t,n)==F(92,91)*s*s-F(192,455)*sum(x**4 for x in z)
        print("partition count, S, E[B], E[B^2]:",n,s,F(m,n),F(t,n))

if __name__=="__main__":main()

