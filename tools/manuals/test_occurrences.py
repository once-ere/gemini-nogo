"""Small cases from the review where identical letters have different roles.

Run with python tools/manuals/test_occurrences.py from the repository root.
Each expected list is supplied explicitly, independently of the main register.
"""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from formula_pairs import expressions, in_reading_order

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

    def test_products_and_differentiation(self):
        self.assert_names(r"C_iC_jC_k", "C_i", "C_i", "C_i")
        self.assert_names(r"D_kW^k", "D", "W")
        self.assert_names(r"\partial_aR\,\partial_bR", "partial", "R", "partial", "R")
        self.assert_names(r"\partial_t,\partial_r", "partial", "t", "partial", "r")
        self.assert_names(r"\nabla_U U", "nabla", "U", "U")
        self.assert_names(r"\Box_g", "Box", "g")
        self.assert_names(r"\xi_t,\Sigma_t,h_t", "xi", "Sigma", "h", "t", "t", "t")
        self.assert_names(r"dV_{a^2h}", "dV", "a", "h")
        self.assert_names(r"\nabla^aT^{\phi_{\rm clock}}_{ab}", "nabla", "T_clock_ab", "phi_clock")

    def test_limits_and_components(self):
        self.assert_names(r"\int_1^a da_{\rm int}", "int", "a", "d", "a_int")
        self.assert_names(r"\sum_s P_s", "sum", "s", "P_s")
        self.assert_names(r"\nabla^a U_a", "nabla", "U")
        self.assert_names(r"\sum_i C_i", "sum", "C_i")

    def test_matrix_and_tensor_indices(self):
        self.assert_names(r"\mathrm{i}C_i", "i", "C_i")
        self.assert_names(r"\gamma^d,\gamma^5,{\gamma_{\rm grid}}_\nu",
                          "gamma^a", "gamma_5", "gamma_grid")
        self.assert_names(r"T^a{}_{\mu\rho}T_{a\nu\sigma}", "T^lambda_munu", "T^lambda_munu")
        self.assert_names(r"J_5^a {J_5}_a", "J_5", "J_5")
        self.assert_names(r"g_{\rm source}g_{\rm pointer}", "g_source", "g_pointer")
        self.assert_names(r"\sqrt{-\det g}", "sqrt", "det", "g")

    def test_reading_order(self):
        # An exchanged pair of terms could survive a count-by-name check.
        # A drawing between the terms also has to be inserted at its call site.
        with TemporaryDirectory(dir=ROOT / "build" if (ROOT / "build").exists() else ROOT) as work:
            folder = Path(work)
            page = folder / "chapter.md"
            art = folder / "test.tikz"
            tex = folder / "chapter.tex"
            page.write_text("$X$ $Y$\n![Sample](figures/test.png)\n$$\nXY-YX\n$$\n", encoding="utf8")
            art.write_text("$Z$\n", encoding="utf8")
            tex.write_text("\\begin{document}\n\\(X\\) \\(Y\\)\n$Z$\n"
                           "\\[\\fitdisplay{\nYX-XY\n}\\]\n", encoding="utf8")
            left = in_reading_order(page, {"test": art})
            right = list(expressions(tex))
            self.assertEqual([row[3] for row in left], ["X", "Y", "Z", "XY-YX"])
            self.assertEqual(left[2][:3], (2, art, 1))
            self.assertEqual(right[-1][:2], (5, "YX-XY"))
            self.assertEqual(Counter(math_names(left[-1][3])), Counter(math_names(right[-1][1])))
            self.assertNotEqual(left[-1][3], right[-1][1])

    def test_broken_display_is_never_silently_skipped(self):
        # A reader sees these operators even when an inline-only scan does not.
        with TemporaryDirectory() as folder:
            page = Path(folder) / "chapter.md"
            page.write_text("$\nX+Y\n$\n", encoding="utf8")
            with self.assertRaisesRegex(ValueError, "Unpaired math delimiter"):
                list(expressions(page))

    def test_field_relation(self):
        self.assert_names(
            r"\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})^*\}=(f,f_{\rm ref})I",
            "c_fermion", "f", "c_fermion", "f_ref", "f", "f_ref", "I")

    def test_guide_shell_commands(self):
        # A command can quote two shell variables on one line. No commands
        # should then appear in the list of mathematical expressions.
        guide = ROOT / "examples/01-expansion/code/c/instructions.md"
        records = list(scan(guide.relative_to(ROOT)))
        self.assertFalse(any(kind == "equation" for _, kind, _ in records))
        self.assertTrue(any(kind == "program match" for _, kind, _ in records))


if __name__ == "__main__":
    unittest.main()
