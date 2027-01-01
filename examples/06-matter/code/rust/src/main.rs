//! E6. Reconstruction from tagged dust. Length unit L, s=2.
//! Can matter labels determine distances in this model?
//! Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on the
//! slice of maximum size.
//! The tag count fixes the mass profile. The radial scale measures distance per angular
//! step and stays finite even where the areal radius stops increasing.
fn sample(k: usize) -> [f64; 5] {
    // Integrating (3+10u) sqrt(u)/2 from the center yields (1+2u) u^(3/2). Use the regular
    // radial scale at u=1.
    let u = k as f64 / 16.;
    let b = 1. + 2. * u;
    [
        u,
        u * (3. + 10. * u),
        b * u * u.sqrt(),
        2. * b * u.sqrt(),
        2. * (1. + 6. * u),
    ]
}
// CSV order after example and k: Fraction u, Count w, Mass m, Radius, Radial scale.
fn main() {
    for k in 0..17 {
        print!("6,{k}");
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
    assert_eq!(sample(0), [0., 0., 0., 0., 2.]);
    assert_eq!(sample(16), [1., 13., 3., 6., 14.]);
}
