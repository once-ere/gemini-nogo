//! E15. Einstein evolution with the trace anomaly.
//! How large is the trace anomaly correction?
//! Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4.
//! Set alpha=11/(48000 pi^2).
//! Choose the solution that approaches the classical rate when alpha tends to zero. The
//! small relative correction is easier to read in parts per million.
fn sample(k: usize) -> [f64; 5] {
    // For x = H squared, solve x = d + alpha*x*x on the branch near d. Differentiate
    // before converting the small relative shift to ppm.
    let a = 1. + k as f64 / 8.;
    let alpha = 11. / (48000. * std::f64::consts::PI.powi(2));
    let s = 0.36 / a.powi(6);
    let r = 0.64 / a.powi(4);
    let d = s + r;
    let disc = (1. - 4. * alpha * d).sqrt();
    let x = 2. * d / (1. + disc);
    // Use x-d = alpha*x^2 to avoid cancellation before the relative correction is scaled
    // by one million.
    let diff = alpha * x * x;
    [
        a,
        x.sqrt(),
        -(3. * s + 2. * r) / disc,
        d.sqrt(),
        1e6 * diff / (d + (d * x).sqrt()),
    ]
}
// CSV order after example and k: Scale a, Rate H, Derivative, Classical rate, Increase.
fn main() {
    for k in 0..33 {
        print!("15,{k}");
        for v in sample(k) {
            print!(",{v:.16e}");
        }
        println!();
    }
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn invariant() {
    for i in 0..33 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[1] > v[3] && v[2] < 0. && v[4] > 0.);
    }
}
