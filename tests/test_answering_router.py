"""Routing and evidence collection, with fakes. No database, no models."""
import unittest

from answering.router import route
from planner.plan import Outcome, QueryPlan
from tests.answering_fakes import declined_outcome, pipeline

MIXED = "What does DATA_MODE = 'D' mean, and how many profiles in the dataset are in that mode?"


class RouterTest(unittest.TestCase):
    def test_concept_keeps_the_whole_question(self):
        q = "How is JULD defined, and what dates does the Impossible date test accept?"
        self.assertEqual((route(q).kind, route(q).concept_query), ("concept", q))

    def test_data_keeps_the_whole_question_for_the_planner(self):
        for q in ("How many floats are in the dataset?", "Which float has the most profiles, and how many?",
                  "What is the average surface temperature in the North Pacific?",
                  "show float 1900122", "Find profiles with low salinity in the Bay of Bengal."):
            self.assertEqual((route(q).kind, route(q).data_query), ("data", q), q)

    def test_mixed_is_split_into_clauses(self):
        r = route("What is JULD and how does it count days, and on what date did float 1900121 "
                  "record its first profile?")
        self.assertEqual(r.kind, "mixed")
        self.assertEqual(r.data_query, "on what date did float 1900121 record its first profile?")
        self.assertIn("count days", r.concept_query)
        self.assertNotIn("1900121", r.concept_query)

    def test_a_clause_that_points_back_keeps_the_whole_question_for_retrieval(self):
        q = "How many profiles of float 1902845 have DATA_MODE 'A', and what does that mode mean?"
        self.assertEqual(route(q).concept_query, q)

    def test_words_the_planner_declines_do_not_decline_a_concept_question(self):
        self.assertEqual(route("Why does the quality test flag oxygen sensors?").kind, "concept")


class PipelineTest(unittest.TestCase):
    def test_concept_gets_chunks_and_no_data(self):
        seen = []
        bundle = pipeline(lambda t: seen.append(t)).gather("What does QC flag 4 mean?")
        self.assertEqual((bundle.route, seen, len(bundle.chunks)), ("concept", [], 2))

    def test_weak_concept_evidence_is_declined(self):
        bundle = pipeline(score=-9.0).gather("What does QC flag 4 mean?")
        self.assertEqual((bundle.route, bundle.chunks), ("decline", []))
        self.assertTrue(bundle.declines)

    def test_mixed_gets_both(self):
        bundle = pipeline().gather(MIXED)
        self.assertEqual((bundle.route, bundle.has_data, len(bundle.chunks)), ("mixed", True, 2))

    def test_mixed_with_a_declined_data_part_still_answers_the_concept_part(self):
        bundle = pipeline(lambda t: declined_outcome("I cannot apply 'mode'")).gather(MIXED)
        self.assertEqual((bundle.route, bundle.declines, len(bundle.chunks)),
                         ("mixed", ["I cannot apply 'mode'"], 2))

    def test_declined_data_question(self):
        bundle = pipeline(lambda t: declined_outcome()).gather("What was the oxygen for float 1900121?")
        self.assertEqual((bundle.route, bundle.declines), ("decline", ["not in the data"]))

    def test_profile_search_uses_the_profile_retriever(self):
        def text_route(t):
            return Outcome(plan=QueryPlan(route="text", question=t, text_query=t))
        bundle = pipeline(text_route).gather("Find profiles with low salinity in the Bay of Bengal.")
        self.assertEqual((bundle.route, bundle.chunks[0].kind), ("search", "profile"))


if __name__ == "__main__":
    unittest.main()
