//! E13. A control that violates energy conservation.
fn sample(k: usize) -> [f64; 5] {
    let t = k as f64 / 16.;
    let v = (-2. * t).exp();
    let weights = [(1. + v) / 2., (1. - v) / 2.];
    let energy = 2.25 * weights[0] + 1.75 * weights[1];
    [t, 2., energy, -v / 2., 2.25 - energy]
}
fn main() {
    for k in 0..25 {
        print!("13,{k}");
        for v in sample(k) {
            print!(",{v:.16e}");
        }
        println!();
    }
}
#[test]
fn invariant() {
    for i in 0..25 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!((v[4] + v[2] - 2.25).abs() < 1e-14 && v[3] < 0.);
    }
}
