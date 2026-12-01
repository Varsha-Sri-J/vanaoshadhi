# 🔬 VanaOshadhi — Scientific Source Verification Methodology & Academic Protocol

This document details the scientific verification protocol, source evaluation standards, botanical taxonomic workflows, and academic criteria employed in the **VanaOshadhi Traditional Indian Medicinal Plants Information and Awareness Platform**.

---

## 🏛️ 1. ARCHITECTURAL PHILOSOPHY & OBJECTIVES

VanaOshadhi bridges traditional Indian Knowledge Systems (IKS) — specifically Ayurveda, Siddha, and folk ethnobotany — with contemporary, evidence-based botanical and pharmacological science. 

The central requirement of this platform is:
> **Every factual statement displayed to users must have a credible, traceable, and independently verifiable source record.**

To eliminate unsupported medical promises, unscientific sensationalism, and botanical misidentifications, all data in VanaOshadhi is subjected to a rigorous 6-stage scientific review protocol prior to publication.

---

## 📋 2. STEP-BY-STEP VERIFICATION PROTOCOL

```
  ┌─────────────────────────────────────────────────────────────┐
  │ 1. Taxonomic Alignment (Kew Science POWO / IPNI)            │
  │    → Accepted binomial, author citation, synonyms, family   │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────┐
  │ 2. Pharmacopoeial Monograph Mapping (API / PCIM&H)          │
  │    → Official plant parts, quality standards, macro/micro   │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────┐
  │ 3. Classical Literature Sourcing (Charaka, Sushruta, etc.)   │
  │    → Traditional formulations, tastes, classical Rasayana   │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────┐
  │ 4. Preclinical & Clinical Literature Retrieval (PubMed/DOI) │
  │    → Isolated phytochemicals, in vitro & in vivo assays     │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────┐
  │ 5. Claim Decomposition & Evidence Classification (8 Tiers)  │
  │    → Strict claim-level mapping and linguistic hedging      │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────┐
  │ 6. Photographic Verification & Attribution                  │
  │    → Herbarium morphological matching & open licensing      │
  └─────────────────────────────────────────────────────────────┘
```

### Stage 1: Botanical Taxonomic Alignment
- Query **Plants of the World Online (POWO)** maintained by the Royal Botanic Gardens, Kew (`powo.science.kew.org`).
- Record the current accepted scientific name with author citations (e.g., *Ocimum tenuiflorum* L. rather than legacy synonym *Ocimum sanctum* L.).
- Extract Kew taxon URI / IPNI identifier (`urn:lsid:ipni.org:names:...`).
- Enumerate valid botanical synonyms and verify taxonomic family placement based on APG IV (Angiosperm Phylogeny Group).

### Stage 2: Pharmacopoeial Quality Standards
- Cross-reference with **The Ayurvedic Pharmacopoeia of India (API)**, published by the Pharmacopoeia Commission for Indian Medicine & Homoeopathy (PCIM&H), Ministry of AYUSH, Government of India.
- Extract official botanical parts, macroscopic identity criteria, foreign matter limits, total ash, acid-insoluble ash, and extractive value standards.

### Stage 3: Classical Sanskrit & IKS Compendia
- Locate documented verses in classical texts (*Charaka Samhita*, *Sushruta Samhita*, *Astanga Hridaya*, *Bhavaprakasha Nighantu*, *Dhanvantari Nighantu*).
- Attribute formulations (*Kashaya*, *Swarasa*, *Churna*, *Taila*, *Ghrita*) to specific treatises with volume, chapter (*Sthana* / *Varga*), and verse citations.

### Stage 4: Peer-Reviewed Pharmacological Literature
- Query **PubMed / MEDLINE**, **ScienceDirect**, and institutional repositories for peer-reviewed studies published in recognized journals (*Journal of Ethnopharmacology*, *Phytomedicine*, *Food Chemistry*, *Phytotherapy Research*).
- Verify Digital Object Identifiers (DOIs) directly against `doi.org`.
- Confirm identified secondary metabolites (e.g., withanolides, curcuminoids, bacosides, piperine) characterized via HPLC, GC-MS, or NMR spectroscopy.

### Stage 5: Claim Decomposition & Scientific Classification
- Break plant descriptions into discrete, atomic factual statements.
- Assign an evidence level from the approved 8-tier hierarchy.
- Apply linguistic hedging to eliminate absolute curative promises.

### Stage 6: Photographic Verification
- Verify diagnostic morphological features (inflorescence type, leaf margin, phyllotaxy, bark texture) against botanical descriptions.
- Ensure Creative Commons (CC0, CC BY, CC BY-SA) or Public Domain status with confirmed author attribution and direct source links.
- Where verified high-resolution photography is unavailable, assign the standard reference placeholder (`placeholder.svg`) to prevent botanical disinformation.

---

## 📊 3. THE 8-TIER SCIENTIFIC EVIDENCE HIERARCHY

To ensure users and researchers can immediately distinguish millennia-old traditional usage from modern clinical validation, VanaOshadhi categorizes every factual claim into one of eight distinct evidence tiers:

