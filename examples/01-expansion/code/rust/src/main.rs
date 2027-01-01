// Definitions and notation for example 1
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
// Dust and radiation. Dust means freely falling matter with negligible pressure.
// Radiation has pressure equal to one third of its energy density. A_dust and
// B_rad are positive lengths fixed by the conserved amount of dust and
// radiation. B_rad squared is proportional to radiation density times the fourth
// power of size.
// Clocks and size. a is the scale factor, the length of one unit on the spatial
// map. A comoving observer stays at fixed map coordinates. Proper time t is that
// observer's clock reading. Conformal time eta obeys dt = a d(eta) when light
// speed is one. A prime on a means derivative with respect to eta.
// Expansion and recollapse. a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive
// slope means growth. The slope changes from positive to negative at maximum
// size. atan is inverse tangent on the interval from minus pi/2 to pi/2.
// Friedmann constraint. The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The
// gravity equation sets it to zero. A small computed value measures rounding
// error. The two a = 0 rows are limiting values, outside the spacetime.
// Reading the program. A or aa is A_dust and B or bb is B_rad. The angle phi
// is atan(A_dust/B_rad). The argument of size or radius is conformal time eta
// even when called t. The age function gives proper time. The slope p is the
// derivative of a with respect to eta.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E1. Expansion and recollapse
//! When does the universe stop growing?
use std::f64::consts::PI;
const A: f64 = 3.;
const B: f64 = 4.;
// CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// A_dust=3 and B_rad=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into
// 64 steps, including both limiting endpoints.
fn point(t: f64) -> (f64, f64, f64) {
    let (s, c) = t.sin_cos();
    (
        A * (1. - c) + B * s,
        A * s + B * c,
        A * (t - s) + B * (1. - c),
    )
}
// The scale factor converts conformal intervals to proper time. Its integral gives the age
// and its derivative changes sign at maximum size.
fn history() {
    let end = PI + 2. * A.atan2(B);
    // Write a = A_dust + 5 sin(eta-atan(3/4)). At the midpoint the cosine vanishes, so the derivative
    // must be zero.
    for k in 0..=64 {
        let t = end * (k as f64) / 64.;
        let (a, p, time) = point(t);
        row(
            1,
            k,
            [t, a, p, time, p * p + (a - A).powi(2) - A * A - B * B],
        );
    }
}
fn main() {
    history();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_history() {
    let (a, p, _) = point(PI / 2. + A.atan2(B));
    assert!((a - 8.).abs() < 1e-12 && p.abs() < 1e-12);
}
