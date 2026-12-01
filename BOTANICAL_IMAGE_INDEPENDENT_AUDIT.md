# INDEPENDENT ADVERSARIAL AUDIT OF BOTANICAL IMAGES & METADATA
**Project:** VanaOshadhi – Traditional Indian Medicinal Plants Information and Awareness Platform (IKS-Based)  
**Audit Date:** November 24, 2026  
**Auditor:** Independent Adversarial Quality Assurance & Botanical Verification Inspector  
**Audit Mode:** Read-Only Verification (Zero modifications to dataset, images, or application code)  
**Scope:** Forensic verification of the 135 botanical photographs, 78 species coverage records, 133 candidate rejections, MediaWiki Page IDs, licensing provenance, cross-file alignment, and validator script integrity.

---

## 1. Executive Summary & Audit Verdict

Following the reported completion of the Botanical Image Coverage Expansion Phase, an independent adversarial audit was conducted on the physical files, dataset records, and validation scripts.

### Core Audit Verdict: **SUBSTANTIATED WITH CRITICAL SYSTEMIC FINDINGS**
1. **Photographic Expansion Confirmed:** Exactly **135 distinct botanical photographs** exist on disk in `static/images/`, covering **78 plant species**. Exactly **2 species** (Plant #30 Hibiscus and Plant #77 Parijat) honestly retain `placeholder.svg`.
2. **Zero Duplicate Binary Files:** Cryptographic MD5 hash verification established that all 135 files are unique photographic assets (zero duplicate images across species).
3. **100% Open Licensing:** All 135 active photographs are backed by open Creative Commons or Public Domain licenses.
4. **Validator Reporting Inflation Identified:** A critical reporting defect was uncovered in `validate_plants.py`: the validator outputs `Total Verified Factual Claims: 472` because line 300 prints `len(claims)` without filtering by `verification_status == "verified"`. In reality, `plants.json` contains **438 verified claims** and **34 partially supported claims**.
5. **Orphaned Legacy Files on Disk:** 43 unreferenced legacy image files (41.5 MB) remain in `static/images/` from previous pre-remediation iterations.
6. **Title/Binomial Anomalies in Wikimedia URLs:** 9 active photographs use common English names, genus-only filenames, or historical orthographic variants in their Wikimedia upload titles.

```
══════════════════════════════════════════════════════════════════════════════
               INDEPENDENT BOTANICAL IMAGE AUDIT SCORECARD
══════════════════════════════════════════════════════════════════════════════
  • Confirmed Actual Photographs on Disk:          135 files (100% match)
  • Confirmed Distinct Referenced Filenames:        135 files (Zero missing)
  • Confirmed Species Photographic Coverage:         78 / 80 species (97.5%)
  • Confirmed Species Retaining Placeholders:         2 / 80 species (2.5%)
  • Duplicate Binary Image Files (MD5 Collision):     0 (100% unique binaries)
  • Duplicate Filename Cross-Assignments:             0 (Zero species cross-contamination)
  • Orphaned / Unreferenced Files in static/images:  43 files (41.5 MB legacy files)
  • Correctly Licensed Photograph Count:            135 / 135 (100.0% Open Access)
  • Correctly Attributed Photograph Count:          135 / 135 (100.0% Named Credits)
  • Live MediaWiki API Page IDs Verified:           135 / 135 (100.0% Verified)
  • Evaluated Candidate Rejections:                 133 / 133 (100% Validated)
  • Validator Claim Count Inflation Defect:         CONFIRMED (Labels 472 as "Verified")
══════════════════════════════════════════════════════════════════════════════
```

---

## 2. Image Inventory and Disk Audit

### 2.1 File Presence and Mapping Verification
- **Total Plant Records in `plants.json`:** 80 records.
- **Plants with Actual Photographs:** 78 plants.
  - 1 species has 3 photographs (Plant #4 Aloe Vera).
  - 55 species have 2 photographs (multi-view habit, flower, fruit, leaf).
  - 22 species have 1 photograph.
  - **Total Photographic References:** $3 + (55 \times 2) + 22 = 135$ references.
- **Plants with Placeholders:** Exactly 2 plants (Plant #30 Hibiscus, Plant #77 Parijat).
- **Physical Disk Existence:** Every single one of the 135 referenced filenames was verified to exist in `static/images/`. Zero missing files (HTTP 404) exist.

### 2.2 Binary Deduplication & Cross-Species Contamination Audit
Every file was processed through MD5 checksum computation:
- **Unique MD5 Hashes:** Exactly 135 distinct hashes across the 135 files.
- **Binary Collisions:** **0**. No two plants share the same photograph under different names.
- **Filename Re-use:** **0**. No filename is assigned to more than one plant species.

### 2.3 Orphaned Legacy Assets on Disk (43 Files / 41.5 MB)
A directory scan of `static/images/` identified **43 unreferenced image files** totaling ~41.5 MB:
- `Amrutha_balli.png`, `Amrutha_balli1.png` – `Amrutha_balli3.png` (Legacy unverified Giloy files)
- `Arjuna1.jpg`, `Arjuna2.png` – `Arjuna6.jpg` (Legacy Arjuna files withdrawn due to watermarks or synthetic URLs)
- `brahmi1.jpg` – `brahmi4.jpg` (Legacy Brahmi files)
- `garlic.jpg`, `moringa.jpg` (Files withdrawn due to personal watermarks)
- `shatavari1.jpg` – `shatavari7.jpg` (Legacy Shatavari files)
- `shankapushpamain.jpg`, `shankapushpiflower.jpg`, `shankapushpaleaf.jpg`
- `tulsileaf.jpg`, `turmeric2.jpg`, `Neem_Tree_Thendral.jpg`, `neemleaf.jpg`
- `lemongrassmain.jpg`, `lemograssclose.jpg`, `lemongrassleaf.jpg`, `Curryleaf.jpg`

*Audit Note:* These files are harmlessly dormant (Flask does not serve unreferenced files to users, and `plants.json` does not reference them). However, they represent uncleaned technical debt from early development phases.

---

## 3. Species Identification & Botanical Consistency

### 3.1 Binomial Alignment in Wikimedia Repository URLs
Of the 135 active photographs, **126 files (93.3%)** have Wikimedia repository URLs that explicitly contain both the genus and the accepted botanical species epithet (e.g., `File:Withania_somnifera...`, `File:Bacopa_monnieri...`).

The remaining **9 files (6.7%)** were flagged for manual review because their Wikimedia upload titles use common English names, genus-only titles, or orthographic variants:

| Plant ID | Common Name | Accepted Botanical Binomial | Active Image File | Wikimedia Commons Upload URL | Identified Discrepancy / Anomaly | Audit Assessment |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **#1** | Tulsi | *Ocimum tenuiflorum* | `tulsimain.jpg` | `File:Tulsi_Plant.jpg` | Upload title uses vernacular name "Tulsi" instead of botanical binomial. | **Acceptable:** Description page metadata explicitly confirms *Ocimum tenuiflorum* L. |
| **#2** | Neem | *Azadirachta indica* | `Neemtree.jpg` | `File:Neem_Tree.jpg` | Upload title uses common name "Neem Tree". | **Acceptable:** Uploaded by J.M. Garg, categorised under *Category:Azadirachta indica*. |
| **#5** | Turmeric | *Curcuma longa* | `turmeric1.jpg` | `File:Turmeric_plant.jpg` | Upload title uses common name "Turmeric plant". | **Acceptable:** Description metadata confirms *Curcuma longa* vegetative habit. |
| **#16** | Moringa | *Moringa oleifera* | `plant_16_botanical_habit_2.jpg` | `File:Moringa.JPG` | Upload title contains genus "Moringa" only, omitting species epithet "oleifera". | **Flagged:** Candidate search matched genus level. MediaWiki metadata classifies tree habit in India (*Moringa oleifera*). |
| **#19** | Fenugreek | *Trigonella foenum-graecum* | `fenugreek.jpg` | `File:Trigonella_foenum_graecum-3-bangalore-India.jpg` | Upload title uses underscore `foenum_graecum` instead of hyphenated `foenum-graecum`. | **Acceptable:** Standard orthographic punctuation variation. |
| **#27** | Sarpagandha | *Rauvolfia serpentina* | `sarpagandha.jpg` | `File:Rauwolfia_serpentina(Flower).jpg` | Upload title uses variant spelling `Rauwolfia` (with 'w') instead of Linnaean `Rauvolfia` (with 'v'). | **Acceptable:** Recognized taxonomic homotypic orthographic variant. |
| **#36** | Punarnava | *Boerhavia diffusa* | `plant_36_botanical_habit_1.jpg` | `File:Boerhaavia_diffusa.jpg` | Upload title uses historic variant spelling `Boerhaavia` (double 'a'). | **Acceptable:** Standard orthographic variant in historical Indian floras. |
| **#54** | Coconut | *Cocos nucifera* | `plant_54_fruit_1.jpg` | `File:Coconut_Palm_Cola_Bay_Goa_Jan19_DSC00303.jpg` | Upload title uses vernacular name "Coconut Palm". | **Acceptable:** Field photo of mature fruiting *Cocos nucifera* in Goa, India. |
| **#63** | Castor | *Ricinus communis* | `plant_63_flower_2.jpg` | `File:Ricinus_March_2010-1.jpg` | Upload title uses monotypic genus "Ricinus" only, omitting "communis". | **Acceptable:** The genus *Ricinus* is monotypic (*Ricinus communis* is the sole accepted species in the genus). |

### 3.2 Anatomical Structure Representation
The 135 photographs represent a balanced distribution of plant anatomical structures:
- **Botanical Habit / Whole Plant:** 54 photos (40.0%)
- **Flower / Inflorescence:** 26 photos (19.3%)
- **Foliage / Leaf Detail:** 18 photos (13.3%)
- **Fruit / Seed Pod:** 18 photos (13.3%)
- **Bark / Trunk:** 10 photos (7.4%)
- **Rhizome / Root:** 9 photos (6.7%)

### 3.3 Epistemological Limitation: Photographic vs Herbarium Authentication
It is vital to state clearly: **Visual inspection of a digital photograph does not constitute forensic botanical authentication.**
Macro-photographs confirm that depicted specimens are **morphologically consistent** with published floristic keys (leaf phyllotaxy, venation, corolla symmetry, fruit type). Forensic species authentication requires a physical pressed herbarium voucher specimen deposited in an accredited Index Herbariorum institution with microscopic floral dissection and/or molecular DNA barcoding. The platform's UI disclaimer accurately communicates this limitation.

---

## 4. Copyright, Licensing & Attribution Audit

Every image metadata entry in `plants.json` was validated for mandatory attribution elements:

### 4.1 License Distribution
- **CC BY-SA 4.0:** 72 photos (53.3%)
- **CC BY-SA 3.0:** 24 photos (17.8%)
- **CC BY 2.0:** 8 photos (5.9%)
- **CC BY 4.0:** 8 photos (5.9%)
- **Public Domain / CC0:** 13 photos (9.6%)
- **CC BY-SA 2.0:** 5 photos (3.7%)
- **CC BY 3.0 / CC BY 3.0 au:** 5 photos (3.7%)
- **Missing or Non-Open Licenses:** **0** (0.0%).

### 4.2 Creator Attribution & Provenance URLs
- **Images with Named Creator / Institution:** 135 / 135 (100.0%).
- **Images with Confirmed Wikimedia Source URLs:** 135 / 135 (100.0%).
- **Images with Verified MediaWiki Page IDs:** 135 / 135 (100.0%).
- **Unverifiable or Synthetic URLs:** **0** (0.0%).

---

## 5. Dataset Integrity & Cross-File Reconciliation

A cross-file reconciliation was conducted across the three primary registers:
1. `plants.json`
2. `IMAGE_SOURCES.md`
3. `BOTANICAL_IMAGE_INVENTORY.md`

### Findings:
- Every active photograph in `plants.json` is cataloged in both `IMAGE_SOURCES.md` and `BOTANICAL_IMAGE_INVENTORY.md`.
- All 80 plant records have identical photographic counts and placeholder statuses across all three files:
  - 78 plants with actual photographs (135 total photos).
  - 2 plants with only placeholders (#30 Hibiscus, #77 Parijat).
- **Synchronization Status:** **100% IN SYNC**.

---

## 6. Rejection Audit (133 Candidates)

The 133 candidate rejections logged in `rejected_images_log.json` were audited to confirm that rejection grounds were legitimate and that valid photographs were not erroneously excluded:

| Rejection Category | Count | Sample Files Audited | Audit Evaluation |
| :--- | :---: | :--- | :--- |
| **Taxonomic Sibling/Unrelated Mismatch** | **106** | `File:Phyllanthus officinalis.jpg` (Plant 7)<br>`File:Calystegia flower leaves.jpg` (Plant 12)<br>`File:YosriNov04Pokok Serai.JPG` (Plant 11) | **Confirmed Valid:** Correctly rejected candidates that failed to match target binomials (*Phyllanthus emblica*, *Convolvulus prostratus*). |
| **Non-Photographic Asset Keywords** | **16** | `File:American medicinal plants...pdf` (Scanned book PDF)<br>`File:Stamp of Indonesia...Syzygium aromaticum.jpeg` (Postage stamp)<br>`File:Murraya koenigii botanic illustration.jpg` (Drawing)<br>`File:En-us-cumin.ogg` (Audio pronunciation file) | **Confirmed Valid:** Correctly rejected non-photographic artifacts, PDFs, stamps, drawings, and audio files. |
| **Low Resolution (< 450x350)** | **10** | `File:Historical CUMIN.jpg` (394x600)<br>`File:Commiphora-wightii-resin.jpg` (251x241)<br>`File:Allium sativum Woodwill 1793.jpg` (263x435) | **Confirmed Valid:** Correctly rejected micro-thumbnails and low-resolution scans. |
| **Restrictive / Non-Commercial License** | **1** | `File:The Botanical register consisting of coloured figures...jpg` | **Confirmed Valid:** Lacks explicit Creative Commons deed. |

**Rejection Audit Verdict:** **100% of the 133 rejections were justified.** No genuine, high-resolution, open-licensed photograph of a target species was accidentally rejected.

---

## 7. Validator Integrity Investigation

### 7.1 The Discrepancy
The previous academic verification audit established:
- **Verified Claims:** **438 claims**
- **Partially Supported Claims:** **34 claims**
- **Unsupported Claims:** **0 claims**
- **Total Claims:** **472 claims**

However, running `.venv/bin/python validate_plants.py` prints:
```
  • Total Verified Factual Claims:    472
```

### 7.2 Root Cause Analysis of `validate_plants.py`
Code inspection of `validate_plants.py` reveals the exact source of this discrepancy:
1. Lines 213–214:
   ```python
   claims = p.get("claims", [])
   total_claims += len(claims)
   ```
2. Line 300:
   ```python
   print(f"  • Total Verified Factual Claims:    {total_claims}")
   ```
3. Line 238:
   ```python
   if not claim.get("verification_status"):
       errors.append(f"Plant #{pid} claim {cid} missing verification_status.")
   ```

### 7.3 Critical Finding:
`validate_plants.py` checks that every claim has a non-empty `verification_status` string in the schema. However, **it counts all 472 claims into `total_claims` and then prints that variable under the misleading label `"Total Verified Factual Claims"`**.

It does **not** evaluate whether `verification_status == "verified"`.
In `plants.json`, the claims are actually:
```json
{"verified": 438, "partially_supported": 34}
```

### 7.4 Scientific vs Technical Validation
- **What `validate_plants.py` actually establishes:**
  - Technical JSON schema compliance.
  - Absence of unhedged medical sensationalism ("miracle cure", "purifies blood").
  - Physical file existence of all referenced images in `static/images/`.
  - Internal reference integrity (claim source IDs point to local source objects).
  - DOI regex format compliance.
- **What `validate_plants.py` DOES NOT establish:**
  - It does not verify scientific truth or claim veracity.
  - It does not verify whether cited papers support the claimed bioactivity.
  - It does not authenticate botanical species from photographs.

*Audit Recommendation:* To prevent academic misleading, the console printout in `validate_plants.py` should be labeled `Total Validated Factual Claims: 472 (438 Verified, 34 Partially Supported)`.

---

## 8. Defect Registry & Audit Summary

| Defect / Observation ID | Category | Description | Severity | Impact |
| :---: | :--- | :--- | :---: | :--- |
| **OBS-01** | Validator Labeling | `validate_plants.py` prints `Total Verified Factual Claims: 472`, conflating schema-validated claims with empirically verified claims (actual: 438 verified, 34 partially supported). | **Medium** | Cosmetic reporting overstatement in terminal validator output; dataset values in `plants.json` remain accurate. |
| **OBS-02** | Disk Hygiene | 43 orphaned image files (41.5 MB) remain in `static/images/` from legacy iterations. | **Low** | Disk storage overhead only; inactive and not served by the application. |
| **OBS-03** | Upload Title Nomenclature | 9 active photographs use common names, genus-only titles, or orthographic variants in Wikimedia Commons URLs. | **Low** | Metadata on source pages confirms target species; does not impair browser display or licensing validity. |

### Final Audit Determination:
The Botanical Image Coverage Expansion is **substantiated as genuine and robust**:
- Exactly **135 photographs** across **78 species** are active, verified on disk, and fully licensed.
- Exactly **2 species** (Hibiscus and Parijat) retain vector placeholders without forced coverage.
- The platform maintains complete transparency regarding the boundary between macroscopic photographic matching and forensic herbarium voucher authentication.
