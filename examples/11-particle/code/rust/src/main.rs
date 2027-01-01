// Definitions and notation for example 11
// Notation and units. k counts rows from zero. An underscore attaches a
// subscript. The entire name identifies the quantity. Neighboring factors
// multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
// root. An equal sign states equality. A minus sign reverses a sign or
// subtracts. A unit is the reference used to measure a quantity.
// Angles and rates. pi is the ratio of circumference to diameter. A radian is an
// angle subtending one radius of arc. cos and sin give horizontal and vertical
// coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
// change and an integral adds contributions over an interval. exp uses base e,
// about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
// and inverse sine asin give the principal angles. A subscript plus or minus
// selects the named alternative.
// Two alternatives. A flavor is an internal label of a particle. Call the two
// possibilities A and B. A wave packet is a localized combination of waves. The
// basis moves with the packet to remove its common free evolution.
// Scalar clock. A scalar assigns one real value to each spacetime event. Its
// change u_clock acts as elapsed time. gamma_loss is the loss rate per unit
// clock reading. Dephasing means loss of a stable relative wave angle, without
// changing the two flavor probabilities here.
// Analyzer. The analyzer compares two waves at relative angle delta_scan = 2 pi
// u_clock. A click means a positive reading. V = exp(-gamma_loss u_clock) is the
// fringe visibility, the difference between maximum and minimum click
// probabilities divided by their sum. A click has probability (1 + V
// cos(delta_scan))/2.
// State and purity. A density matrix stores probabilities on its diagonal and
// interference amplitudes elsewhere. Its eigenvalues are the probabilities in
// axes where the matrix is diagonal, here (1 + V)/2 and (1 - V)/2. Purity is
// their squared sum (1 + V^2)/2. A pure state has purity one.
// Reading the program. The local t or tau is u_clock and v is V. A variable
// named px, p or fringe is the click probability at the current angle. The
// smaller eigenvalue (1 - V)/2 is called lambda in MATLAB. It equals the
// minimum probability over all analyzer angles.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E11. One fermion and a phase scan.
//! How does lost contrast affect a detector click?
//! Scan the clock interval u_clock=k/20. The analyzer turns through angle 2 pi u_clock while the
//! initial equal flavor weights stay fixed.
//! The off-diagonal coherence is multiplied by exp(-2 u_clock). Project onto the rotating analyzer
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
