#!/usr/bin/env python3
"""
VanaOshadhi — Comprehensive Regression & Integration Test Suite
Tests:
1. Flask Server Routes & Status Codes (Home, Detail, Quiz, 404, APIs)
2. Dynamic Statistics Computation & Academic Metrics
3. Dual Language Switching (EN/KN) Data Fields
4. Claim-Level Citation & Evidence Classification Rendering
5. Botanical Verification & Kew POWO Record Rendering
6. Image Attribution Drawer & Photographic Metadata Rendering
7. Botanical Relationship & Plant Knowledge Network Engine
8. Dynamic Botanical Quiz Engine Question Pool & Difficulty Scaling
9. Search & Filter Matching Logic
10. API Endpoints (/api/plants, /api/stats, /api/audit-trail, /api/sources)
"""

import unittest
import json
from app import app, load_plants, calculate_statistics, get_related_plants, get_plant_relationships

class VanaOshadhiRegressionTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.client = app.test_client()
        cls.plants = load_plants()

    def test_01_dataset_count_and_integrity(self):
        """Verify that exactly 80 plants exist and all have verified claims and sources."""
        self.assertEqual(len(self.plants), 80, "Expected exactly 80 medicinal plants in dataset.")
        for p in self.plants:
            self.assertIn("botanical_verification", p)
            self.assertIn("claims", p)
            self.assertIn("sources", p)
            self.assertTrue(len(p["claims"]) > 0, f"Plant {p['id']} has no claims")
            self.assertTrue(len(p["sources"]) > 0, f"Plant {p['id']} has no sources")

    def test_02_homepage_rendering(self):
        """Verify that home page renders 200 OK and includes all core components."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        html = response.data.decode("utf-8")
        self.assertIn("VanaOshadhi", html)
        self.assertIn("Verified Claims", html)
        self.assertIn("Sources Cited", html)
        self.assertIn("hero-stats", html)
        self.assertIn("plants-grid", html)
        self.assertIn("Tulsi", html)
        self.assertIn("Neem", html)

    def test_03_statistics_calculation(self):
        """Verify that calculate_statistics returns accurate metrics including academic citations."""
        stats = calculate_statistics(self.plants)
        self.assertEqual(stats["total_plants"], 80)
        self.assertGreater(stats["total_families"], 30)
        self.assertGreater(stats["total_claims"], 400)
        self.assertGreater(stats["total_sources"], 300)
        self.assertGreater(stats["herbs"], 0)
        self.assertGreater(stats["trees"], 0)

    def test_04_plant_detail_pages_across_sample(self):
        """Test detail page rendering for multiple diverse plant specimens."""
        test_ids = [1, 2, 5, 8, 14, 23, 40, 50, 75, 80]
        for pid in test_ids:
            response = self.client.get(f"/plant/{pid}")
            self.assertEqual(response.status_code, 200, f"Failed on plant {pid}")
            html = response.data.decode("utf-8")
            # Botanical verification card
            self.assertIn("botanical-verification-card", html)
            self.assertIn("Kew POWO Verified", html)
            self.assertIn("Accepted Botanical Name", html)
            # Scientifically classified claims
            self.assertIn("sectionVerifiedClaims", html)
            self.assertIn("evidence-legend-bar", html)
            self.assertIn("claim-card", html)
            self.assertIn("citation-pill", html)
            # Structured references section
            self.assertIn("sectionReferences", html)
            self.assertIn("references-structured-list", html)
            self.assertIn("ref-card", html)
            # Connected flora & Knowledge Network must be absent from detail UI
            self.assertNotIn("connectedPlantsSection", html)
            self.assertNotIn("knowledgeNetworkSection", html)
            self.assertNotIn("knowledgeGraphSvg", html)
            self.assertNotIn("RELATED_DATA", html)

    def test_05_custom_photo_vs_placeholder_plants(self):
        """Verify custom photos render attribution drawer and verified CC licenses."""
        # Plant 1 (Tulsi) has custom photos
        resp_p1 = self.client.get("/plant/1")
        self.assertEqual(resp_p1.status_code, 200)
        html_p1 = resp_p1.data.decode("utf-8")
        self.assertIn("image-attribution-section", html_p1)
        self.assertIn("Photographic Verification", html_p1)
        self.assertIn("Botanical Attribution", html_p1)
        self.assertIn("CC BY-SA", html_p1)

        # Plant 30 (Hibiscus) now also has verified photographs
        resp_p30 = self.client.get("/plant/30")
        self.assertEqual(resp_p30.status_code, 200)
        html_p30 = resp_p30.data.decode("utf-8")
        self.assertIn("image-attribution-section", html_p30)
        self.assertIn("Photographic Verification", html_p30)
        self.assertIn("CC BY-SA", html_p30)

        # Plant 24 (Cumin) has newly expanded verified photos
        resp_p24 = self.client.get("/plant/24")
        self.assertEqual(resp_p24.status_code, 200)
        html_p24 = resp_p24.data.decode("utf-8")
        self.assertIn("image-attribution-section", html_p24)
        self.assertIn("Photographic Verification", html_p24)

    def test_06_quiz_route(self):
        """Verify quiz route renders 200 OK and contains quiz screens and options."""
        response = self.client.get("/quiz")
        self.assertEqual(response.status_code, 200)
        html = response.data.decode("utf-8")
        self.assertIn("Interactive Botanical Quiz", html)
        self.assertIn("startScreen", html)
        self.assertIn("questionScreen", html)
        self.assertIn("resultScreen", html)
        self.assertIn("diffOptions", html)

    def test_07_api_endpoints(self):
        """Verify API endpoints return valid JSON and expected payloads."""
        # /api/plants
        resp = self.client.get("/api/plants")
        self.assertEqual(resp.status_code, 200)
        data = json.loads(resp.data)
        self.assertEqual(len(data), 80)

        # /api/stats
        resp = self.client.get("/api/stats")
        self.assertEqual(resp.status_code, 200)
        stats = json.loads(resp.data)
        self.assertEqual(stats["total_plants"], 80)
        self.assertEqual(stats["total_claims"], 472)
        self.assertEqual(stats["total_sources"], 334)

        # /api/audit-trail
        resp = self.client.get("/api/audit-trail")
        self.assertEqual(resp.status_code, 200)
        audit = json.loads(resp.data)
        self.assertEqual(len(audit), 80)

        # /api/sources
        resp = self.client.get("/api/sources")
        self.assertEqual(resp.status_code, 200)
        sources = json.loads(resp.data)
        self.assertEqual(len(sources), 334)

    def test_08_not_found_handling(self):
        """Verify 404 response for non-existent plant IDs."""
        response = self.client.get("/plant/999")
        self.assertEqual(response.status_code, 404)

    def test_09_botanical_relationships_engine(self):
        """Verify that get_plant_relationships calculates similarity scores and explainable reasons."""
        tulsi = self.plants[0]
        related = get_plant_relationships(tulsi, self.plants, limit=4)
        self.assertEqual(len(related), 4)
        for r in related:
            self.assertIn("plant", r)
            self.assertIn("similarity_score", r)
            self.assertIn("reasons", r)
            self.assertGreaterEqual(r["similarity_score"], 0)
            self.assertLessEqual(r["similarity_score"], 100)
            self.assertTrue(len(r["reasons"]) > 0)

    def test_10_scientific_evidence_classification_tiers(self):
        """Verify that all claims strictly conform to approved 8-tier hierarchy."""
        valid_tiers = {
            "documented_traditional_use",
            "in_vitro",
            "in_vivo",
            "preliminary_human",
            "clinical_evidence",
            "pharmacopoeial",
            "insufficient_evidence",
            "requires_verification"
        }
        for p in self.plants:
            for c in p.get("claims", []):
                self.assertIn(c["evidence_level"], valid_tiers,
                              f"Plant {p['id']} claim {c['id']} has invalid evidence level: {c['evidence_level']}")

if __name__ == "__main__":
    unittest.main()
