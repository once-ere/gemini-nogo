//! E2. The returning light pulse
use std::f64::consts::PI;
const A: f64 = 3.;
const B: f64 = 4.;
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
fn echo() {
    let phi = A.atan2(B);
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
#[test]
fn check_echo() {
    let c = A.hypot(B);
    assert!((c - 5.).abs() < 1e-12);
    assert!((A * PI + 2. * c - 19.42477796076938).abs() < 1e-12);
}
