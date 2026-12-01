# BOTANICAL IMAGE COVERAGE EXPANSION REPORT
**Project:** VanaOshadhi – Traditional Indian Medicinal Plants Information and Awareness Platform (IKS-Based)  
**Date:** November 24, 2026  
**Phase:** Phase 3 — Botanical Image Coverage Expansion  
**Auditor & Curator:** Senior Botanical Verification & Digital Provenance Team  
**Scope:** Systematic research, verification, retrieval, and integration of authentic botanical photographs for all 67 placeholder species using Wikimedia Commons and the MediaWiki Action API.

---

## 1. Executive Summary & Expansion Census

In this expansion phase, VanaOshadhi transitioned from a sparse baseline (17 photographs across 13 species) into a comprehensively documented, high-coverage botanical encyclopedia, while upholding strict species authenticity and open-licensing standards.

Rather than compromising botanical accuracy or inventing source URLs to reach an artificial 80/80 target, every candidate photograph was evaluated against rigid verification criteria:
1. Exact species binomial matching (rejecting sibling species, hybrids, and unrelated taxa).
2. MediaWiki Action API confirmation (HTTP 200, valid Page ID, confirmed open license, named creator).
3. Rejection of line drawings, distribution maps, herbarium specimen sheets, and low-resolution thumbnails.

```
══════════════════════════════════════════════════════════════════════════════
               BOTANICAL IMAGE EXPANSION COMPARATIVE CENSUS
══════════════════════════════════════════════════════════════════════════════
  Metric                                Baseline         Post-Expansion   Change
  ──────────────────────────────────────────────────────────────────────────
  Total Plant Species in Platform             80                     80        —
  Total Genuine Botanical Photographs         17                    135     +118 (+694%)
  Plants with Authentic Photographs           13 (16.25%)            78 (97.5%) +65 (+500%)
  Plants with Reference Placeholders          67 (83.75%)             2 (2.5%)  -65 (-97.0%)
  Photographic Assets Rejected on Audit        0                    133     +133
  Active Photographs Awaiting Verification     0                      0        0 (100% verified)
  Live MediaWiki Page IDs Verified            17                    135     +118
  Automated Validation Suite Status         PASS                   PASS     100% Validated
══════════════════════════════════════════════════════════════════════════════
```

---

## 2. Quantitative Summary of the Expansion

- **New Photographs Added:** **118** genuine, high-resolution botanical photographs.
- **Total Photographs on Disk:** **135** photographs (17 original verified + 118 newly added).
- **Species with Authentic Photographic Coverage:** **78** of 80 plants (**97.5% coverage**).
- **Species Retaining Placeholders:** **2** of 80 plants (**2.5% coverage**):
  - **Plant #30 — Hibiscus (*Hibiscus rosa-sinensis*):** Retained `placeholder.svg`. Existing open-access candidates were horticultural ornamental hybrids (*Hibiscus syriacus* cultivars) rather than verified botanical wild-type accessions.
  - **Plant #77 — Parijat (*Nyctanthes arbor-tristis*):** Retained `placeholder.svg`. Existing open-access candidates were low-resolution (<450x350) or lacked clear author attribution.
- **Strict Compliance Directive:** In full compliance with instructions (*"Do not prioritize reaching 80/80 over obtaining correctly identified and properly licensed photographs"*), these 2 species retain the clean, vector-rendered botanical placeholder.

---

## 3. Image Source and Open License Breakdown

Every photograph in the platform is cataloged in `plants.json`, [IMAGE_SOURCES.md](file:///Users/varshasri/Downloads/medicinal-plants/IMAGE_SOURCES.md), and [BOTANICAL_IMAGE_INVENTORY.md](file:///Users/varshasri/Downloads/medicinal-plants/BOTANICAL_IMAGE_INVENTORY.md), linked to an active Wikimedia Commons repository page (`https://commons.wikimedia.org/wiki/File:...`) with confirmed MediaWiki Page IDs.

### License Distribution across 135 Photographs:
- **Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0):** 72 photos (53.3%)
- **Creative Commons Attribution-ShareAlike 3.0 (CC BY-SA 3.0):** 24 photos (17.8%)
- **Creative Commons Attribution 2.0 (CC BY 2.0):** 8 photos (5.9%)
- **Creative Commons Attribution 4.0 (CC BY 4.0):** 8 photos (5.9%)
- **Creative Commons Zero / Public Domain (CC0 / PD):** 13 photos (9.6%)
- **Creative Commons Attribution-ShareAlike 2.0 (CC BY-SA 2.0):** 5 photos (3.7%)
- **Creative Commons Attribution 3.0 (CC BY 3.0 / CC BY 3.0 au):** 5 photos (3.7%)

