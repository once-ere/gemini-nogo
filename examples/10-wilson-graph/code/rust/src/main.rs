//! E10. Wilson term on an actual radial edge. Length unit L, s=2.
fn sample(k: usize) -> [f64; 5] {
    let x = (k / 2 + 1) as f64 * std::f64::consts::PI / 64.;
    let r = (k % 2) as f64;
    let d = 8. * x - 3. * (2. * x).sin();
    [x, r, d, r.hypot(1.) / d, 2. * r / d]
}
fn main() {
    for k in 0..32 {
        print!("10,{k}");
        for x in sample(k) {
            print!(",{x:.16e}");
        }
        println!();
    }
}
#[test]
fn physical_check() {
    for k in 0..16 {
        assert_eq!(sample(2 * k)[4], 0.);
        assert!(sample(2 * k + 1)[4] > 0.);
    }
}
