//! Fixed taxonomy: Device > {Portable, Docked} > Hybrid.
fn resolve(rules: [Option<bool>; 4]) -> &'static str {
    let dominated = [0, 1, 1, 7];
    let mut removed = 0;
    for (i, r) in rules.iter().enumerate() {
        if r.is_some() { removed |= dominated[i]; }
    }
    let mut surviving = 0;
    for (i, r) in rules.iter().enumerate() {
        if let Some(v) = r {
            if removed & (1 << i) == 0 { surviving |= if *v {2} else {1}; }
        }
    }
    ["unknown", "off", "on", "conflict"][surviving]
}

fn main() {
    println!("{}", resolve([Some(true),Some(false),Some(true),None]));
    println!("{}", resolve([Some(true),Some(false),Some(true),Some(false)]));
}

#[test]
fn all_assignments() {
    let values = [None,Some(false),Some(true)];
    for a in values { for b in values { for c in values { for d in values {
        let want = if d.is_none() && b.is_some() && c.is_some() && b != c {
            "conflict"
        } else {
            match d.or(b).or(c).or(a) {
                None => "unknown", Some(false) => "off", Some(true) => "on",
            }
        };
        assert_eq!(resolve([a,b,c,d]), want);
    }}}}
}
