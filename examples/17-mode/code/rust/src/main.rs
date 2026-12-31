//! E17. A tidal oscillator writes a signal.
fn sample(k: usize) -> [f64; 5] {
    let t = k as f64 * std::f64::consts::PI / 16.;
    let number = (1. - t.cos()) / 4.;
    let v = (-number).exp();
    [t, number, -number, v, v * ((t - t.sin()) / 4.).sin()]
}
fn main() {
    for k in 0..33 {
        print!("17,{k}");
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
        assert!((v[1] + v[2]).abs() < 1e-14 && v[4].abs() <= v[3]);
    }
}
