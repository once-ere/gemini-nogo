//! E11. One fermion and a phase scan.
fn sample(k: usize) -> [f64; 5] {
    let t = k as f64 / 20.;
    let v = (-2. * t).exp();
    let p = (1. + v * (std::f64::consts::TAU * t).cos()) * 0.5;
    [t, v, p, (1. + v * v) / 2., (1. - v) / 2.]
}
fn main() {
    for k in 0..41 {
        print!("11,{k}");
        for v in sample(k) {
            print!(",{v:.16e}");
        }
        println!();
    }
}
#[test]
fn invariant() {
    for i in 0..41 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!((v[3] - 1. + 2. * v[4] * (1. - v[4])).abs() < 1e-13 && v[2] <= 1. && v[2] >= 0.);
    }
}
