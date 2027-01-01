//! E14. A quantum source for the expansion.
//! Which part of the distribution sources expansion?
//! Sample dimensionless momentum x=k/4. Compare two fermion populations whose temperatures
//! differ by a factor of two.
//! The energy density uses the sum of occupations weighted by momentum cubed. Coherence
//! uses their difference, so the two observables need separate columns.
fn sample(k: usize) -> [f64; 5] {
    // The cooler distribution has half the temperature. Its integrated radiation scales as
    // (1/2)^4, explaining the 1/16 normalization.
    let x = k as f64 / 4.;
    let p = 1. / (x.exp() + 1.);
    let m = 1. / ((2. * x).exp() + 1.);
    let norm = 7. * std::f64::consts::PI.powi(4) * 17. / (120. * 16.);
    [x, p, m, 0.64 * x.powi(3) * (p + m) / norm, (p - m) / 4.]
}
// CSV order after example and k: Momentum, Warmer, Cooler, Radiation, Coherence.
fn main() {
    for k in 0..49 {
        print!("14,{k}");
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
    for i in 0..49 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[1] >= v[2] && v[3] >= 0. && v[4] >= 0.);
    }
}
