"""Check component counts across independently generated graphs."""

import unittest
from dataclasses import replace

from benchmarks.runner import BenchmarkRunRecord, summarize_run_records


class ComponentSummaryTests(unittest.TestCase):
    def test_summary_includes_all_repeats(self):
        first = BenchmarkRunRecord(
            suite_name="sample",
            case_key="small",
            density_label="sparse",
            graph_kind="fast_gnp",
            node_count=3,
            edge_probability=0.2,
            edge_count=0,
            density=0.0,
            repeat_index=0,
            seed=42,
            algorithm_key="tarjan",
            algorithm_name="Tarjan",
            runtime_seconds=0.001,
            runtime_milliseconds=1.0,
            component_count=3,
        )
        second = replace(
            first,
            seed=43,
            repeat_index=1,
            edge_count=2,
            density=1 / 3,
            component_count=2,
        )
        for runs in ([first, second], [second, first]):
            row = summarize_run_records(runs)[0].to_row()
            self.assertEqual(row["avg_component_count"], 2.5)
            self.assertEqual(row["component_count"], runs[-1].component_count)
        self.assertEqual(summarize_run_records([first])[0].avg_component_count, 3)
