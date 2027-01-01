// Definitions and notation for example 21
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
// Geometry. A quadrupole describes the directional part of the second moment of
// mass after removing its direction-independent part. Parallel devices have
// aligned axes. d_sep is separation and omega is angular frequency. With light
// speed one, x_sep = omega d_sep is the phase across that separation.
// Projection. Retain the part perpendicular to the wave direction and subtract
// its average diagonal component in that plane. This is the transverse traceless
// projection. For direction cosine mu_dir relative to the separation axis its
// averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.
// Correlation. B_corr is the weighted average of cos(x_sep mu_dir), divided by
// the same integral with cosine replaced by one. The two normalized collective
// responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is 1
// - abs(B_corr), where abs means absolute value.
// Contrast. Matching means the two changes have the same sign. Opposite means
// reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and
// 2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign
// of the correlation.
// Reading the program. The local x or sep is x_sep. Integration runs over the
// direction cosine mu_dir, usually called u or mu. A local b is B_corr. The
// last result is the smaller response eigenvalue, whereas the two preceding
// results are visibilities.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E21. How separation spoils a shared phase.
//! Does separation reverse which pair is protected?
//! Use parallel quadrupoles separated along the third axis. Sample separation in phase
//! units x_sep=k pi/8 for one narrow band.
//! Average the direction-dependent cosine with the projected polarization weight. Normalize
//! the result to one at zero distance before computing the two visibilities.
fn sample(k: usize) -> [f64; 5] {
    // The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal normalizes
    // the cosine average to one at zero separation.
    let x = k as f64 * std::f64::consts::PI / 8.;
    let f = |u: f64| (1. + 6. * u * u + u.powi(4)) * (x * u).cos();
    // Local three-point Gauss rule integrated across 256 subintervals.
    let h = 1. / 512.;
    let b = (0..256)
        .map(|i| {
            let u = (2 * i + 1) as f64 * h;
            let d = h * 0.6_f64.sqrt();
            h * (5. * f(u - d) + 8. * f(u) + 5. * f(u + d)) / 9.
        })
        .sum::<f64>()
        * 5.
        / 16.;
    [
        x,
        b,
        (-2. * (1. + b)).exp2(),
        (-2. * (1. - b)).exp2(),
        1. - b.abs(),
    ]
}
// CSV order after example and k: Separation, Correlation, Matching, Opposite, Small
// eigenvalue.
fn main() {
    for k in 0..33 {
        print!("21,{k}");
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
    for i in 0..33 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[4] > -1e-13 && (v[2] * v[3] - 0.0625).abs() < 1e-13);
    }
}
