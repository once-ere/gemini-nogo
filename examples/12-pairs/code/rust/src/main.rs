//! E12. Two occupied modes and a protected coherence.
fn sample(k: usize) -> [f64; 5] {
    let t = k as f64 / 32.;
    let q = [1_f64, 0., 0., -1.];
    let damp = |i: usize, j: usize| (-2. * t * (q[i] - q[j]).powi(2)).exp();
    [
        t,
        damp(0, 3),
        damp(1, 2),
        damp(0, 1) * damp(0, 2),
        damp(0, 3) / 2.,
    ]
}
fn main() {
    for k in 0..33 {
        print!("12,{k}");
        for v in sample(k) {
            print!(",{v:.16e}");
        }
        println!();
    }
}
#[test]
fn invariant() {
    for i in 0..33 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[2] == 1. && (v[1] - v[3].powi(2)).abs() < 1e-13);
    }
}
