import math
import unittest

import numpy as np

from directional_patterns.model import (
    COURSE_PARAMS,
    GLIDE_PARAMS,
    build_pattern,
    linear_offset,
    pattern_clean,
)
from reliability_calculation import calculate_system_reliability


class DirectionalPatternTests(unittest.TestCase):
    def test_clean_pattern_is_centered_and_bounded(self):
        theta = np.linspace(-10, 10, 401)
        pattern = pattern_clean(theta, beam_width=10, center_angle=0)

        self.assertAlmostEqual(pattern.max(), 1.0)
        self.assertEqual(theta[int(pattern.argmax())], 0.0)
        self.assertTrue(np.all((pattern >= 0) & (pattern <= 1)))

    def test_shared_parameter_sets_produce_normalized_patterns(self):
        for params, theta in (
            (COURSE_PARAMS, np.linspace(-12, 12, 500)),
            (GLIDE_PARAMS, np.linspace(-3, 8, 500)),
        ):
            clean, modified = build_pattern(theta, params)
            self.assertEqual(clean.shape, theta.shape)
            self.assertEqual(modified.shape, theta.shape)
            self.assertAlmostEqual(modified.max(), 1.0)

    def test_linear_offset_uses_degrees(self):
        self.assertAlmostEqual(
            float(linear_offset(1.0, 10.0)),
            10.0 * math.tan(math.radians(1.0)),
        )


class ReliabilityTests(unittest.TestCase):
    def test_ground_monitor_is_not_in_onboard_gnss_branch(self):
        result = calculate_system_reliability(1000)

        self.assertAlmostEqual(result["shared_failure_rate"], 8.0e-6)
        self.assertAlmostEqual(result["ils_branch_failure_rate"], 6.8e-5)
        self.assertAlmostEqual(result["gnss_branch_failure_rate"], 1.3e-5)
        self.assertAlmostEqual(result["ground_monitor_failure_rate"], 3.2e-5)
        self.assertAlmostEqual(result["system_reliability"], 0.991190, places=6)
        self.assertLess(
            result["system_reliability"],
            result["available_branch_reliability"],
        )


if __name__ == "__main__":
    unittest.main()
