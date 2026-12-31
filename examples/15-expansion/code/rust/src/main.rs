//! E15. Einstein evolution with the trace anomaly.
fn sample(k: usize) -> [f64; 5] {
    let a = 1. + k as f64 / 8.;
    let alpha = 11. / (48000. * std::f64::consts::PI.powi(2));
    let s = 0.36 / a.powi(6);
    let r = 0.64 / a.powi(4);
    let d = s + r;
    let disc = (1. - 4. * alpha * d).sqrt();
    let x = 2. * d / (1. + disc);
    let diff = alpha * x * x;
    [
        a,
        x.sqrt(),
        -(3. * s + 2. * r) / disc,
        d.sqrt(),
        1e6 * diff / (d + (d * x).sqrt()),
    ]
}
fn main() {
    for k in 0..33 {
        print!("15,{k}");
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
        assert!(v[1] > v[3] && v[2] < 0. && v[4] > 0.);
    }
}
