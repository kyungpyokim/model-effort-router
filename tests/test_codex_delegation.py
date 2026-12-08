import unittest

from model_effort_router.host import advice, hosts
from tests.test_main_model import plan


class CodexDelegationTest(unittest.TestCase):
    def test_routed_codex_task_requests_native_subagent(self):
        text = advice.render(plan("gpt-6-luna", "high"), hosts.CODEX, "gpt-6.1-terra")
        self.assertIn("spawn_agent", text)
        self.assertIn("gpt-6-luna", text)
        self.assertIn("high", text)
        self.assertIn('fork_turns="none"', text)
        self.assertIn("do not delegate", text.lower())

    def test_other_hosts_remain_advisory(self):
        text = advice.render(plan("claude-opus-5-5", "high"), hosts.CLAUDE)
        self.assertNotIn("spawn_agent", text)
