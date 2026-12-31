//! E22. Short-distance sensitivity.
fn sample(k: usize) -> [f64; 5] {
    let y = k as f64 / 4.;
    let a = y * y;
    let sub = -y.atan();
    let smooth = 1. - (1. + a + a * a / 2.) * (-a).exp();
    [
        y,
        y.powi(5) / 5. - y.powi(3) / 3. + y + sub,
        sub,
        a * a / (4. * std::f64::consts::PI),
        smooth,
    ]
}
fn main() {
    for k in 0..33 {
        print!("22,{k}");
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
        assert!(v[4] >= 0. && v[4] <= 1. && v[2] <= 0.);
    }
}
