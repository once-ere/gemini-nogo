//! E17. A tidal oscillator writes a signal.
//! What information remains after the wave returns?
//! Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample
//! oscillator time t=k pi/16.
//! Only one of the two equal pointer branches drives the mode. Its occupation contributes
//! with weight one half. A phase difference survives the closed orbit.
fn sample(k: usize) -> [f64; 5] {
    // The phase (t-sin(t))/4 reaches pi/2 after one cycle. Then the signal is one even
    // though the field energy is zero.
    let t = k as f64 * std::f64::consts::PI / 16.;
    let number = (1. - t.cos()) / 4.;
    let v = (-number).exp();
    [t, number, -number, v, v * ((t - t.sin()) / 4.).sin()]
}
// CSV order after example and k: Time, Occupation, Interaction, Overlap, Signal.
fn main() {
    for k in 0..33 {
        print!("17,{k}");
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
        assert!((v[1] + v[2]).abs() < 1e-14 && v[4].abs() <= v[3]);
    }
}
