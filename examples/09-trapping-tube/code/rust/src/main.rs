//! E9. The moving boundary of the trapped spheres. Length unit L, s=2.
fn sample(k: usize) -> [f64; 5] {
    let x = k as f64 * std::f64::consts::PI / 64.;
    let u = x.sin().powi(2);
    let h = std::f64::consts::PI - 2. * x + (2. * x).sin();
    let s = 1. + 2. * u;
    let d = 2. * (2. * x).sin() * h - 4. * s * u;
    let a = 2. * u * (1. + 6. * u) + 2. * (2. * x).sin() * h;
    [x, s * h, d, a, a * a - d * d]
}
fn main() {
    for k in 0..33 {
        print!("9,{k}");
        for x in sample(k) {
            print!(",{x:.16e}");
        }
        println!();
    }
}
#[test]
fn physical_check() {
    assert!((sample(32)[4] - 52.).abs() < 1e-12);
    assert!(sample(31)[2] < 0.);
}
