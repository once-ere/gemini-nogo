//! E3. Two spin structures
//! Which wave patterns survive the spatial identification?
//! CSV order after example and k: Mode n, Gluing sign, Eigenvalue, Multiplicity, Energy.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive
// gluing and the next uses negative gluing.
fn signed(n: u32, negative: bool) -> f64 {
    let size = n as f64 + 1.5;
    if (n % 2 == 1) ^ negative {
        -size
    } else {
        size
    }
}
// The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring
// that value removes the sign in the energy.
fn spectrum() {
    // The two signs have the same absolute eigenvalue n+3/2 and multiplicity (n+1)(n+2).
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
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_spectrum() {
    for n in 0..8 {
        assert_eq!(signed(n, true), -signed(n, false));
    }
}
