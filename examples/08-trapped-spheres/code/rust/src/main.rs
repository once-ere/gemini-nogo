//! E8. Both light fronts on a sphere. Length unit L, s=2.
//! When are both future light fronts shrinking?
//! On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the
//! moment of rest.
//! The null expansions compare the shell speed with opposite light directions. Classify a
//! future trapped sphere only when both rates are negative.
fn sample(k: usize) -> [f64; 5] {
    // The term 0.2 is sqrt(1-u). It enters the two expansions with opposite signs. At k=23
    // it cancels the inward motion.
    let phi = 2. * (1_f64 / 5.).asin();
    let e = (k as f64 - 13.) * phi / 10.;
    let a = (24_f64 / 25.).sqrt();
    let radius = 2.92 * a * (1. + e.cos());
    let v = -a * (e / 2.).tan();
    [
        e,
        2.92 * (e + e.sin()),
        radius,
        2. * (v + 0.2) / radius,
        2. * (v - 0.2) / radius,
    ]
}
// CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate.
fn main() {
    for k in 0..27 {
        print!("8,{k}");
        for x in sample(k) {
            print!(",{x:.16e}");
        }
        println!();
    }
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn physical_check() {
    assert!(sample(23)[3].abs() < 1e-14);
    assert!(sample(24)[3] < 0.);
    assert!(sample(13)[4] < 0.);
}
