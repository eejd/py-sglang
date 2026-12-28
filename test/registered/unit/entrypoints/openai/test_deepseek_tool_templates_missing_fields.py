"""DeepSeek v3.1/v3.2 tool templates must render tools that omit description or parameters."""

import os
import unittest

from jinja2 import Template

from sglang.test.ci.ci_register import register_cpu_ci
from sglang.test.test_utils import CustomTestCase

register_cpu_ci(est_time=2, suite="base-a-test-cpu")

_TEMPLATE_DIR = os.path.join(
    os.path.dirname(__file__), "..", "..", "..", "..", "..", "examples", "chat_template"
)
_TEMPLATES = {
    "v3.1": "tool_chat_template_deepseekv31.jinja",
    "v3.2": "tool_chat_template_deepseekv32.jinja",
}


def _render(template_file, tools):
    with open(os.path.join(_TEMPLATE_DIR, template_file)) as f:
        template = Template(f.read())
    return template.render(
        messages=[{"role": "user", "content": "hi"}],
        tools=tools,
        add_generation_prompt=True,
        bos_token="<｜begin▁of▁sentence｜>",
    )


class TestDeepSeekTemplatesToolsMissingFields(CustomTestCase):
    def test_tool_without_description_renders(self):
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "lookup",
                    "parameters": {"type": "object"},
                },
            }
        ]
        for version, template_file in _TEMPLATES.items():
            with self.subTest(version=version):
                out = _render(template_file, tools)
                self.assertIn("### lookup", out)
                self.assertIn('"type": "object"', out)
                self.assertNotIn("Description: None", out)

    def test_tool_without_parameters_renders(self):
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "ping",
                    "description": "Check liveness.",
                },
            }
        ]
        for version, template_file in _TEMPLATES.items():
            with self.subTest(version=version):
                out = _render(template_file, tools)
                self.assertIn("### ping", out)
                self.assertIn("Description: Check liveness.", out)
                self.assertIn("Parameters: null", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
