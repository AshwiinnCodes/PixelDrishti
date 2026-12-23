import unittest
import numpy as np
from main import PixelDrishtiAnimation, RAMP

class AnimationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.animation = PixelDrishtiAnimation()

    def test_frame_dimensions(self):
        self.assertEqual(self.animation.draw(5.5).size, (1400, 650))

    def test_particle_reveal(self):
        first = np.asarray(self.animation.draw(0))
        scatter = np.asarray(self.animation.draw(2.6))
        final = np.asarray(self.animation.draw(5.5))
        self.assertFalse(np.array_equal(first, scatter))
        self.assertFalse(np.array_equal(scatter, final))

    def test_blink_changes_glyphs(self):
        open_eye = self.animation.sample(6.8, 0)
        closed_eye = self.animation.sample(6.8, 1)
        self.assertFalse(np.array_equal(open_eye, closed_eye))
        self.assertLessEqual(int(closed_eye.max()), len(RAMP)-1)

    def test_neutral_color_palette(self):
        for seconds in (0, 2.6, 5.5, 6.8, 10.9):
            pixels = np.asarray(self.animation.draw(seconds)).astype(int)
            self.assertLessEqual(int(np.max(np.ptp(pixels, axis=2))), 12)

    def test_loop(self):
        self.assertTrue(np.array_equal(np.asarray(self.animation.draw(5.5)),
                                       np.asarray(self.animation.draw(19.5))))

if __name__ == "__main__":
    unittest.main()
