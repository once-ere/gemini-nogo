//! E16. Residual visibility at late times.
fn sample(k: usize) -> [f64; 5] {
    let z = 1. - k as f64 / 32.;
    let clock = |r: f64| {
        let f = |u: f64| {
            let scale = r + 0.36 * u * u;
            let alpha = 11. / (48000. * std::f64::consts::PI.powi(2));
            0.6 * ((1. + (1. - 4. * alpha * u.powi(4) * scale).sqrt()) / (2. * scale)).sqrt()
        };
        let n = 512;
        let h = (1. - z) / n as f64;
        (0..n)
            .map(|i| {
                let l = z + i as f64 * h;
                h * (f(l) + 4. * f(l + h / 2.) + f(l + h)) / 6.
            })
            .sum::<f64>()
    };
    let t = clock(0.64);
    [
        z,
        t,
        (-2. * clock(0.16)).exp(),
        (-2. * t).exp(),
        (-2. * clock(2.56)).exp(),
    ]
}
fn main() {
    for k in 0..33 {
        print!("16,{k}");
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
        assert!(v[2] <= v[3] && v[3] <= v[4] && v[3] >= 0.25);
    }
}
