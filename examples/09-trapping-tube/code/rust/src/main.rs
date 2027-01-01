//! E9. The moving boundary of the trapped spheres. Length unit L, s=2.
//! Which points lie on the physical trapping boundary?
//! Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time <
//! pi before interpreting the metric.
//! Differentiate the crossing time with respect to shell angle. Compare its squared slope
//! with the squared radial scale to determine the causal character.
fn sample(k: usize) -> [f64; 5] {
    // Keep the formal crossings in the CSV so the domain cut is visible. Only k=27 through
    // 31 have 0 < time < pi away from the limiting endpoints.
    let x = k as f64 * std::f64::consts::PI / 64.;
    let u = x.sin().powi(2);
    let h = std::f64::consts::PI - 2. * x + (2. * x).sin();
    let s = 1. + 2. * u;
    let d = 2. * (2. * x).sin() * h - 4. * s * u;
    let a = 2. * u * (1. + 6. * u) + 2. * (2. * x).sin() * h;
    [x, s * h, d, a, a * a - d * d]
}
// CSV order after example and k: Angle x, Time, Slope, Radial scale, Difference.
fn main() {
    for k in 0..33 {
        print!("9,{k}");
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
    assert!((sample(32)[4] - 52.).abs() < 1e-12);
    assert!(sample(31)[2] < 0.);
}
