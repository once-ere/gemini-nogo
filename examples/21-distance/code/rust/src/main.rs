//! E21. How separation spoils a shared phase.
fn sample(k: usize) -> [f64; 5] {
    let x = k as f64 * std::f64::consts::PI / 8.;
    let f = |u: f64| (1. + 6. * u * u + u.powi(4)) * (x * u).cos();
    // Local three-point Gauss rule integrated across 256 subintervals.
    let h = 1. / 512.;
    let b = (0..256)
        .map(|i| {
            let u = (2 * i + 1) as f64 * h;
            let d = h * 0.6_f64.sqrt();
            h * (5. * f(u - d) + 8. * f(u) + 5. * f(u + d)) / 9.
        })
        .sum::<f64>()
        * 5.
        / 16.;
    [
        x,
        b,
        (-2. * (1. + b)).exp2(),
        (-2. * (1. - b)).exp2(),
        1. - b.abs(),
    ]
}
fn main() {
    for k in 0..33 {
        print!("21,{k}");
        for v in sample(k) {
            print!(",{v:.16e}");
        }
        println!();
    }
}
#[test]
fn invariant() {
    for i in 0..33 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[4] > -1e-13 && (v[2] * v[3] - 0.0625).abs() < 1e-13);
    }
}
