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
