//! E3. Two spin structures
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
fn signed(n: u32, negative: bool) -> f64 {
    let size = n as f64 + 1.5;
    if (n % 2 == 1) ^ negative {
        -size
    } else {
        size
    }
}
fn spectrum() {
    for k in 0..16 {
        let n = k / 2;
        let l = signed(n, k % 2 == 1);
        row(
            3,
            k,
            [
                n as f64,
                1. - 2. * ((k % 2) as f64),
                l,
                ((n + 1) * (n + 2)) as f64,
                l.hypot(2.),
            ],
        );
    }
}
fn main() {
    spectrum();
}
#[test]
fn check_spectrum() {
    for n in 0..8 {
        assert_eq!(signed(n, true), -signed(n, false));
    }
}
