// Definitions and notation for example 20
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
// Matter and field. The excited matter state lies 1.2 energy units above its
// ground state. A quantum is one excitation of the wave oscillator. Vacuum means
// zero quanta. t_mode measures time in inverse angular frequency units. A
// transition exchanges energy between matter, field and coupling.
// Interaction. X swaps the two matter levels. b lowers oscillator occupation,
// and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links
// neighboring occupation numbers with opposite matter states. The interaction
// column is its mean energy.
// Truncation. Parity here fixes the matter level from whether occupation is even
// or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a
// matrix means finding independent patterns with definite energy. Repeating with
// 40 states checks sensitivity to the cutoff.
// Rotating-wave approximation. Keep only transitions that conserve the number of
// matter plus field excitations. Starting excited in vacuum leaves two states.
// The full model also allows both systems to gain or lose a quantum together.
// The ground-state probability times 1.2 must equal field plus interaction
// energy for this initial state.
// Reading the program. The input t is t_mode. The position in the state vector
// counts oscillator quanta from zero. Odd occupation selects the matter ground
// state, so its probability pg or ground sums those weights. In MATLAB mix is
// the interaction matrix and H includes both free energies.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E20. A noncommuting matter interaction.
//! Where does the energy released by the source go?
const N: usize = 32;
// Complex vector stored as pairs. Evaluate the Taylor polynomial by Horner's rule.
// Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time
// to k/4. Keep field occupations 0 through 31.
fn step(state: &mut [[f64; 2]; N]) {
    // The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of each
    // link in the expectation of the interaction.
    let init = *state;
    for j in (1..=26).rev() {
        let old = *state;
        for i in 0..N {
            for part in 0..2 {
                // Multiplication by -i maps (real, imaginary) to (imaginary, -real). Read
                // the old vector until the whole update is complete.
                let other = 1 - part;
                let mut v = (i as f64 + if i % 2 == 0 { 1.2 } else { 0. }) * old[i][other];
                if i > 0 {
                    v += 0.2 * (i as f64).sqrt() * old[i - 1][other];
                }
                if i + 1 < N {
                    v += 0.2 * ((i + 1) as f64).sqrt() * old[i + 1][other];
                }
                state[i][part] =
                    init[i][part] + (if part == 0 { v } else { -v }) / (32. * j as f64);
            }
        }
    }
}
// A transition flips the matter state and changes occupation by one. Odd occupations carry
// ground-state probability. Adjacent amplitudes determine interaction energy.
fn sample(k: usize) -> [f64; 5] {
    let t = k as f64 / 4.;
    let mut state = [[0.; 2]; N];
    state[0][0] = 1.;
    for _ in 0..(k * 8) {
        step(&mut state);
    }
    let mut pg = 0.;
    let mut number = 0.;
    let mut interaction = 0.;
    for i in 0..N {
        let a = state[i];
        let prob = a[0] * a[0] + a[1] * a[1];
        if i % 2 == 1 {
            pg += prob;
        }
        number += i as f64 * prob;
        if i > 0 {
            let b = state[i - 1];
            interaction += 0.4 * (i as f64).sqrt() * (a[0] * b[0] + a[1] * b[1]);
        }
    }
    [
        t,
        pg,
        0.8 * (0.05_f64.sqrt() * t).sin().powi(2),
        number,
        interaction,
    ]
}
// CSV order after example and k: Time, Ground chance, Two-state result, Field energy,
// Interaction.
fn main() {
    for k in 0..25 {
        print!("20,{k}");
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
    for i in 0..25 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!((v[3] + v[4] - 1.2 * v[1]).abs() < 1e-12);
    }
}
