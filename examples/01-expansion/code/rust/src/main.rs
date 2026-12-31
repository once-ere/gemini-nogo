//! E1. Expansion and recollapse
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
fn point(t: f64) -> (f64, f64, f64) {
    let (s, c) = t.sin_cos();
    (
        A * (1. - c) + B * s,
        A * s + B * c,
        A * (t - s) + B * (1. - c),
    )
}
fn history() {
    let end = PI + 2. * A.atan2(B);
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
#[test]
fn check_history() {
    let (a, p, _) = point(PI / 2. + A.atan2(B));
    assert!((a - 8.).abs() < 1e-12 && p.abs() < 1e-12);
}
