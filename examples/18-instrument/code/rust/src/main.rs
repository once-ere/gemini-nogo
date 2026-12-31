//! E18. Reading and disturbing a source.
fn sample(k: usize) -> [f64; 5] {
    let g = k as f64 / 128.;
    let (m, c) = (std::f64::consts::TAU * g).sin_cos();
    let yes = 0.4 * (1. + m);
    let no = 0.1 * (1. - m);
    [g, m, yes + no, (yes - no) / (yes + no), 0.8 * c]
}
fn main() {
    for k in 0..33 {
        print!("18,{k}");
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
        assert!(((v[4] / 0.8).powi(2) + v[1].powi(2) - 1.).abs() < 1e-13);
    }
}
