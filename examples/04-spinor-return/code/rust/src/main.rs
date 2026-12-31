//! E4. Spinor evolution over one circuit
use std::f64::consts::PI;
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
fn signed(n: u32, negative: bool) -> f64 {
    let size = n as f64 + 1.5;
    if (n % 2 == 1) ^ negative {
        -size
    } else {
        size
    }
}
fn transfer() {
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
#[test]
fn check_transfer() {
    let l = signed(0, false);
    let e = l.hypot(2.);
    assert!(((l * (PI * e).sin() / e).powi(2) - 0.36).abs() < 1e-12);
}
