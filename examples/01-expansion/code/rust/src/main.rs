//! E1. Expansion and recollapse
//! When does the universe stop growing?
use std::f64::consts::PI;
const A: f64 = 3.;
const B: f64 = 4.;
// CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into
// 64 steps, including both limiting endpoints.
fn point(t: f64) -> (f64, f64, f64) {
    let (s, c) = t.sin_cos();
    (
        A * (1. - c) + B * s,
        A * s + B * c,
        A * (t - s) + B * (1. - c),
    )
}
// The scale factor converts conformal intervals to proper time. Its integral gives the age
// and its derivative changes sign at maximum size.
fn history() {
    let end = PI + 2. * A.atan2(B);
    // Write a = A + 5 sin(eta-phi). At the midpoint the cosine vanishes, so the derivative
    // must be zero.
    for k in 0..=64 {
        let t = end * (k as f64) / 64.;
        let (a, p, time) = point(t);
        row(
            1,
            k,
            [t, a, p, time, p * p + (a - A).powi(2) - A * A - B * B],
        );
    }
}
fn main() {
    history();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_history() {
    let (a, p, _) = point(PI / 2. + A.atan2(B));
    assert!((a - 8.).abs() < 1e-12 && p.abs() < 1e-12);
}
