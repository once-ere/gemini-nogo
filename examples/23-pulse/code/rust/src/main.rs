//! E23. An increasingly accurate continuum detector.
//! Can slower pulses reduce both errors and radiation?
//! Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit
//! spectral strength and zero residual direct phase.
//! Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining
//! field displacement sets both the readout error and radiated energy.
fn sample(k: usize) -> [f64; 5] {
    // Writing p = T^2/(1+T^2) keeps the phase polynomial bounded. Fix the phase before
    // evaluating the error, otherwise weaker readings can look cheaper.
    let t = 0.5 + k as f64 / 4.;
    let a = t * t;
    let p = a / (1. + a);
    let c = t * (8. * p.powi(3) - 20. * p * p + 15. * p);
    let d = std::f64::consts::PI * a / (c * (1. + a).powi(3));
    [
        t,
        1. / c.sqrt(),
        d,
        -0.5 * (-4. * d).exp_m1(),
        3.75 * d * (std::f64::consts::PI / (1. + a)).sqrt(),
    ]
}
// CSV order after example and k: Width T, Amplitude, Noise d, Error chance, Energy.
fn main() {
    for k in 0..31 {
        print!("23,{k}");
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
    for i in 0..31 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[3] > 0. && v[3] < 0.5 && v[4] > 0.);
    }
}
