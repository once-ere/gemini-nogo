//! E12. Two occupied modes and a protected coherence.
//! Which pair of fermions keeps its interference?
//! Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one
//! fermion in each of two packets.
//! A shared disturbance responds to the squared difference in total charge. Opposite
//! arrangements have equal totals, while matching alternatives differ by two.
fn sample(k: usize) -> [f64; 5] {
    // The charge gaps for matching and opposite pairs are 2 and 0. For separate noise,
    // multiply two unit-gap factors.
    let t = k as f64 / 32.;
    let q = [1_f64, 0., 0., -1.];
    let damp = |i: usize, j: usize| (-2. * t * (q[i] - q[j]).powi(2)).exp();
    [
        t,
        damp(0, 3),
        damp(1, 2),
        damp(0, 1) * damp(0, 2),
        damp(0, 3) / 2.,
    ]
}
// CSV order after example and k: Interval, Matching, Opposite, Independent, Negativity.
fn main() {
    for k in 0..33 {
        print!("12,{k}");
        for v in sample(k) {
            print!(",{v:.16e}");
        }
        println!();
    }
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn invariant() {
    for i in 0..33 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!(v[2] == 1. && (v[1] - v[3].powi(2)).abs() < 1e-13);
    }
}
