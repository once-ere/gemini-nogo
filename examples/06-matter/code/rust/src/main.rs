// Definitions and notation for example 6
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
// Material labels. Dust means freely falling matter with negligible pressure. A
// shell collects particles with the same composition. The blue fraction u_dust
// is the share carrying one of two conserved tags. The angle chi runs from the
// center to the equator, with u_dust = sin(chi)^2.
// Mass and distance. Use light speed one. G is Newton's gravitational constant.
// L_dust is the central length and s_dust controls the density profile. S =
// L_dust (1 + s_dust u_dust). w_dust is G times the rest mass per unit chi. It
// equals L_dust u_dust (3 + 5 s_dust u_dust).
// Enclosed mass. m_enc is gravitational mass expressed as a length. Integrate
// w_dust cos(chi) over chi from the center to obtain S sin(chi)^3. The cosine
// distinguishes this mass from the sum of rest masses.
// Geometry at rest. A sphere of areal radius R has area 4 pi R^2. At maximum
// size R_0 = 2 S sin(chi). X_rad times a small change in chi gives proper radial
// distance. X_rad = 2 L_dust (1 + 3 s_dust u_dust) there, including its
// continuous limit at the equator.
// Reading the program. The input u is u_dust. The expression 1 + 2 u is S,
// stored as scale, s, a or b. The variable mass or m is m_enc. The third
// numerical result is this enclosed mass. The fourth is R_0, twice S times the
// square root of u.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E6. Reconstruction from tagged dust. Length unit L_dust, s_dust=2.
//! Can matter labels determine distances in this model?
//! Sample the blue fraction u_dust=k/16. Use central length L_dust=1 and profile parameter s_dust=2 on the
//! slice of maximum size.
//! The tag count fixes the mass profile. The radial scale measures distance per angular
//! step and stays finite even where the areal radius stops increasing.
fn sample(k: usize) -> [f64; 5] {
    // Integrating (3+10u_dust) sqrt(u_dust)/2 from the center yields (1+2u_dust) u_dust^(3/2). Use the regular
    // radial scale at u_dust=1.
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
// CSV order after example and k: Fraction u_dust, Count w_dust, Mass m_enc, Radius, Radial scale.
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
