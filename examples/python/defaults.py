"""A fixed taxonomy: Device > {Portable, Docked} > Hybrid.
Applicable rules are supplied as four optional booleans in that order.
Only maximal-specificity applicable rules survive; ties are not votes.
"""
import itertools
import sys

def resolve(rules):
    applicable = [i for i, v in enumerate(rules) if v is not None]
    dominates = (set(), {0}, {0}, {0, 1, 2})
    survivors = {rules[i] for i in applicable
                 if not any(i in dominates[j] for j in applicable)}
    return {(False,): "off", (True,): "on",
            (False, True): "conflict", (): "unknown"}[tuple(sorted(survivors))]

def test():
    for a,b,c,d in itertools.product((None,False,True), repeat=4):
        baseline = d
        if d is None:
            if b is not None and c is not None and b != c:
                assert resolve((a,b,c,d)) == "conflict"
                continue
            baseline = next((x for x in (b,c,a) if x is not None), None)
        assert resolve((a,b,c,d)) == {None:"unknown",True:"on",False:"off"}[baseline]
    print("81 default assignments passed")

if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    else:
        print(resolve((True,False,True,None)))
        print(resolve((True,False,True,False)))
