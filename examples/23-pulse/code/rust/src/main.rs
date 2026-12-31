//! E23. An increasingly accurate continuum detector.
fn sample(k: usize) -> [f64; 5] {
    let t = 0.5 + k as f64 / 4.;
    let a = t * t;
    let p = a / (1. + a);
    let c = t * (8. * p.powi(3) - 20. * p * p + 15. * p);
    let d = std::f64::consts::PI * a / (c * (1. + a).powi(3));
    [
        t,
        1. / c.sqrt(),
        d,
        -0.5 * (-4. * d).exp_m1(),
        3.75 * d * (std::f64::consts::PI / (1. + a)).sqrt(),
    ]
}
fn main() {
    for k in 0..31 {
        print!("23,{k}");
        for v in sample(k) {
            print!(",{v:.16e}");
        }
        println!();
    }
}
#[test]
fn invariant() {
    for i in 0..31 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[3] > 0. && v[3] < 0.5 && v[4] > 0.);
    }
}
