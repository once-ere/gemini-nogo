// Definitions and notation for example 8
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
// Shell clock. Dust is freely falling pressureless matter. Its composition
// fraction u_dust = sin(chi)^2 labels a shell at angle chi. L_dust sets the
// length unit and s_dust sets the profile. S = L_dust (1 + s_dust u_dust). asin
// gives the principal inverse sine.
// Areal radius. eta_shell is the phase relative to maximum size. Dust clock time
// is t = S (eta_shell + sin(eta_shell)). A sphere of area 4 pi R^2 has R = S
// sin(chi) (1 + cos(eta_shell)). The shell speed is dR/dt = -sin(chi)
// tan(eta_shell/2).
// Null expansions. Null means moving at light speed. Each expansion is
// fractional area change per unit advance of a light front, normalized to unit
// dust time at emission. theta_plus and theta_minus equal 2 (dR/dt plus or minus
// cos(chi))/R. Plus goes away from the center, minus toward it.
// Trapped or marginal. A future trapped sphere has both expansions negative. If
// the outward one is zero and the inward one negative, the sphere is marginal.
// Tiny computed values near zero require a mathematical sign check. This local
// test alone does not locate a global event horizon.
// Reading the program. The local angle eta, e or x is eta_shell. Its sine
// divided by one plus its cosine equals tan(eta_shell/2). The velocity v or
// vel is dR/dt. Add 0.2 to this velocity for the outward front and subtract it
// for the inward front before multiplying by 2/R.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E8. Both light fronts on a sphere. Length unit L_dust, s_dust=2.
//! When are both future light fronts shrinking?
//! On the shell u_dust=0.96, use L_dust=1 and s_dust=2. The phase is (k-13) asin(0.2)/5, centered on the
//! moment of rest.
//! The null expansions compare the shell speed with opposite light directions. Classify a
//! future trapped sphere only when both rates are negative.
fn sample(k: usize) -> [f64; 5] {
    // The term 0.2 is sqrt(1-u_dust). It enters the two expansions with opposite signs. At k=23
    // it cancels the inward motion.
    let phi = 2. * (1_f64 / 5.).asin();
    let e = (k as f64 - 13.) * phi / 10.;
    let a = (24_f64 / 25.).sqrt();
    let radius = 2.92 * a * (1. + e.cos());
    let v = -a * (e / 2.).tan();
    [
        e,
        2.92 * (e + e.sin()),
        radius,
        2. * (v + 0.2) / radius,
        2. * (v - 0.2) / radius,
    ]
}
// CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate.
fn main() {
    for k in 0..27 {
        print!("8,{k}");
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
    assert!(sample(23)[3].abs() < 1e-14);
    assert!(sample(24)[3] < 0.);
    assert!(sample(13)[4] < 0.);
}
