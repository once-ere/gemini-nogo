//! E7. Attraction and radial stretching. Length unit L, s=2.
fn sample(k: usize) -> [f64; 5] {
    let u = k as f64 / 16.;
    let a = 1. + 2. * u;
    let t = -1. / (8. * a.powi(2));
    let density = -t * (3. + 10. * u) / (1. + 6. * u);
    [
        u,
        t,
        -2. * t - density,
        density,
        48. * (t + density / 3.).powi(2),
    ]
}
fn main() {
    for k in 0..17 {
        print!("7,{k}");
        for x in sample(k) {
            print!(",{x:.16e}");
        }
        println!();
    }
}
#[test]
fn physical_check() {
    for i in 0..17 {
        let [_, a, b, d, _] = sample(i);
        assert!((2. * a + b + d).abs() < 1e-13);
    }
    assert!(sample(16)[2] > 0.);
}
