//! E19. Coherence can return.
fn sample(k: usize) -> [f64; 5] {
    let t = k as f64 / 10.;
    let h = std::f64::consts::LN_2;
    let phi = t.atan();
    let m = (1. + t * t).sqrt().recip();
    let chi = h * (1. - m.powi(4) * (4. * phi).cos());
    [
        t,
        chi,
        (-chi).exp(),
        4. * h * m.powi(5) * (5. * phi).sin(),
        (-h * t).exp(),
    ]
}
fn main() {
    for k in 0..41 {
        print!("19,{k}");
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
        assert!(v[1] >= 0. && v[2] <= 1.);
    }
}
