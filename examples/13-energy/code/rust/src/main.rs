//! E13. A control that violates energy conservation.
//! Where does the energy balance fail?
//! Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and
//! mixing strengths zero and 0.25.
//! The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to
//! it, so its mean energy falls without a compensating source.
fn sample(k: usize) -> [f64; 5] {
    // With mixing, the initial energy is 2.25. The last column must grow from zero even
    // when the implementation is correct.
    let t = k as f64 / 16.;
    let v = (-2. * t).exp();
    let weights = [(1. + v) / 2., (1. - v) / 2.];
    let energy = 2.25 * weights[0] + 1.75 * weights[1];
    [t, 2., energy, -v / 2., 2.25 - energy]
}
// CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit.
fn main() {
    for k in 0..25 {
        print!("13,{k}");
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
    for i in 0..25 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!((v[4] + v[2] - 2.25).abs() < 1e-14 && v[3] < 0.);
    }
}
