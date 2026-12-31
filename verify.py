"""Python 3. Enumerate feasible joint counts using exact integer arithmetic."""
def pct(k,n):
    return (200*k+n)//(2*n)  # nearest percent, ties up

def counts(p,n=72):
    return [k for k in range(n+1) if pct(k,n)==p]

b, = counts(82)
c, = counts(83)
j, = counts(61)
assert (b,c,j)==(59,60,44)
valid = [k for k in range(73) if min(k,b-k,c-k,72-b-c+k)>=0]
assert valid==list(range(47,60))
print("Common sample: B, C, BC implied:", b,c,j, "feasible BC:", valid)
# Every non-modal response in the overlap consumes one of 13 or 12.
possible=[]
for m in range(1,73):
    for both in counts(61,m):
        for bd in range(m-both+1):
            for ac in range(m-both-bd+1):
                ad=m-both-bd-ac
                b_only=b-both-bd  # B among respondents answering only Q1
                c_only=c-both-ac
                if 0<=b_only<=72-m and 0<=c_only<=72-m:
                    possible.append((m,both,bd,ac,ad,b_only,c_only))
best=max(possible)
assert best==(64,39,12,13,0,8,8)
print("Maximum overlap (m, BC, BD, AC, AD, B only, C only):",best)
