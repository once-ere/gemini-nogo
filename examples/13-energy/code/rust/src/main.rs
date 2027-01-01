// Definitions and notation for example 13
// Notation and units. k counts rows from zero. An underscore attaches a
// subscript. The entire name identifies the quantity. Neighboring factors
// multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
// root. An equal sign states equality. A minus sign reverses a sign or
// subtracts. A unit is the reference used to measure a quantity.
// Angles and rates. pi is the ratio of circumference to diameter. A radian is an
// angle subtending one radius of arc. cos and sin give horizontal and vertical
// coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
// change and an integral adds contributions over an interval. exp uses base e,
// about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
// and inverse sine asin give the principal angles. A subscript plus or minus
// selects the named alternative.
// Operators. I leaves the two components unchanged. Pauli matrix X swaps them
// and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase
// charges. Applying a matrix to its eigenstate multiplies that state by a
// number. The initial positive X eigenstate is an equal sum of both components.
// Energy. The Hamiltonian H_energy generates time evolution and represents
// energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The
// mean energy is the average predicted over repeated preparations.
// Phase loss. u_clock is elapsed scalar time. gamma_loss is the dephasing rate.
// X polarization, the mean sign of an X reading, decays as V = exp(-gamma_loss
// u_clock). The density matrix stores the state. It commutes with the
// Hamiltonian here, meaning either order of multiplication gives the same
// result.
// Deficit. The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and
// the deficit is (1 - V)/4. Energy conservation would require another system to
// gain this amount. The unchanged clock supplies no such term.
// Reading the program. The local t or tau is u_clock. H or h includes mixing
// and Q or z is q_flavor. In matrix calculations rho is the two-state density
// matrix. A variable off gives one off-diagonal entry, V/2. The deficit
// subtracts the current mixed energy from its initial value 2.25.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
//! E13. A control that violates energy conservation.
//! Where does the energy balance fail?
//! Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and
//! mixing strengths zero and 0.25.
//! The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to
//! it, so its mean energy falls without a compensating source.
fn sample(k: usize) -> [f64; 5] {
    // With mixing, the initial energy is 2.25. The last column must grow from zero even
    // when the implementation is correct.
    let t = k as f64 / 16.;
    let v = (-2. * t).exp();
    let weights = [(1. + v) / 2., (1. - v) / 2.];
    let energy = 2.25 * weights[0] + 1.75 * weights[1];
    [t, 2., energy, -v / 2., 2.25 - energy]
}
// CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit.
fn main() {
    for k in 0..25 {
        print!("13,{k}");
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
    for i in 0..25 {
        let v = sample(i);
        assert!(v.iter().all(|x| x.is_finite()));
        assert!((v[4] + v[2] - 2.25).abs() < 1e-14 && v[3] < 0.);
    }
}
