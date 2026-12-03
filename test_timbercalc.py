import unittest
import timbercalc as t
class Tests(unittest.TestCase):
    def test_volume(self): self.assertAlmostEqual(t.volume(2,.2,.05),.02)
    def test_density(self): self.assertEqual(t.density(10,.02),500)
    def test_dry(self): self.assertEqual(t.dry_mass(120,20),100)
    def test_water(self): self.assertAlmostEqual(t.water_content(100),50)
    def test_carbon(self): self.assertAlmostEqual(t.stored_co2_equivalent(12),22)
    def test_invalid(self):
        with self.assertRaises(ValueError): t.density(1,0)
        with self.assertRaises(ValueError): t.volume(-1,1,1)
if __name__ == '__main__': unittest.main()
