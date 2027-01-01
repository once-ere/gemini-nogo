//! E11. One fermion and a phase scan.
//! How does lost contrast affect a detector click?
//! Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the
//! initial equal flavor weights stay fixed.
//! The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating analyzer
//! to turn this contrast into a click probability.
fn sample(k: usize) -> [f64; 5] {
    // The density matrix has eigenvalues (1+V)/2 and (1-V)/2. Sum their squares to obtain
    // purity.
    let t = k as f64 / 20.;
    let v = (-2. * t).exp();
    let p = (1. + v * (std::f64::consts::TAU * t).cos()) * 0.5;
    [t, v, p, (1. + v * v) / 2., (1. - v) / 2.]
}
// CSV order after example and k: Interval, Visibility, Click chance, Purity, Small
// eigenvalue.
fn main() {
    for k in 0..41 {
        print!("11,{k}");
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
        assert!((v[3] - 1. + 2. * v[4] * (1. - v[4])).abs() < 1e-13 && v[2] <= 1. && v[2] >= 0.);
    }
}
