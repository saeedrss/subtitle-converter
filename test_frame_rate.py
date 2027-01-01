import unittest

from subtitle_converter import SubtitleConverter


class FrameRateTest(unittest.TestCase):
    def test_same_frame_has_a_shorter_timestamp_at_a_higher_rate(self):
        convert = SubtitleConverter.convert_time
        # Frame 600 occurs at 25 seconds at 24 fps, 24 seconds at 25 fps.
        self.assertEqual(convert(self, "00:00:25,000", 24, 25), "00:00:24,000")
        self.assertEqual(convert(self, "00:00:24.000", 25, 24), "00:00:25,000")
        self.assertEqual(convert(self, "00:00:01,001", 24, 25), "00:00:00,961")

    time_to_ms = SubtitleConverter.time_to_ms
    ms_to_time = SubtitleConverter.ms_to_time
