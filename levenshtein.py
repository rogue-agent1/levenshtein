#!/usr/bin/env python3
"""levenshtein - Edit distance calculator. Zero deps."""
import sys
def dist(a,b):
    m,n=len(a),len(b);dp=list(range(n+1))
    for i in range(1,m+1):
        prev,dp[0]=dp[0],i
        for j in range(1,n+1):
            prev,dp[j]=dp[j],min(dp[j]+1,dp[j-1]+1,prev+(0 if a[i-1]==b[j-1] else 1))
    return dp[n]
def main():
    if len(sys.argv)<3:print("Usage: levenshtein.py <s1> <s2>");sys.exit(1)
    a,b=sys.argv[1],sys.argv[2];d=dist(a,b);mx=max(len(a),len(b))
    print(f"Distance: {d}\nSimilarity: {(1-d/mx)*100:.1f}%" if mx else "Identical")
if __name__=="__main__":main()
