// Definitions and notation for example 2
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
// Spatial identification. On the unit three-sphere, opposite points q and -q
// represent the same physical place. They are two lifts, or representatives, of
// that place. Light travels half a great circle, angle pi, between them. Each
// ray returns at a later time.
// Time and size. a is the scale converting map lengths to physical lengths.
// Conformal time eta counts light travel on the unit map. Proper time t is
// wristwatch time, with dt = a d(eta). A_dust and B_rad are lengths set by
// pressureless matter and radiation. The size is A_dust (1 - cos(eta)) + B_rad
// sin(eta).
// Emission phase. phi_echo = atan(A_dust/B_rad) is the principal inverse tangent
// of the ratio. The offset d_echo equals the launch value of eta minus phi_echo.
// Add pi to launch time in conformal units to get return time.
// Redshift and delay. a_launch is the size at emission and a_return is the size
// at reception. z_red = a_return/a_launch - 1 is the fractional change in
// wavelength. Positive means stretching. The delay is the integral of a over the
// light trip in conformal time. Its value alone need not fix the redshift.
// Reading the program. The constants dustLength and radiationLength (DUST
// and RADIATION in Rust) are A_dust and B_rad. The size function takes
// conformal time. Python uses eta_e and eta_r for the two times. Rust uses
// a_launch and a_return for the sizes. Only the size ratio gives one plus
// the redshift.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E2. The returning light pulse
//! Can a returning light pulse change color?
use std::f64::consts::PI;
const DUST: f64 = 3.;
const RADIATION: f64 = 4.;
// CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// Use A_dust=3, B_rad=4 and phi_echo=atan(3/4). Launch at (k+1) phi_echo/16 and receive pi conformal time
// units later.
// A ray returns to the same spatial point at a later event. The size ratio sets its
// redshift while the difference of integrated ages gives the delay.
fn echo() {
    let phi = DUST.atan2(RADIATION);
    // The phase shift pi reverses the sine about the mean radius 3. The two sizes must add
    // to 6.
    for k in 0..31 {
        let d = phi * (k as f64 - 15.) / 16.;
        let c = DUST.hypot(RADIATION);
        let (a_launch, a_return) = (DUST + c * d.sin(), DUST - c * d.sin());
        row(
            2,
            k,
            [
                d,
                a_launch,
                a_return,
                (a_return - a_launch) / a_launch,
                DUST * PI + 2. * c * d.cos(),
            ],
        );
    }
}
fn main() {
    echo();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_echo() {
    let c = DUST.hypot(RADIATION);
    assert!((c - 5.).abs() < 1e-12);
    assert!((DUST * PI + 2. * c - 19.42477796076938).abs() < 1e-12);
}
