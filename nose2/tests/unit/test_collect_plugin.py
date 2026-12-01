from nose2 import session
from nose2.plugins import collect, mp
from nose2.tests._common import FakeStartTestRunEvent, TestCase


class TestCollectOnly(TestCase):
    tags = ["unit"]

    def setUp(self):
        self.session = session.Session()
        self.plugin = collect.CollectOnly(session=self.session)

    def test_startTestRun_sets_executeTests(self):
        event = FakeStartTestRunEvent()
        self.plugin.startTestRun(event)
        self.assertEqual(event.executeTests, self.plugin.collectTests)

    def test_startTestRun_skips_when_mp_registered(self):
        mp_plugin = mp.MultiProcess(session=self.session)
        mp_plugin.register()
        self.plugin.register()
        event = FakeStartTestRunEvent()
        self.session.hooks.startTestRun(event)
        self.assertEqual(event.executeTests, mp_plugin._runmp)

    def test_startTestRun_sets_executeTests_when_mp_not_registered(self):
        mp.MultiProcess(session=self.session)
        event = FakeStartTestRunEvent()
        self.plugin.startTestRun(event)
        self.assertEqual(event.executeTests, self.plugin.collectTests)
