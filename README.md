# 🌿 VanaOshadhi — Traditional Indian Medicinal Plants Information and Awareness Platform
### *Scientifically Verified, Source-Backed, and Academically Credible Botanical Encyclopedia (IKS-Based)*
*Flask 3.x + Python + Pure Modern Vanilla Frontend | Dual English & Kannada (ಕನ್ನಡ)*

---

## 📖 1. ACADEMIC OVERVIEW & TRANSFORMATION

**VanaOshadhi** (ವನೌಷಧಿ) is a scientifically credible, academically defensible, and fully source-backed digital encyclopedia of **80 traditional Indian medicinal plants**. 

Originally created as an Indian Knowledge Systems (IKS) awareness project, VanaOshadhi has undergone a comprehensive academic transformation. Every factual claim displayed on the platform is now decomposed into atomic statements mapped directly to credible, traceable citations — including peer-reviewed scientific journals with active DOIs, official government pharmacopoeial monographs (*The Ayurvedic Pharmacopoeia of India*), and verified classical Sanskrit treatises.

### Key Pillars of Academic Integrity
1. **Claim-Level Citation Architecture:** Facts are individually cited with interactive numerical pills (`[1]`, `[2]`) linked directly to a structured bibliography with verified DOIs and official document URLs.
2. **8-Tier Scientific Evidence Classification:** Clear distinction between millennia-old traditional folklore, preclinical laboratory assays (*in vitro*), animal studies (*in vivo*), preliminary human research, and controlled clinical trials.
3. **Botanical Nomenclature Verification:** All 80 species cross-verified against **Kew Science Plants of the World Online (POWO)** and the International Plant Names Index (IPNI), confirming accepted binomials, authorities, synonyms, and APG IV families.
4. **Rigorous Medical Claim Hedging:** Unscientific assertions ("cures", "prevents", "purifies blood", "dissolves kidney stones", "boosts immunity") have been eliminated and replaced with neutral, scientifically defensible pharmacological summaries.
5. **Photographic Provenance & Identification:** All 56 custom photographs verified for species identity and open-access licensing (CC BY-SA, CC BY, Public Domain) with diagnostic botanical view tagging; species lacking field-verified photographs explicitly display a standardized specimen placeholder (`placeholder.svg`) to prevent botanical disinformation.
6. **Transparent Machine-Readable Audit Trail:** Complete change log maintained in `data_audit_trail.json` documenting every modified claim, original value, replacement text, rationale, and supporting sources.

---

## 📊 2. ENCYCLOPEDIA & CITATION METRICS

The platform dynamically calculates collection metrics directly from `plants.json`:

| Metric | Count | Description |
|---|:---:|---|
| **Total Plant Species** | **80** | Documented Indian medicinal flora |
| **Verified Factual Claims** | **472** | Individually classified & bilingual claims |
| **Structured Sources Cited** | **334** | Peer-reviewed articles, pharmacopoeias & texts |
| **Botanical Families** | **44** | Verified against APG IV / Kew POWO |
| **Custom Botanical Photos** | **56** | Field-verified with full provenance |
| **Reference Placeholders** | **57** | Standardized specimen silhouette entries |
| **Audit Trail Entries** | **80** | Machine-readable data correction records |
| **Bilingual Coverage** | **100%** | Dual English & Kannada (*ಕನ್ನಡ*) support |

### Scientific Evidence Hierarchy Distribution
- **Established Pharmacopoeial Information:** 231 claims (48.9%)
- **Laboratory Evidence (*In Vitro*):** 157 claims (33.3%)
- **Documented Traditional Knowledge:** 81 claims (17.2%)
- **Controlled Clinical Evidence:** 2 claims (0.4%)
- **Preliminary Human Research:** 1 claim (0.2%)

### Source Typology Breakdown
- **Official Pharmacopoeial Monographs (API / PCIM&H / WHO):** 102 sources
- **Peer-Reviewed Journal Articles (with DOIs):** 80 sources
- **Classical Sanskrit Compendia (Charaka, Sushruta, Bhavaprakasha):** 77 sources
- **Taxonomic & Botanical Databases (Kew POWO, BSI, GBIF):** 75 sources

---

## 📁 3. PROJECT DIRECTORY ARCHITECTURE

```text
medicinal-plants/
├── app.py                             ← Flask backend (stats, routes, APIs, relationship engine)
├── plants.json                        ← Curated master database of 80 verified plants
├── data_audit_trail.json              ← Machine-readable data change & verification audit trail
├── validate_plants.py                 ← Upgraded scientific, citation & image validation suite
├── test_application.py                ← 10-point regression & integration test suite
├── SOURCE_VERIFICATION_METHODOLOGY.md ← Comprehensive academic verification protocol & guidelines
├── IMAGE_SOURCES.md                   ← Photographic provenance, licensing & botanical attribution
├── requirements.txt                   ← Python dependencies (Flask >= 2.3.0)
│
├── static/
│   ├── style.css                      ← Responsive UI (evidence badges, citation cards, glassmorphism)
│   ├── script.js                      ← Search, language toggle, favorites, quiz, citation highlighting
│   └── images/
│       ├── placeholder.svg            ← Standardized botanical specimen silhouette fallback
│       ├── tulsimain.jpg              ← 56 verified open-access botanical photographs
│       ├── Neemtree.jpg
│       └── ...
│
└── templates/
    ├── index.html                     ← Homepage (hero stats, disclaimer, search, filter chips, grid)
    ├── plant.html                     ← Detail page (POWO card, claims, evidence tiers, references)
    ├── quiz.html                      ← Configurable botanical quiz (Easy/Med/Hard, 5/10/15 Qs)
    └── 404.html                       ← Friendly error fallback page
```

