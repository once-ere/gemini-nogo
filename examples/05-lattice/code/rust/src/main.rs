//! E5. Lattice doubling and the Wilson term
fn row(e: u32, k: u32, v: [f64; 5]) {
    print!("{e},{k}");
    for x in v {
        print!(",{x:.16e}");
    }
    println!();
}
fn corners() {
    for k in 0u32..16 {
        let h = k.count_ones();
        let w = 2. * h as f64;
        let orient = if h % 2 == 0 { 1. } else { -1. };
        row(5, k, [h as f64, orient, 0., w, w * w]);
    }
}
fn main() {
    corners();
}
#[test]
fn check_corners() {
    assert_eq!((0u32..16).filter(|k| k.count_ones() % 2 == 0).count(), 8);
}