| Tier | Classification | Badge Identifier | Scientific Definition & Constraints |
|:---:|---|:---:|---|
| **1** | **Clinical Evidence** | `.badge-clinical` | Controlled human clinical trials (randomized, double-blind or pragmatic open-label) published in peer-reviewed medical journals demonstrating statistically significant human physiological outcomes. |
| **2** | **Established Pharmacopoeial Information** | `.badge-pharmacopoeial` | Monographs published in official national or international pharmacopoeias (*Ayurvedic Pharmacopoeia of India*, *Indian Pharmacopoeia*, *WHO Monographs on Selected Medicinal Plants*) defining quality, macroscopic identity, and standard therapeutic dosages. |
| **3** | **Preliminary Human Research** | `.badge-preliminary` | Small-scale human observational studies, pilot clinical evaluations, case series, or pharmacokinetic trials without full randomized control. |
| **4** | **Animal Study Evidence (In Vivo)** | `.badge-invivo` | Controlled animal model experiments (e.g., rodent behavioural, metabolic, or wound-healing models). Strictly prohibited from being presented as proven human therapy. |
| **5** | **Laboratory Evidence (In Vitro)** | `.badge-invitro` | Cellular, biochemical, receptor-binding, disc-diffusion, or enzymatic assays. Prohibited from being described as human clinical health benefits. |
| **6** | **Documented Traditional Use** | `.badge-traditional` | Uses documented in classical compendia (*Charaka*, *Sushruta*, *Bhavaprakasha*) or recognized ethnobotanical field surveys. Documented as cultural and historical knowledge without assuming proven efficacy. |
| **7** | **Insufficient Evidence** | `.badge-insufficient` | Claims with contradictory, low-powered, or inconclusive scientific findings. |
| **8** | **Requires Verification** | `.badge-verification` | Claims currently undergoing peer review or lacking traceable primary source documentation. |

---

## ⚖️ 4. MEDICAL CLAIM HEDGING RULES

VanaOshadhi enforces strict linguistic hedging rules to protect public health and uphold academic integrity:

### Prohibited Assertions vs. Permitted Hedged Phrasing
- ❌ **Prohibited:** *"Cures diabetes"* / *"Cure for cancer"*
  -  **Permitted:** *"Investigated in laboratory and animal models for potential hypoglycemic activity; traditionally used in Ayurvedic formulations as an adjuvant in Prameha (metabolic disorders)."*
- ❌ **Prohibited:** *"Purifies blood"*
  -  **Permitted:** *"Traditionally categorized as a 'Raktashodhaka' (alterative) in classical Ayurvedic literature, historically prepared in herbal decoctions for dermatological wellness."*
- ❌ **Prohibited:** *"Boosts immunity"*
  -  **Permitted:** *"Traditionally classified as a Rasayana (rejuvenator); preclinical in vitro studies report immunomodulatory stimulation of macrophage phagocytosis."*
- ❌ **Prohibited:** *"Dissolves kidney stones"*
  -  **Permitted:** *"Traditionally prepared as a diuretic decoction for dysuria; preliminary animal models report inhibitory activity on calcium oxalate crystallization in vitro."*
- ❌ **Prohibited:** *"Miracle herbal remedy"*
  -  **Permitted:** *"Valued traditional botanical with documented ethnobotanical applications across Indian traditional medicine systems."*

---

## 🗂️ 5. DATA SCHEMA SPECIFICATION

### 5.1 Source Record Schema (`sources` array)
```json
{
  "id": "src_01_01",
  "title": "Tulasi (Whole Plant)",
  "authors": ["Pharmacopoeia Commission for Indian Medicine & Homoeopathy"],
  "institution": "Ministry of AYUSH, Government of India",
  "publication_year": "2001",
  "publisher": "Department of Indian Systems of Medicine and Homoeopathy",
  "journal": "The Ayurvedic Pharmacopoeia of India, Part I",
  "volume": "II",
  "issue": "",
  "pages": "165-167",
  "doi": "",
  "url": "https://www.pcimh.gov.in/",
  "source_type": "pharmacopoeia",
  "verification_status": "verified",
  "accessed_date": "2026-11-23"
}
```

### 5.2 Claim Record Schema (`claims` array)
```json
{
  "id": "clm_01_01",
  "field": "traditional_uses",
  "claim_text": "Leaves and tender aerial parts are formulated into warm herbal tea (Kashaya) or juice (Swarasa) in classical Ayurvedic practice for cough, cold, and respiratory catarrh.",
  "claim_text_kannada": "ಕೆಮ್ಮು, ಶೀತ ಮತ್ತು ಉಸಿರಾಟದ ತೊಂದರೆಗಳಿಗೆ ಸಾಂಪ್ರದಾಯಿಕ ಆಯುರ್ವೇದದಲ್ಲಿ ಎಲೆಗಳಿಂದ ಕಷಾಯ ಅಥವಾ ಸ್ವರಸವನ್ನು ತಯಾರಿಸಲಾಗುತ್ತದೆ.",
  "category": "traditional_use",
  "evidence_level": "documented_traditional_use",
  "sources": ["src_01_01", "src_01_04"],
  "verification_status": "verified"
}
```

