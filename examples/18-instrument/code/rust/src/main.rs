//! E18. Reading and disturbing a source.
//! What does a sharper reading cost the source?
//! Set source coupling to 1/4 and pointer coupling to k/128. The initial source
//! probabilities are 0.8 and 0.2.
//! Weight the two likelihoods by the initial probabilities. Normalize the selected state by
//! the chance of that reading. Ignoring the result instead averages both branches.
fn sample(k: usize) -> [f64; 5] {
    // The initial mean Z is 0.8-0.2 = 0.6. For strength m the plus chance is (1+0.6m)/2
    // and the selected Z is (0.6+m)/(1+0.6m).
    let g = k as f64 / 128.;
    let (m, c) = (std::f64::consts::TAU * g).sin_cos();
    let yes = 0.4 * (1. + m);
    let no = 0.1 * (1. - m);
    [g, m, yes + no, (yes - no) / (yes + no), 0.8 * c]
}
// CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X.
fn main() {
    for k in 0..33 {
        print!("18,{k}");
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
        assert!(((v[4] / 0.8).powi(2) + v[1].powi(2) - 1.).abs() < 1e-13);
    }
}
