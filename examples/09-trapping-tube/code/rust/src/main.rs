// Definitions and notation for example 9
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
// Labels and clock. chi measures material angle from the center. A shell has
// composition u_dust = sin(chi)^2. L_dust fixes the central length and s_dust
// sets the mass profile. Dust time t is zero when all shells are at rest. The
// model keeps only -pi L_dust < t < pi L_dust.
// Crossing. A marginal sphere has zero outward fractional area growth along
// future light rays and negative inward growth. The family of such spheres forms
// a tube. For the chosen parameters the formal crossing time is t_A = (1 + 2
// u_dust)(pi - 2 chi + sin(2 chi)).
// Causal character. X_rad is radial distance per unit angle at fixed time. X_A
// is its value at crossing. The slope t_A' is change in crossing time per unit
// angle. In units with light speed one, positive X_A^2 - (t_A')^2 means the tube
// is spacelike. Nearby points along it cannot signal each other locally.
// Physical interval. Keep the contracting part with 0 < t_A < pi in the chosen
// units. The dashed continuation lies outside the model. Bisection locates a
// boundary by repeatedly halving an interval that brackets the crossing.
// Reading the program. The argument x is chi and u is u_dust. The slope
// variable, also called dt or d, is the derivative of t_A with respect to chi.
// The value radial, X in C and a in Rust, is X_A. The last column subtracts
// the squared slope from X_A squared. The graph plots crossing time against
// angle.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E9. The moving boundary of the trapped spheres. Length unit L_dust, s_dust=2.
//! Which points lie on the physical trapping boundary?
//! Set L_dust=1 and s_dust=2. Sample material angles chi=k pi/64. Apply the open time window 0 < time <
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
// CSV order after example and k: Angle chi, Time, Slope, Radial scale, Difference.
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
