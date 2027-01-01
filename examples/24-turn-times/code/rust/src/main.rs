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
// Dust and labels. Dust means freely falling particles with negligible pressure. The
// composition fraction u_dust labels a layer. Its value is 1/2 at the test layer. Counted
// rest mass per angular step in gravitational units is w_dust = 3 u_dust. Set light speed
// and central length to one. Time and length then share a unit.
// Turn time. A layer turns when it stops expanding. B_turn is the signed time of the
// outermost turn relative to the center. Each layer turns at t = B_turn u_dust, where t is
// proper time from the central turn. The angle eta_shell measures progress around the
// expansion and collapse cycle. Zero is the turn.
// Measured geometry. R is the radius inferred from surface area 4 pi R^2. Its time
// derivative is positive on expansion. X_rad converts a small change in the material angle
// into a proper radial distance at a fixed time. A positive X_rad keeps neighboring layers
// ordered.
// I1 and the comparison. I1 asks whether matter alone fixes free fall under fixed laws.
// Synchronous rest means all layers turn together. Only the middle row obeys that law.
// Other rows deliberately drop it while keeping the same particle counts and binding law.
// Reading the program. The local phase is eta_shell and offset is B_turn. The
// shape factor is one plus the cosine of the phase. The speed is the time
// derivative of R. The last result, scale or radialScale, gives X_rad at fixed
// time, including the change of turn time across layers.
// CSV means comma-separated values. Each line starts with the example and row numbers,
// followed by phase, offset, radius, speed, scale.
// Differentiate the shell radius at fixed time. Neighboring layers have different turn
// times, so the derivative includes the offset term.

fn sample(k: usize) -> [f64; 5] {
    let phase = (k as f64 - 8.0) / 64.0;
    let offset = -2.0 * (phase + phase.sin());
    let shape = 1.0 + phase.cos();
    let radius = shape / 2_f64.sqrt();
    let speed = -(phase / 2.0).tan() / 2_f64.sqrt();
    let scale = shape + offset * (phase / 2.0).tan();
    [phase, offset, radius, speed, scale]
}

fn main() {
    for k in 0..=16 {
        print!("24,{k}");
        for value in sample(k) {
            print!(",{value:.16e}");
        }
        println!();
    }
}

#[test]
fn physical_check() {
    // Opposite phases exchange expansion and contraction without changing the radius.
    assert_eq!(sample(0)[2], sample(16)[2]);
    assert_eq!(sample(0)[3], -sample(16)[3]);
    assert_eq!(sample(8)[4], 2.0);
}