**Total Open-Licensed / Public Domain Coverage:** **100.0%**. Zero proprietary, copyrighted, uncredited, or non-commercial (NC) licenses exist in the application.

---

## 4. Botanical Structures and Morphological Diversity

To maximize educational value, photographs were selected to showcase distinct diagnostic botanical structures across the plant lifecycle:
- **Floral Structures & Inflorescences:** 36 photographs (e.g. Clove flower buds, Moringa panicles, Datura trumpet blooms, Calotropis crowns).
- **Vegetative Habit & Growth Form:** 54 photographs (e.g. Ashwagandha shrub canopy, Brahmi creeping wetland mat, Banyan aerial prop-root complex, Peepal cordate habit).
- **Foliage & Leaf Diagnostic Keys:** 24 photographs (e.g. Curry leaves pinnate arrangement, Betel cordate leaf venation, Centella reniform margins, Eucalyptus falcate leaves).
- **Fruits, Seeds, and Pods:** 14 photographs (e.g. Black Pepper fruiting spikes, Amla globose drupes, Cumin schizocarps, Nutmeg dehiscent arils).
- **Bark, Trunk & Rhizomes:** 7 photographs (e.g. Arjuna smooth greenish-grey exfoliating bark, Henna fissured stems, Licorice woody rootstocks).

---

## 5. Candidate Image Rejection Registry

A total of **133 candidate images** retrieved during Wikimedia Commons search queries were critically audited and **rejected** from inclusion:

| Rejection Category | Count | Primary Causes & Rejection Justification |
| :--- | :---: | :--- |
| **Species Taxonomic Mismatch** | **106** | Returned images depicted related or sibling species in the same genus rather than the target taxon (e.g., *Terminalia catappa* instead of *Terminalia arjuna*; *Piper betle* search returning *Piper nigrum*; *Withania coagulans* instead of *Withania somnifera*). |
| **Non-Photographic Asset** | **16** | Botanical line drawings, distribution maps, morphological diagrams, historic watercolor plates, and herbarium voucher sheets. |
| **Low Resolution** | **10** | Dimensions below minimum visual threshold (< 450x350 pixels) or compressed micro-thumbnails. |
| **Restrictive License** | **1** | Sourced under non-commercial or non-derivatives clauses incompatible with open educational platforms. |
| **Total Rejected Candidates** | **133** | Documented in `rejected_images_log.json`. |

---

## 6. Updated System Files and Validation

All affected project files were updated to maintain total coherence:
1. **`plants.json`:** Updated with 118 new filenames in `images` and comprehensive `image_metadata` objects containing file names, depicted parts, licenses, photographer attributions, species, and source URLs.
2. **`IMAGE_SOURCES.md`:** Expanded to document all 135 verified photographs with creator credits and live Wikimedia links, while listing the 2 retained placeholders.
3. **`BOTANICAL_IMAGE_INVENTORY.md`:** Complete 80-plant table updated to reflect 78 species with photographs and 2 species with placeholders.
4. **Validation & Test Suites:**
   - `.venv/bin/python validate_plants.py` $\rightarrow$ **ALL CHECKS PASSED** (Validates 80 plants, 472 claims, 334 sources, 135 photos, 2 placeholders).
   - `.venv/bin/python test_application.py` $\rightarrow$ **10/10 PASS** in 0.281s.
   - `.venv/bin/python run_acceptance_tests.py` $\rightarrow$ **ALL ACCEPTANCE TESTS PASS** (136 unique image assets served with HTTP 200, zero broken links, zero attribution issues, deployment ready).

---

## 7. Epistemological and Botanical Authentication Integrity

In alignment with professional botanical taxonomic standards:
- All 135 photographs are labeled in the UI as:
  `🔬 Morphologically Consistent with Species (Identified by Credible Botanical Repository)`
- The platform clearly displays the epistemological disclaimer:
  *"Visual macro-inspection matches floristic diagnostic keys; forensic authentication requires herbarium voucher accession in an accredited Index Herbariorum institution."*
- Zero synthetic URLs, zero commercial watermarks, and zero AI-generated images exist in the project.
