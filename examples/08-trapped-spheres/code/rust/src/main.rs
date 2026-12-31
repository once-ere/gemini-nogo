//! E8. Both light fronts on a sphere. Length unit L, s=2.
fn sample(k: usize) -> [f64; 5] {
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
fn main() {
    for k in 0..27 {
        print!("8,{k}");
        for x in sample(k) {
            print!(",{x:.16e}");
        }
        println!();
    }
}
#[test]
fn physical_check() {
    assert!(sample(23)[3].abs() < 1e-14);
    assert!(sample(24)[3] < 0.);
    assert!(sample(13)[4] < 0.);
}
