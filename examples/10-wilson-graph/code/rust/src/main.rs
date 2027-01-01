//! E10. Wilson term on an actual radial edge. Length unit L, s=2.
//! Does a Wilson link preserve ordinary chirality?
//! Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and
//! odd k turns it on.
//! Integrate the radial scale along the edge. The kinetic part anticommutes with the
//! chirality matrix while the Wilson part contributes a defect of 2r/d.
fn sample(k: usize) -> [f64; 5] {
    // A matrix entry contributes its squared magnitude to the Frobenius norm. Pair the
    // same distance at r=0 and r=1 to isolate the Wilson effect.
    let x = (k / 2 + 1) as f64 * std::f64::consts::PI / 64.;
    let r = (k % 2) as f64;
    let d = 8. * x - 3. * (2. * x).sin();
    [x, r, d, r.hypot(1.) / d, 2. * r / d]
}
// CSV order after example and k: Angle x, Coefficient r, Distance d, Link norm, Chiral
// defect.
fn main() {
    for k in 0..32 {
        print!("10,{k}");
        for x in sample(k) {
            print!(",{x:.16e}");
        }
        println!();
    }
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn physical_check() {
    for k in 0..16 {
        assert_eq!(sample(2 * k)[4], 0.);
        assert!(sample(2 * k + 1)[4] > 0.);
    }
}
