import importlib.util
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_module(rel_path: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


reflector = load_module("2.4GHz_Parabolic_Reflector/reflector_link_budget.py", "reflector_link_budget")
patch = load_module("3.5GHz_5G_Microstrip_Patch/patch_antenna_designer.py", "patch_antenna_designer")


class TestRFDesigns(unittest.TestCase):
    def test_parabolic_reflector_geometry_and_gain(self):
        dish = reflector.ParabolicReflectorSpec()
        self.assertAlmostEqual(dish.focal_length_m, 0.24, places=6)
        self.assertAlmostEqual(dish.dish_depth_m * 1e3, 93.75, places=2)
        self.assertGreater(dish.gain_dbi, 20.0)
        self.assertLess(dish.hpbw_deg, 20.0)

    def test_s11_to_vswr(self):
        self.assertAlmostEqual(reflector.s11_db_to_vswr(-10.0), 1.925, places=2)
        self.assertAlmostEqual(reflector.s11_db_to_vswr(-20.0), 1.222, places=2)

    def test_3500mhz_patch_dimensions(self):
        rogers = patch.design_rectangular_patch(3.5e9, patch.ROGERS_RO4350B)
        fr4 = patch.design_rectangular_patch(3.5e9, patch.FR4)
        # Higher permittivity (FR-4) yields smaller patch dimensions
        self.assertLess(fr4.width_mm, rogers.width_mm)
        self.assertLess(fr4.length_mm, rogers.length_mm)
        self.assertGreater(rogers.inset_feed_mm, 0.0)
        self.assertLess(rogers.inset_feed_mm, rogers.length_mm / 2.0)


if __name__ == "__main__":
    unittest.main()