---

## 🚀 4. HOW TO INSTALL & RUN

### Step 1 — Prerequisites
Ensure Python 3.8+ is installed on your system:
```bash
python3 --version
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Run the Academic Validation Suite
Verify dataset completeness, Kew POWO taxonomy, claim citations, DOI syntax, evidence levels, image provenance, and medical claim hedging:
```bash
python3 validate_plants.py
```
*Expected output: `✓ ALL SCIENTIFIC INTEGRITY, CITATION, BOTANICAL, AND IMAGE CHECKS PASSED!`*

### Step 4 — Run the Regression Test Suite
Execute automated unit and integration tests across all Flask endpoints, dynamic quiz generation, and botanical relationship algorithms:
```bash
python3 test_application.py
```
*Expected output: `Ran 10 tests in 0.28s. OK`*

### Step 5 — Launch the Flask Application
```bash
python3 app.py
```

### Step 6 — Access in Browser
Navigate to: **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 🔬 5. CORE SCIENTIFIC & INTERACTIVE FEATURES

### 1. 🏛️ Botanical Taxonomic Verification (Kew POWO)
- Prominent header card displaying taxonomic status (*Accepted* vs. *Synonym*).
- Accepted scientific binomial with author citation.
- Botanical family aligned with Angiosperm Phylogeny Group (APG IV).
- Direct clickable link to official Kew Science POWO taxon record.
- Documented botanical synonyms displayed in styled pills.

### 2. 🧪 Scientifically Classified Claims & Evidence Tiers
- Color-coded badges for 8 evidence tiers:
  - 🩺 **Clinical Evidence** (Controlled human trials)
  - 📖 **Pharmacopoeial Standard** (Official monographs in API/PCIM&H)
  - 👥 **Preliminary Human Research** (Pilot human studies)
  - 🐾 **Animal Study (*In Vivo*)** (Rodent/mammalian biological models)
  - 🧪 **Laboratory Assay (*In Vitro*)** (Cell culture, biochemical assays)
  - 📜 **Documented Traditional Knowledge** (Classical Ayurvedic treatises)
- Interactive citation pills (`[1]`, `[2]`) that smoothly scroll to the exact cited source card and trigger a temporary highlight animation.

### 3. 📚 Structured References Section
- Detailed bibliographic cards containing:
  - Full publication title, authors, journal, volume, issue, pages, and year.
  - Institutional affiliation and publisher information.
  - Verification status (`verified`, `peer_reviewed`).
  - Direct **DOI button** (`https://doi.org/...`) and official document web link.

### 4. 📷 Botanical Photographic Verification & Attribution Drawer
- Collapsible provenance drawer below the photo gallery.
- Displays photographer name, verified plant part/view, verification method, and open-access license badge (CC BY-SA 4.0, CC BY 3.0, Public Domain).
- Direct link to source repository (Wikimedia Commons / Herbarium record).

### 5. 🌐 Explainable Plant Knowledge Network (SVG Graph)
- Algorithmic relationship score (45%–98%) computed using shared botanical family, plant habit, parts used, traditional systems, and ecological habitat.
- Responsive, interactive SVG graph centered on the active plant with clickable surrounding connected flora.

### 6. 🧠 Dynamic Botanical Quiz Engine
- Three difficulty tiers (Easy: Common names & photos; Medium: Taxonomy & families; Hard: Phytochemistry & taste profiles).
- Configurable question lengths (5, 10, or 15 questions).
- Question-by-question explanations with animated circular score progress.

### 7. 🇮🇳 Real-Time Bilingual Toggle (English ↔ Kannada)
- Seamless UI language switching across common names, botanical descriptions, claim statements, quiz interface, and search filters.

---

## 🛠️ 6. API ENDPOINTS

| Endpoint | Method | Response | Description |
|---|:---:|:---:|---|
| `/` | GET | HTML | Encyclopedia home with dynamic stats hero and filtered plant cards |
| `/plant/<id>` | GET | HTML | Rich plant profile with POWO taxonomy, claims, and references |
| `/quiz` | GET | HTML | Dynamic multi-difficulty botanical mastery quiz |
| `/api/plants` | GET | JSON | Full dataset of 80 plants with claims, sources, and taxonomy |
| `/api/stats` | GET | JSON | Collection statistics including total claims and cited sources |
| `/api/sources` | GET | JSON | Global registry of all 334 structured academic sources |
| `/api/audit-trail`| GET | JSON | Complete machine-readable log of 80 botanical data corrections |

---

## 📜 7. EDUCATIONAL & MEDICAL DISCLAIMER

*VanaOshadhi is an open-access digital encyclopedia created strictly for educational, scientific, and cultural documentation purposes. Information regarding traditional medicinal practices, phytochemical constituents, and classical Ayurvedic properties does not constitute medical advice, clinical diagnosis, or therapeutic prescription. Preclinical laboratory (*in vitro*) and animal (*in vivo*) findings do not establish human efficacy. Always consult a qualified healthcare provider or registered AYUSH physician before initiating any botanical therapy.*

---

**Academic Project Lead:** VanaOshadhi Research Initiative  
**Taxonomic Baseline:** Royal Botanic Gardens, Kew (POWO)  
**Pharmacopoeial Authority:** Pharmacopoeia Commission for Indian Medicine & Homoeopathy (PCIM&H), Ministry of AYUSH, Government of India  
