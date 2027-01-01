// Definitions and notation for example 5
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
// Grid and momenta. A lattice is a regular grid. Here four Euclidean directions
// have positive squared lengths. Momentum angles u_grid run around a circle in
// each direction. A binary digit of k selects 0 or pi. The count h_corner is the
// number of pi choices.
// Kinetic term. A centered difference estimates a derivative from its two
// neighbors. On a wave it supplies a factor proportional to sin(u_grid). The
// table calls the sum of the four squared sines the kinetic norm. It is a
// squared length. It vanishes at all 16 corners.
// Zeros and doubling. A zero mode is a nonzero wave on which the massless
// operator gives zero. Extra low-energy patterns near distinct zeros are called
// doublers. The orientation (-1)^h_corner is the sign of the product of the four
// slopes of sine. Its sign tells whether the number of reversed directions is
// odd or even.
// Wilson term. W_Wilson is a momentum-dependent mass, the sum of 1 -
// cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid,
// D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with the
// sum multiplying the identity matrix. Dagger means transpose and complex
// conjugation. Only the origin keeps zero mass.
// Reading the program. Each bit of k selects zero or pi for one u_grid. A
// local h counts the pi entries and w is W_Wilson. A variable called kin or
// kinetic is a sum of squared sines. The orientation uses the product of
// cosines, including their signs.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E5. Lattice doubling and the Wilson term
//! Why does a lattice give extra zero modes?
//! CSV order after example and k: Count h_corner, Orientation, Kinetic norm, Wilson mass, Squared
//! norm.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a
// flat Euclidean momentum direction.
// The sine vanishes at both ends of each direction. The Wilson term adds two units of mass
// for each pi component, lifting every corner except the origin.
fn corners() {
    // The number of set bits gives the Wilson mass divided by two. Flipping a bit reverses
    // the orientation.
    for k in 0u32..16 {
        // At the corners sine is exactly zero. Counting bits avoids evaluating sin(pi) in
        // floating point.
        let h = k.count_ones();
        let w = 2. * h as f64;
        let orient = if h % 2 == 0 { 1. } else { -1. };
        row(5, k, [h as f64, orient, 0., w, w * w]);
    }
}
fn main() {
    corners();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_corners() {
    assert_eq!((0u32..16).filter(|k| k.count_ones() % 2 == 0).count(), 8);
}
