// Definitions and notation for example 3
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
// Spinor and identification. A spinor is a wave with components that transform
// together under rotations. A full rotation reverses its sign. Represent each
// place by two opposite points of a unit three-sphere. The gluing sign
// epsilon_spin tells how to identify the spinor values there in the chosen
// frame.
// Frame and sign convention. Transport a basis by left multiplication on the
// sphere viewed as the group of unit quaternions. In this frame the spatial
// Dirac operator, the first derivative operator for spinors, acts on constant
// spinors as +3/2. Its derivative matrices are i times the three Pauli spin
// matrices, with i^2 = -1.
// Modes and spectrum. n = floor(k/2) labels a wave pattern. floor rounds down.
// Even k uses epsilon_spin = +1, odd k uses -1. An eigenvalue is the factor
// multiplying a pattern under the operator. Here lambda_n = epsilon_spin (-1)^n
// (n + 3/2). Its multiplicity (n + 1)(n + 2) counts independent patterns with
// this value.
// Energy. mu_mass is mass times the scale factor. Energy in conformal units is
// the positive square root of lambda_n^2 + mu_mass^2. Dividing by the scale
// factor gives the corresponding local energy. Squaring discards the sign.
// Reading the program. A local l, ell, lam or lambda stores lambda_n. A sign
// s, eps or sgn denotes epsilon_spin. An odd row chooses its negative value.
// The constant 4 under the square root is mu_mass squared, with mu_mass equal
// to 2.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E3. Two spin structures
//! Which wave patterns survive the spatial identification?
//! CSV order after example and k: Mode n, Gluing sign, Eigenvalue, Multiplicity, Energy.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive
// gluing and the next uses negative gluing.
fn signed(n: u32, negative: bool) -> f64 {
    let size = n as f64 + 1.5;
    if (n % 2 == 1) ^ negative {
        -size
    } else {
        size
    }
}
// The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring
// that value removes the sign in the energy.
fn spectrum() {
    // The two signs have the same absolute eigenvalue n+3/2 and multiplicity (n+1)(n+2).
    for k in 0..16 {
        let n = k / 2;
        let l = signed(n, k % 2 == 1);
        row(
            3,
            k,
            [
                n as f64,
                1. - 2. * ((k % 2) as f64),
                l,
                ((n + 1) * (n + 2)) as f64,
                l.hypot(2.),
            ],
        );
    }
}
fn main() {
    spectrum();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_spectrum() {
    for n in 0..8 {
        assert_eq!(signed(n, true), -signed(n, false));
    }
}
