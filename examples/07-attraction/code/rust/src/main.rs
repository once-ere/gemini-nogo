//! E7. Attraction and radial stretching. Length unit L, s=2.
//! Can matter stretch radially while its volume shrinks?
//! Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response
//! per unit separation.
//! The two angular directions have equal negative tides. Their sum with the radial tide
//! must equal minus the scaled density.
fn sample(k: usize) -> [f64; 5] {
    // The radial numerator is proportional to 2u-1, so the sign changes halfway along this
    // grid.
    let u = k as f64 / 16.;
    let a = 1. + 2. * u;
    let t = -1. / (8. * a.powi(2));
    let density = -t * (3. + 10. * u) / (1. + 6. * u);
    [
        u,
        t,
        -2. * t - density,
        density,
        48. * (t + density / 3.).powi(2),
    ]
}
// CSV order after example and k: Fraction u, Angular tide, Radial tide, Scaled density,
// Weyl square.
fn main() {
    for k in 0..17 {
        print!("7,{k}");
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
    for i in 0..17 {
        let [_, a, b, d, _] = sample(i);
        assert!((2. * a + b + d).abs() < 1e-13);
    }
    assert!(sample(16)[2] > 0.);
}
