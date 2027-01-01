//! E5. Lattice doubling and the Wilson term
//! Why does a lattice give extra zero modes?
//! CSV order after example and k: Count h, Orientation, Kinetic norm, Wilson mass, Squared
//! norm.
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
// Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a
// flat Euclidean momentum direction.
// The sine vanishes at both ends of each direction. The Wilson term adds two units of mass
// for each pi component, lifting every corner except the origin.
fn corners() {
    // The number of set bits gives the Wilson mass divided by two. Flipping a bit reverses
    // the orientation.
    for k in 0u32..16 {
        // At the corners sine is exactly zero. Counting bits avoids evaluating sin(pi) in
        // floating point.
        let h = k.count_ones();
        let w = 2. * h as f64;
        let orient = if h % 2 == 0 { 1. } else { -1. };
        row(5, k, [h as f64, orient, 0., w, w * w]);
    }
}
fn main() {
    corners();
}
// Run cargo test before exporting the release table. This checks the calculation
// separately from decimal formatting.
#[test]
fn check_corners() {
    assert_eq!((0u32..16).filter(|k| k.count_ones() % 2 == 0).count(), 8);
}
