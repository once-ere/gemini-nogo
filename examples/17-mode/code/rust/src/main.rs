// Definitions and notation for example 17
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
// Mode and vacuum. A mode is one independent wave pattern, modeled as an
// oscillator. Its vacuum is the lowest energy state with zero excitations.
// Occupation is the mean excitation count. One energy unit equals the energy of
// one excitation. t_mode is physical time times the mode's angular frequency.
// Source and pointer. The source is the system being measured. The pointer
// stores the response. Each has two states. Pauli matrices X, Y and Z measure
// signs along three axes. X swaps the states, Z changes the second sign, and Y
// swaps the two amplitudes and multiplies the new first by -i and second by i,
// where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.
// Displacement. A branch means one source and pointer sign combination. One
// branch drives the field while the other stays in vacuum. The complex
// displacement is a coordinate of the driven wave in the plane of two oscillator
// components. Its squared magnitude gives that branch's occupation.
// Reading. The overlap is the magnitude of the inner product of the two possible
// field states. It equals one when they coincide. The signal is the mean
// negative Y reading of the pointer. A relative phase, or difference of wave
// angles, can survive a return to vacuum. Interaction energy is stored in the
// coupling between systems.
// Reading the program. The local t is t_mode. A complex a or displacement is
// the oscillator shift in the positive pointer branch. The local n or number
// is the mean occupation over both branches, half the squared magnitude of
// this shift. The interaction energy is its negative in these units.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E17. A tidal oscillator writes a signal.
//! What information remains after the wave returns?
//! Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample
//! oscillator time t_mode=k pi/16.
//! Only one of the two equal pointer branches drives the mode. Its occupation contributes
//! with weight one half. A phase difference survives the closed orbit.
fn sample(k: usize) -> [f64; 5] {
    // The phase (t_mode-sin(t_mode))/4 reaches pi/2 after one cycle. Then the signal is one even
    // though the field energy is zero.
    let t = k as f64 * std::f64::consts::PI / 16.;
    let number = (1. - t.cos()) / 4.;
    let v = (-number).exp();
    [t, number, -number, v, v * ((t - t.sin()) / 4.).sin()]
}
// CSV order after example and k: Time, Occupation, Interaction, Overlap, Signal.
fn main() {
    for k in 0..33 {
        print!("17,{k}");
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
        assert!((v[1] + v[2]).abs() < 1e-14 && v[4].abs() <= v[3]);
    }
}
