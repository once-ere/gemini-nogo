//! E2. The returning light pulse
//! Can a returning light pulse change color?
use std::f64::consts::PI;
const A: f64 = 3.;
const B: f64 = 4.;
// CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// Use A=3, B=4 and phi=atan(3/4). Launch at (k+1) phi/16 and receive pi conformal time
// units later.
// A ray returns to the same spatial point at a later event. The size ratio sets its
// redshift while the difference of integrated ages gives the delay.
fn echo() {
    let phi = A.atan2(B);
    // The phase shift pi reverses the sine about the mean radius 3. The two sizes must add
    // to 6.
    for k in 0..31 {
        let d = phi * (k as f64 - 15.) / 16.;
        let c = A.hypot(B);
        let (x, y) = (A + c * d.sin(), A - c * d.sin());
        row(2, k, [d, x, y, (y - x) / x, A * PI + 2. * c * d.cos()]);
    }
}
fn main() {
    echo();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_echo() {
    let c = A.hypot(B);
    assert!((c - 5.).abs() < 1e-12);
    assert!((A * PI + 2. * c - 19.42477796076938).abs() < 1e-12);
}
