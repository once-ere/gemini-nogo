// Definitions and notation
// Notation and units. k counts rows from zero. An underscore attaches a subscript. The
// entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises
// to a power and sqrt takes the nonnegative square root. An equal sign states equality. A
// minus sign reverses a sign or subtracts. A unit is the reference used to measure a
// quantity.
// Angles and rates. pi is the ratio of circumference to diameter. A radian is an angle
// subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a
// unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds
// contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles
// use radians. The inverse tangent atan and inverse sine asin give the principal angles. A
// subscript plus or minus selects the named alternative.
// Dust and gravity. Dust means freely falling particles with negligible pressure. A shell
// is a spherical layer. Set light speed and central length to one. The fraction u_dust
// labels the shell and is fixed at 24/25. The nonnegative number s_dust changes the length
// profile S = 1 + s_dust u_dust.
// Attraction. The areal radius R gives surface area 4 pi R^2. K_r is radial separation
// acceleration per unit separation. The positive scale b_tide is the magnitude of the
// angular acceleration per unit separation. A positive ratio K_r / b_tide means radial
// stretching at simultaneous rest.
// Trapping. A future trapped sphere has both future light fronts losing area. At the trial
// time t_A the outward front first stops growing during collapse. R then equals twice the
// enclosed gravitational mass in length units. Time t is proper time measured from
// simultaneous rest.
// I1 and the time limit. I1 asks for trapping inside the recovered spacetime. Its central
// worldline ends at t = pi, excluded. Delta_window is pi minus t_A. Only a positive value
// admits this crossing and a later trapped interval for the chosen layer.
// Reading the program. The variable profile or riseIndex is s_dust.
// Multiplying by 24/25 gives rise, the change of S from one. The value trial
// is t_A and remaining is Delta_window. The radius is evaluated at the formal
// crossing. The tide ratio is evaluated at rest.
// CSV means comma-separated values. Each line starts with the example and row numbers,
// followed by profile, trial, remaining, radius, tide.
// Compute the formal crossing first. A nonpositive time left puts the root outside the
// common spacetime. The tide refers to the earlier instant of rest.

fn sample(k: usize) -> [f64; 5] {
    let profile = k as f64 / 4.0;
    let rise = profile * 24.0 / 25.0;
    let length = 1.0 + rise;
    let phase = 2.0 * 0.2_f64.asin();
    let trial = length * (phase + phase.sin());
    let remaining = std::f64::consts::PI - trial;
    let radius = 2.0 * length * (24.0_f64 / 25.0).powf(1.5);
    let tide = (rise - 1.0) / (1.0 + 3.0 * rise);
    [profile, trial, remaining, radius, tide]
}

fn main() {
    for k in 0..=16 {
        print!("25,{k}");
        for value in sample(k) {
            print!(",{value:.16e}");
        }
        println!();
    }
}

#[test]
fn physical_check() {
    // The crossing disappears between the last two profiles around the threshold.
    assert!(sample(12)[2] > 0.0 && sample(13)[2] < 0.0);
    assert!(sample(12)[4] > 0.0 && sample(13)[4] > 0.0);
}
