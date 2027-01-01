//! E22. Short-distance sensitivity.
//! What changes when we include faster waves?
//! Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency one.
//! Take the long-duration limit for sudden switching.
//! The raw response includes powers five, three and one of the cutoff. Removing those terms
//! isolates a finite remainder. Loss of visibility is a separate calculation.
fn sample(k: usize) -> [f64; 5] {
    // The Gaussian exponent is the normalized lower incomplete gamma function at shape 3
    // and argument cutoff squared. It saturates at one.
    let y = k as f64 / 4.;
    let a = y * y;
    let sub = -y.atan();
    let smooth = 1. - (1. + a + a * a / 2.) * (-a).exp();
    [
        y,
        y.powi(5) / 5. - y.powi(3) / 3. + y + sub,
        sub,
        a * a / (4. * std::f64::consts::PI),
        smooth,
    ]
}
// CSV order after example and k: Cutoff, Raw response, Remainder, Sudden loss, Smooth
// loss.
fn main() {
    for k in 0..33 {
        print!("22,{k}");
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
        assert!(v[4] >= 0. && v[4] <= 1. && v[2] <= 0.);
    }
}
