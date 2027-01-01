//! E4. Spinor evolution over one circuit
//! How much of the spinor moves into its second component?
use std::f64::consts::PI;
// CSV order after example and k: Energy, Real U11, Imaginary U11, Imaginary U21, Transfer.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to
// (0,+1), (0,-1), (2,+1) and (2,-1).
fn signed(n: u32, negative: bool) -> f64 {
    let size = n as f64 + 1.5;
    if (n % 2 == 1) ^ negative {
        -size
    } else {
        size
    }
}
// Evolve the first basis vector for pi conformal units. Squaring the magnitude of the
// lower amplitude gives the transfer weight.
fn transfer() {
    // The Hamiltonian squares to energy squared times identity. This gives a sine term
    // divided by energy in the off-diagonal amplitude.
    for k in 0..32 {
        let l = signed(k % 8, (k / 8) % 2 == 1);
        let m = if k < 16 { 0. } else { 2. };
        let energy = l.hypot(m);
        let (s, c) = (PI * energy).sin_cos();
        let off = -l * s / energy;
        row(4, k, [energy, c, -m * s / energy, off, off * off]);
    }
}
fn main() {
    transfer();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_transfer() {
    let l = signed(0, false);
    let e = l.hypot(2.);
    assert!(((l * (PI * e).sin() / e).powi(2) - 0.36).abs() < 1e-12);
}
