#!/usr/bin/env python3
"""Arbitrary precision arithmetic operations."""
import argparse
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd")
    for c in ["add","sub","mul","div","pow","mod","gcd","factorial"]:
        s=sub.add_parser(c)
        if c=="factorial": s.add_argument("n")
        elif c in ("pow",): s.add_argument("a"); s.add_argument("b")
        else: s.add_argument("a"); s.add_argument("b")
    a=p.parse_args()
    if a.cmd=="add": print(int(a.a)+int(a.b))
    elif a.cmd=="sub": print(int(a.a)-int(a.b))
    elif a.cmd=="mul": print(int(a.a)*int(a.b))
    elif a.cmd=="div": x,y=int(a.a),int(a.b); print(f"{x//y} remainder {x%y}")
    elif a.cmd=="pow": print(pow(int(a.a),int(a.b)))
    elif a.cmd=="mod": print(int(a.a)%int(a.b))
    elif a.cmd=="gcd":
        import math; print(math.gcd(int(a.a),int(a.b)))
    elif a.cmd=="factorial":
        n=int(a.n); r=1
        for i in range(2,n+1): r*=i
        print(r)
if __name__=="__main__": main()
