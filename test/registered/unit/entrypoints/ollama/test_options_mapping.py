"""Ollama request options must map onto SamplingParams field names."""

import unittest

from sglang.srt.entrypoints.ollama.serving import OllamaServing
from sglang.srt.sampling.sampling_params import SamplingParams
from sglang.test.ci.ci_register import register_cpu_ci
from sglang.test.test_utils import CustomTestCase

register_cpu_ci(est_time=2, suite="base-a-test-cpu")


class TestOllamaSeedOption(CustomTestCase):
    def _convert(self, options):
        serving = object.__new__(OllamaServing)
        return serving._convert_options_to_sampling_params(options)

    def test_seed_maps_to_sampling_seed(self):
        params = self._convert({"seed": 42})
        self.assertEqual(params["sampling_seed"], 42)
        self.assertNotIn("seed", params)

    def test_mapped_seed_is_accepted_by_sampling_params(self):
        params = self._convert({"seed": 7})
        sp = SamplingParams(**params)
        self.assertEqual(sp.sampling_seed, 7)


if __name__ == "__main__":
    unittest.main()
