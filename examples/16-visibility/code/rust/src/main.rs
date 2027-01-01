// Definitions and notation for example 16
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
// Scale and time. a is size relative to the start. z_inv = 1/a is the inverse
// scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a
// physical field whose value labels time. Its reading changes more slowly per
// unit proper time as the universe expands.
// Expansion law. s_clock controls the clock energy, r_rad gives radiation
// strength and alpha_trace weights the quantum correction to the stress tensor
// trace. The dimensionless expansion rate h_rate is the smaller positive
// solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.
// Elapsed clock reading. u_clock is the integral of s_clock/(a^4 h_rate) from
// size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from
// the final inverse scale to one. For positive radiation the latter integrand
// tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can
// stay finite.
// Visibility. V = exp(-gamma_loss u_clock) is the remaining fraction of
// interference contrast. gamma_loss is the rate of phase loss. The three columns
// use different radiation strengths. Infinite proper time is represented only by
// a limiting row.
// Reading the program. The input z is z_inv and r is r_rad. The integration
// variable is inverse scale. In C, x and w store the numerical integration
// nodes and weights. A result called t or time is u_clock for r_rad = 0.64. It
// is a scalar reading, distinct from proper time.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E16. Residual visibility at late times.
//! How much interference survives unlimited expansion?
//! Step through inverse scale z_inv=1-k/32 with clock parameter 0.6. Repeat the integral for
//! radiation strengths 0.16, 0.64 and 2.56.
//! Integrate from z_inv to one so the infinite future becomes a regular endpoint at zero.
//! Exponentiating minus twice the clock interval gives the remaining contrast.
fn sample(k: usize) -> [f64; 5] {
    // Factoring out the fourth power of inverse scale prevents a spurious zero divided by
    // zero in the late-time integrand.
    let z = 1. - k as f64 / 32.;
    let clock = |r: f64| {
        let f = |u: f64| {
            let scale = r + 0.36 * u * u;
            let alpha = 11. / (48000. * std::f64::consts::PI.powi(2));
            0.6 * ((1. + (1. - 4. * alpha * u.powi(4) * scale).sqrt()) / (2. * scale)).sqrt()
        };
        // Each Simpson panel uses two endpoints and a midpoint. Doubling n halves the
        // panel width.
        let n = 512;
        let h = (1. - z) / n as f64;
        (0..n)
            .map(|i| {
                let l = z + i as f64 * h;
                h * (f(l) + 4. * f(l + h / 2.) + f(l + h)) / 6.
            })
            .sum::<f64>()
    };
    let t = clock(0.64);
    [
        z,
        t,
        (-2. * clock(0.16)).exp(),
        (-2. * t).exp(),
        (-2. * clock(2.56)).exp(),
    ]
}
// CSV order after example and k: Inverse scale, Clock interval, Low radiation, Central
// case, High radiation.
fn main() {
    for k in 0..33 {
        print!("16,{k}");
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
        assert!(v[2] <= v[3] && v[3] <= v[4] && v[3] >= 0.25);
    }
}
