"""Three Boolean workshop fluents: light, fan, and display.
An action explicitly names which fluents it makes true or false.
Each other fluent persists; effects must not overlap.
"""
import sys

def successor(state, add, remove):
    if add & remove:
        raise ValueError("contradictory effects")
    return (state & ~remove) | add

def test():
    count = 0
    for state in range(8):
        for add in range(8):
            for remove in range(8):
                if add & remove:
                    try:
                        successor(state, add, remove)
                    except ValueError:
                        continue
                    raise AssertionError("accepted overlapping effects")
                want = 0
                for bit in (1,2,4):
                    if (bool(add & bit) if (add | remove) & bit else bool(state & bit)):
                        want += bit
                assert successor(state, add, remove) == want
                count += 1
    assert count == 216
    print("216 transitions passed; 296 contradictory actions rejected")

if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    else:
        print(f"{successor(5, 2, 1):03b}")