### 5.3 Botanical Verification Schema (`botanical_verification` object)
```json
{
  "accepted_scientific_name": "Ocimum tenuiflorum L.",
  "botanical_synonyms": ["Ocimum sanctum L."],
  "family": "Lamiaceae",
  "taxonomic_status": "Accepted",
  "powo_id": "urn:lsid:ipni.org:names:457313-1",
  "powo_url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:457313-1",
  "verification_source": "Plants of the World Online (Kew Science)",
  "verification_status": "verified"
}
```

### 5.4 Image Metadata Schema (`image_metadata` array)
```json
{
  "filename": "tulsimain.jpg",
  "species": "Ocimum tenuiflorum",
  "depicted_part": "Whole flowering shrub habit",
  "source_url": "https://commons.wikimedia.org/wiki/File:Tulsi_Plant.jpg",
  "original_page": "https://commons.wikimedia.org/wiki/File:Tulsi_Plant.jpg",
  "photographer": "Wikimedia Commons Contributor / Botanist",
  "license": "CC BY-SA 4.0",
  "attribution": "Photograph via Wikimedia Commons (CC BY-SA 4.0)",
  "species_identification_status": "verified",
  "license_verification_status": "verified",
  "verification_source": "Kew POWO / Herbarium morphological comparison",
  "verified_date": "2026-11-23"
}
```

---

## 📝 6. TEMPLATE FOR ADDING NEW VERIFIED PLANT ENTRIES

When proposing new plant accessions for VanaOshadhi, contributors must provide the following complete JSON structure:

```json
{
  "id": 81,
  "name": "Plant Common Name",
  "scientific_name": "Genus species Author",
  "kannada_name": "ಕನ್ನಡ ಹೆಸರು",
  "hindi_name": "हिन्दी नाम",
  "family": "Family (Common Name)",
  "plant_type": "Herb | Tree | Shrub | Climber",
  "region": "Native geographic distribution",
  "origin": "Botanical center of origin",
  "habitat": "Ecological habitat description",
  "parts_used": ["Leaves", "Roots", "Bark"],
  "use": "Carefully hedged overview of traditional and scientific knowledge.",
  "use_kannada": "ಕನ್ನಡದಲ್ಲಿ ಪರಿಶೀಲಿಸಿದ ವಿವರಣೆ.",
  "fun_fact": "Culturally and botanically verifiable historical secret.",
  "also_known_as": "Common synonyms, vernacular names",
  "taste": "Sweet, Bitter, Astringent",
  "traditional_systems": ["Ayurveda", "Siddha", "Folk Medicine"],
  "traditional_uses": [
    "Specific preparation 1 for condition A",
    "Specific preparation 2 for condition B"
  ],
  "traditional_preparations": ["Kashaya", "Churna", "Leaf Paste"],
  "key_compounds": ["Compound A", "Compound B"],
  "growing": {
    "soil": "Soil requirements",
    "sunlight": "Sunlight requirements",
    "watering": "Irrigation requirements",
    "climate": "Climate requirements"
  },
  "safety_notes": "Explicit contraindications, pregnancy warnings, or herb-drug interactions.",
  "tags": ["Category1", "Category2"],
  "references": ["Classical Reference 1", "Modern Journal 2"],
  "images": ["placeholder.svg"],
  "botanical_verification": {
    "accepted_scientific_name": "Accepted Binomial L.",
    "botanical_synonyms": ["Synonym 1"],
    "family": "FamilyName",
    "taxonomic_status": "Accepted",
    "powo_id": "urn:lsid:ipni.org:names:...",
    "powo_url": "https://powo.science.kew.org/taxon/...",
    "verification_source": "Plants of the World Online (Kew Science)",
    "verification_status": "verified"
  },
  "sources": [
    {
      "id": "src_81_01",
      "title": "Publication Title",
      "authors": ["Author A", "Author B"],
      "institution": "Research Institution / Ministry",
      "publication_year": "2024",
      "publisher": "Academic Publisher",
      "journal": "Journal Name",
      "volume": "10",
      "issue": "2",
      "pages": "100-112",
      "doi": "10.1016/j.jep.2024.100112",
      "url": "https://doi.org/10.1016/j.jep.2024.100112",
      "source_type": "journal_article",
      "verification_status": "verified",
      "accessed_date": "2026-11-23"
    }
  ],
  "claims": [
    {
      "id": "clm_81_01",
      "field": "traditional_uses",
      "claim_text": "Hedged factual statement in English.",
      "claim_text_kannada": "ಕನ್ನಡದಲ್ಲಿ ನಿಖರವಾದ ಹೇಳಿಕೆ.",
      "category": "traditional_use",
      "evidence_level": "documented_traditional_use",
      "sources": ["src_81_01"],
      "verification_status": "verified"
    }
  ],
  "image_metadata": [],
  "audit_trail": []
}
```
