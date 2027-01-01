//! E19. Coherence can return.
//! Can an interference pattern partly return?
//! Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and
//! normalize the late contrast to one half.
//! The field spectrum fixes a time-dependent loss exponent. A negative slope of this
//! exponent lets the contrast rise even when the spectrum is positive.
fn sample(k: usize) -> [f64; 5] {
    // The fourth power comes from integrating frequency cubed with an exponential cutoff.
    // Differentiation brings in the fifth power.
    let t = k as f64 / 10.;
    let h = std::f64::consts::LN_2;
    let phi = t.atan();
    let m = (1. + t * t).sqrt().recip();
    let chi = h * (1. - m.powi(4) * (4. * phi).cos());
    [
        t,
        chi,
        (-chi).exp(),
        4. * h * m.powi(5) * (5. * phi).sin(),
        (-h * t).exp(),
    ]
}
// CSV order after example and k: Time, Exponent, Visibility, Slope, Constant rate.
fn main() {
    for k in 0..41 {
        print!("19,{k}");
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
    for i in 0..41 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[1] >= 0. && v[2] <= 1.);
    }
}
