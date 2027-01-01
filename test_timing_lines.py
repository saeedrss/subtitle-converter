import tempfile
import unittest
from pathlib import Path

from subtitle_converter import SubtitleConverter


class TimingLineTest(unittest.TestCase):
    def test_preserves_positioning_and_dialogue_with_arrows(self):
        source = (
            "1\n00:00:01.000\t-->\t00:00:03.000 X1:10 X2:20\n"
            "  left --> right  \n\n2\n00:00:04.000 --> 00:00:05.000 X1:1\nText"
        )
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder) / "source.srt"
            dst = Path(folder) / "result.srt"
            src.write_text(source, encoding="utf-8")
            SubtitleConverter.convert_subtitle_file(self, src, dst, 24, 24)
            self.assertEqual(dst.read_text(encoding="utf-8"), source.replace(".000", ",000"))

    time_to_ms = SubtitleConverter.time_to_ms
    ms_to_time = SubtitleConverter.ms_to_time
    convert_time = SubtitleConverter.convert_time
