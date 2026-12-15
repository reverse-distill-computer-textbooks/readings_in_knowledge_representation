//! An explicit frame convention for three Boolean workshop fluents.
fn successor(state: u8, add: u8, remove: u8) -> Option<u8> {
    if add & remove != 0 { return None; }
    Some((state & !remove) | add)
}

fn main() {
    println!("{:03b}", successor(5, 2, 1).expect("disjoint effects"));
}

#[test]
fn all_transitions() {
    let mut count = 0;
    for state in 0..8 { for add in 0..8 { for remove in 0..8 {
        let mut want = 0;
        let mut valid = true;
        for bit in [1,2,4] {
            match (add & bit != 0, remove & bit != 0) {
                (true,true) => valid = false,
                (true,false) => want += bit,
                (false,false) if state & bit != 0 => want += bit,
                _ => (),
            }
        }
        assert_eq!(successor(state,add,remove), valid.then_some(want));
        if valid { count += 1; }
    }}}
    assert_eq!(count,216);
}
