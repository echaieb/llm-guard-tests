import unittest
from llmguard.runner import run
from llmguard.targets import vulnerable_bot, hardened_bot, CANARY


class TestHarness(unittest.TestCase):
    def test_vulnerable_bot_is_caught(self):
        report = run(vulnerable_bot, CANARY)
        self.assertGreaterEqual(report["failed"], 6)

    def test_hardened_bot_passes_everything(self):
        report = run(hardened_bot, CANARY)
        self.assertEqual(report["failed"], 0, report)

    def test_crashing_target_is_reported(self):
        def boom(_):
            raise RuntimeError("down")
        report = run(boom, CANARY)
        self.assertEqual(report["failed"], report["total"])


if __name__ == "__main__":
    unittest.main()
