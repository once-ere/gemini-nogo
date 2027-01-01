"""Small cases from the review where identical letters have different roles.

Run with python tools/manuals/test_occurrences.py from the repository root.
Each expected list is supplied explicitly, independently of the main register.
"""
from collections import Counter
import unittest

from occurrences import ROOT, math_names, scan


class NotationTests(unittest.TestCase):
    def assert_names(self, formula, *expected):
        # Matching order depends on TeX wrappers. Multiplicity must survive.
        self.assertEqual(Counter(math_names(formula)), Counter(expected))

    def test_frame_is_not_mode_energy(self):
        self.assert_names(r"\overline{E_{\rm frame}}_i,{E_{\rm frame}}_i,E_n",
                          "bar_E_frame", "E_frame", "E_n")
        self.assert_names(r"P_{\rm transfer}(0)", "P_transfer")
        self.assert_names(r"P_\mu", "P_mu")

    def test_sphere_is_not_squared_length(self):
        self.assert_names(r"\mathbb S^2", "mathbb_S")
        self.assert_names(r"S^2", "S")
        self.assert_names(r"S^2{F_{\rm shell}}^2{X_{\rm rad}}", "S", "F_shell", "X_rad")

    def test_compound_subscripts(self):
        self.assert_names(r"z_{\rm mean,+}", "z_mean")
        self.assert_names(r"R_{\rm fall,0}", "R_fall")
        self.assert_names(r"p_{{\rm in},+}p_{{\rm in},-}", "p_in_plus", "p_in_minus")
        self.assert_names(r"{p_{\rm ref}}_i", "p_ref")
        self.assert_names(r"A_{\rm dust}a", "A_dust", "a")
        self.assert_names(r"t_A'=dt_A/d\chi", "t_A", "prime", "d", "t_A", "d", "chi")

    def test_coordinate_and_operator_roles(self):
        self.assert_names(r"\mathcal D_{\rm record}", "mathcal_D_record")
        self.assert_names(r"\mathbf x_{\rm space}", "x_space")
        self.assert_names(r"x_{\rm chart}^i", "x_chart")
        self.assert_names(r"x_{\rm scalar}", "x_scalar")
        self.assert_names(r"\theta_\pm", "theta_plus", "theta_minus")
        self.assert_names(r"\delta^i{}_j", "delta_ij")
        self.assert_names(r"H^1,L^1,L^2,H,L", "H^1", "L^1", "L^2", "H", "L")

    def test_guide_shell_commands(self):
        # A command can quote two shell variables on one line. No commands
        # should then appear in the list of mathematical expressions.
        guide = ROOT / "examples/01-expansion/code/c/instructions.md"
        records = list(scan(guide.relative_to(ROOT)))
        self.assertFalse(any(kind == "equation" for _, kind, _ in records))
        self.assertTrue(any(kind == "program match" for _, kind, _ in records))


if __name__ == "__main__":
    unittest.main()
