import re

from nose2.plugins import collect
from nose2.tests._common import FunctionalTestCase, skip_if_running_in_daemon


class CollectOnlyFunctionalTest(FunctionalTestCase):
    def test_collect_tests_in_package(self):
        self.assertTestRunOutputMatches(
            self.runIn(
                "scenario/tests_in_package",
                "-v",
                "--collect-only",
                "--plugin=nose2.plugins.collect",
            ),
            stderr=EXPECT_LAYOUT1,
        )

    @skip_if_running_in_daemon
    def test_collect_tests_with_mp(self):
        proc = self.runIn(
            "scenario/tests_in_package",
            "-v",
            "--plugin=nose2.plugins.collect",
            "--plugin=nose2.plugins.mp",
            "-N=2",
            "--collect-only",
        )
        self.assertTestRunOutputMatches(proc, stderr=EXPECT_LAYOUT1)
        self.assertEqual(proc.poll(), 0)
        collect_plugin = next(
            p for p in proc.result.session.plugins if isinstance(p, collect.CollectOnly)
        )
        self.assertTrue(collect_plugin._mpmode)


# expectations
EXPECT_LAYOUT1 = re.compile(r"""Ran 25 tests in \d.\d+s

OK""")
