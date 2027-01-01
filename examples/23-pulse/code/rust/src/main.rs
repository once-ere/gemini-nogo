// Definitions and notation for example 23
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
// Pulse and spectrum. T_pulse is the Gaussian width in inverse frequency units.
// Here t is elapsed time in the same units. The controlled force is A_pulse
// exp(-t^2/(2 T_pulse^2)). A_pulse is its peak amplitude. J_spec(omega) =
// omega^5 exp(-omega^2) weights coupling per angular frequency. The exponential
// models the finite spatial extent of the devices.
// Calibration. The source and pointer share a response profile. A two-body phase
// is a wave angle multiplying the product of their two signs. Set it to pi/4 by
// adjusting the peak, assuming no extra direct interaction. Calibration means
// choosing that peak separately for each width. The ratio p_width = T_pulse^2/(1
// + T_pulse^2) runs from zero toward one.
// Displacement and error. d_noise = pi A_pulse^2 T_pulse^2/(1 + T_pulse^2)^3
// measures how much information remains in the final field. A source eigenstate
// has a definite input sign. Its error probability is (1 - exp(-4 d_noise))/2,
// the chance of reading the other sign.
// Energy and scale. The mean radiated energy is 15 sqrt(pi) d_noise divided by 4
// sqrt(1 + T_pulse^2). sqrt is the positive square root. The vertical axis is
// logarithmic, so equal steps multiply values by the same factor. Infinite
// Gaussian tails mean the pulse never stops exactly.
// Reading the program. The variable t is the width T_pulse. The ratio p is
// p_width. The value d, called chi in C and Wolfram, is d_noise. The amplitude
// is A_pulse. When phase is computed before the amplitude, it is the phase for
// unit amplitude.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E23. An increasingly accurate continuum detector.
//! Can slower pulses reduce both errors and radiation?
//! Set width T_pulse=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit
//! spectral strength and zero residual direct phase.
//! Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining
//! field displacement sets both the readout error and radiated energy.
fn sample(k: usize) -> [f64; 5] {
    // Writing p_width = T_pulse^2/(1+T_pulse^2) keeps the phase polynomial bounded. Fix the phase before
    // evaluating the error, otherwise weaker readings can look cheaper.
    let t = 0.5 + k as f64 / 4.;
    let a = t * t;
    let p = a / (1. + a);
    let c = t * (8. * p.powi(3) - 20. * p * p + 15. * p);
    let d = std::f64::consts::PI * a / (c * (1. + a).powi(3));
    [
        t,
        1. / c.sqrt(),
        d,
        -0.5 * (-4. * d).exp_m1(),
        3.75 * d * (std::f64::consts::PI / (1. + a)).sqrt(),
    ]
}
// CSV order after example and k: Width T_pulse, Amplitude, Noise d_noise, Error chance, Energy.
fn main() {
    for k in 0..31 {
        print!("23,{k}");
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
    for i in 0..31 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[3] > 0. && v[3] < 0.5 && v[4] > 0.);
    }
}
