//! E6. Reconstruction from tagged dust. Length unit L, s=2.
fn sample(k: usize) -> [f64; 5] {
    let u = k as f64 / 16.;
    let b = 1. + 2. * u;
    [
        u,
        u * (3. + 10. * u),
        b * u * u.sqrt(),
        2. * b * u.sqrt(),
        2. * (1. + 6. * u),
    ]
}
fn main() {
    for k in 0..17 {
        print!("6,{k}");
        for x in sample(k) {
            print!(",{x:.16e}");
        }
        println!();
    }
}
#[test]
fn physical_check() {
    assert_eq!(sample(0), [0., 0., 0., 0., 2.]);
    assert_eq!(sample(16), [1., 13., 3., 6., 14.]);
}
