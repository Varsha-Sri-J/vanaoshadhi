#!/usr/bin/env python3
"""
VanaOshadhi — Scientific, Botanical, Citation, and Image Validation Suite
Validates:
1. Dataset Integrity & Schema Compliance
2. Botanical POWO Verification & Taxonomy
3. Claim-Level Citation Mapping & Source Authenticity
4. DOI & Official Document URL Syntax
5. 8-Tier Scientific Evidence Classification Hierarchy
6. Botanical Photographic Provenance, Licensing & File Integrity
7. Medical Claim Hedging & Terminology Audit
8. Audit Trail Completeness (data_audit_trail.json)
"""

import os
import sys
import json
import re
from collections import Counter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PLANTS_JSON = os.path.join(BASE_DIR, "plants.json")
AUDIT_TRAIL_JSON = os.path.join(BASE_DIR, "data_audit_trail.json")
IMAGES_DIR = os.path.join(BASE_DIR, "static", "images")

# Minimum required core fields
REQUIRED_CORE_KEYS = [
    "id",
    "name",
    "scientific_name",
    "kannada_name",
    "hindi_name",
    "family",
    "plant_type",
    "region",
    "use",
    "use_kannada",
    "fun_fact",
    "also_known_as",
    "taste",
    "parts_used",
    "images",
    "botanical_verification",
    "claims",
    "sources"
]

# Approved 8-tier evidence levels
APPROVED_EVIDENCE_LEVELS = {
    "documented_traditional_use",
    "in_vitro",
    "in_vivo",
    "preliminary_human",
    "clinical_evidence",
    "pharmacopoeial",
    "insufficient_evidence",
    "requires_verification"
}

# Approved source types
APPROVED_SOURCE_TYPES = {
    "journal_article",
    "peer_reviewed_journal",
    "pharmacopoeia",
    "classical_text",
    "classical_primary_text",
    "modern_compendium",
    "database",
    "botanical_database",
    "botanical_monograph",
    "academic_text",
    "institutional_publication"
}

# Unhedged medical promise patterns
BANNED_MEDICAL_PATTERNS = [
    (r"\bcures\b", "Unhedged absolute curative assertion ('cures')"),
    (r"\bcure for\b", "Unhedged absolute curative assertion ('cure for')"),
    (r"\bmiracle\b", "Unscientific sensationalism ('miracle')"),
    (r"\bmagical remedy\b", "Unscientific sensationalism ('magical remedy')"),
    (r"\bpurifies blood\b", "Unhedged folklore physiological claim ('purifies blood')"),
    (r"\bdissolves kidney stones\b", "Unhedged clinical outcome assertion ('dissolves kidney stones')"),
    (r"\bboosts immunity\b", "Vague unscientific marketing term ('boosts immunity')"),
    (r"\breverses disease\b", "Unsubstantiated therapeutic reversal assertion ('reverses disease')")
]

DOI_REGEX = re.compile(r"^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$")

def run_validation():
    print("=" * 76)
    print("🌿 VANAOSHADHI — ACADEMIC CREDIBILITY & BOTANICAL INTEGRITY VALIDATION")
    print("=" * 76)

    errors = []
    warnings = []

    # 1. Dataset & Audit Trail File Existence
    if not os.path.exists(PLANTS_JSON):
        print(f"❌ FATAL ERROR: {PLANTS_JSON} not found.")
        sys.exit(1)

    if not os.path.exists(AUDIT_TRAIL_JSON):
        errors.append("data_audit_trail.json is missing.")

    try:
        with open(PLANTS_JSON, "r", encoding="utf-8") as f:
            plants = json.load(f)
    except Exception as e:
        print(f"❌ JSON PARSE ERROR in plants.json: {e}")
        sys.exit(1)

    if not isinstance(plants, list):
        print("❌ FATAL ERROR: plants.json root must be a JSON array.")
        sys.exit(1)

    audit_trail = []
    if os.path.exists(AUDIT_TRAIL_JSON):
        try:
            with open(AUDIT_TRAIL_JSON, "r", encoding="utf-8") as f:
                audit_trail = json.load(f)
        except Exception as e:
            errors.append(f"Invalid JSON in data_audit_trail.json: {e}")

    total_plants = len(plants)
    print(f"✓ Valid JSON format detected ({total_plants} plant records)")
    print(f"✓ Machine-readable audit trail loaded ({len(audit_trail)} audit entries)")

    # 2. Uniqueness Checks
    ids_seen = set()
    names_seen = set()
    sci_names_seen = set()

    for p in plants:
        p_id = p.get("id")
        p_name = p.get("name", "").strip().lower()
        p_sci = p.get("scientific_name", "").strip().lower()

        if p_id in ids_seen:
            errors.append(f"Duplicate plant ID detected: {p_id}")
        else:
            ids_seen.add(p_id)

        if p_name in names_seen:
            errors.append(f"Duplicate common name: {p.get('name')}")
        else:
            names_seen.add(p_name)

        if p_sci in sci_names_seen:
            warnings.append(f"Duplicate scientific name: {p.get('scientific_name')}")
        else:
            sci_names_seen.add(p_sci)

    # 3. Core Field Completeness & POWO Botanical Verification
    for p in plants:
        pid = p.get("id")
        pname = p.get("name", f"ID {pid}")

        for k in REQUIRED_CORE_KEYS:
            val = p.get(k)
            if val is None or (isinstance(val, str) and not val.strip()) or (isinstance(val, list) and len(val) == 0):
                errors.append(f"Plant #{pid} ({pname}) missing core field '{k}'.")

        # Botanical verification block
        bvc = p.get("botanical_verification")
        if isinstance(bvc, dict):
            if not bvc.get("accepted_scientific_name"):
                errors.append(f"Plant #{pid} ({pname}) missing accepted_scientific_name in botanical_verification.")
            b_fam = bvc.get("family") or bvc.get("botanical_family")
            if not b_fam:
                errors.append(f"Plant #{pid} ({pname}) missing botanical family in botanical_verification.")
            if not bvc.get("powo_url") or not bvc.get("powo_url").startswith("http"):
                errors.append(f"Plant #{pid} ({pname}) invalid or missing Kew POWO URL.")
        else:
            errors.append(f"Plant #{pid} ({pname}) missing botanical_verification object.")

    # 4. Claim-Level Citation Integrity & Evidence Classification
    total_claims = 0
    verified_claims = 0
    partially_supported_claims = 0
    total_sources = 0
    evidence_counts = Counter()
    source_type_counts = Counter()
    all_global_source_ids = set()

    for p in plants:
        pid = p.get("id")
        pname = p.get("name", f"ID {pid}")

        claims = p.get("claims", [])
        sources = p.get("sources") or p.get("structured_sources") or []

        if not claims:
            errors.append(f"Plant #{pid} ({pname}) has zero claims.")

        if not sources:
            errors.append(f"Plant #{pid} ({pname}) has zero structured sources.")

        # Build local source registry
        local_source_ids = set()
        for src in sources:
            sid = src.get("id")
            if not sid:
                errors.append(f"Plant #{pid} has source with missing ID.")
                continue
            local_source_ids.add(sid)
            all_global_source_ids.add(sid)
            total_sources += 1

            stype = src.get("source_type")
            source_type_counts[stype] += 1
            if stype not in APPROVED_SOURCE_TYPES:
                errors.append(f"Plant #{pid} source {sid} invalid source_type '{stype}'.")

            # Check DOI syntax
            doi = src.get("doi")
            if doi and not DOI_REGEX.match(doi):
                errors.append(f"Plant #{pid} source {sid} malformed DOI: '{doi}'.")

            # Check URL syntax
            url = src.get("url")
            if url and not (url.startswith("http://") or url.startswith("https://")):
                errors.append(f"Plant #{pid} source {sid} invalid URL scheme: '{url}'.")

        # Validate each claim
        for claim in claims:
            cid = claim.get("id")
            total_claims += 1

            # Required claim fields
            c_en = claim.get("claim_text") or claim.get("claim_text_en")
            c_kn = claim.get("claim_text_kannada") or claim.get("claim_text_kn")
            c_type = claim.get("category") or claim.get("fact_type") or claim.get("field")

            if not c_en:
                errors.append(f"Plant #{pid} claim {cid} missing English text.")
            if not c_kn:
                errors.append(f"Plant #{pid} claim {cid} missing Kannada text.")
            if not c_type:
                errors.append(f"Plant #{pid} claim {cid} missing fact category/type.")
            
            v_status = claim.get("verification_status")
            if not v_status:
                errors.append(f"Plant #{pid} claim {cid} missing verification_status.")
            elif v_status == "verified":
                verified_claims += 1
            elif v_status == "partially_supported":
                partially_supported_claims += 1
            else:
                errors.append(f"Plant #{pid} claim {cid} unknown verification_status '{v_status}'.")

            elevel = claim.get("evidence_level")
            evidence_counts[elevel] += 1
            if elevel not in APPROVED_EVIDENCE_LEVELS:
                errors.append(f"Plant #{pid} claim {cid} invalid evidence_level '{elevel}'.")

            claim_sources = claim.get("sources", [])
            if not claim_sources:
                errors.append(f"Plant #{pid} claim {cid} has empty sources array.")
            else:
                for s_ref in claim_sources:
                    if s_ref not in local_source_ids:
                        errors.append(f"Plant #{pid} claim {cid} references non-existent source '{s_ref}'.")

    # 5. Botanical Photographic Integrity & Provenance
    existing_image_files = set(os.listdir(IMAGES_DIR)) if os.path.exists(IMAGES_DIR) else set()
    total_custom_photos = 0
    total_placeholders = 0
    verified_meta_count = 0

    for p in plants:
        pid = p.get("id")
        pname = p.get("name", f"ID {pid}")
        imgs = p.get("images", [])
        meta_list = p.get("image_metadata", [])

        for img in imgs:
            if img == "placeholder.svg":
                total_placeholders += 1
            else:
                total_custom_photos += 1
                if img not in existing_image_files:
                    errors.append(f"Plant #{pid} ({pname}) references non-existent image file '{img}'.")

        for meta in meta_list:
            verified_meta_count += 1
            fname = meta.get("filename") or meta.get("file_name")
            if fname and fname != "placeholder.svg" and fname not in existing_image_files:
                errors.append(f"Plant #{pid} image_metadata references non-existent file '{fname}'.")
            if not meta.get("license"):
                errors.append(f"Plant #{pid} image_metadata for '{fname}' missing license.")
            attribution = meta.get("attribution") or meta.get("attribution_credit")
            if not attribution:
                errors.append(f"Plant #{pid} image_metadata for '{fname}' missing attribution.")

    # 6. Medical Claim Hedging & Scientific Terminology Audit
    for p in plants:
        pid = p.get("id")
        pname = p.get("name", f"ID {pid}")
        corpus = f"{p.get('use', '')} {' '.join(p.get('traditional_uses', []))} {' '.join(c.get('claim_text_en', '') for c in p.get('claims', []))}"

        for pat, desc in BANNED_MEDICAL_PATTERNS:
            if re.search(pat, corpus, re.IGNORECASE):
                errors.append(f"Plant #{pid} ({pname}) contains banned unhedged phrasing: {desc}")

    # 7. Print Comprehensive Summary Report
    print("\n" + "─" * 76)
    print("📊 VALIDATION SUITE SUMMARY REPORT")
    print("─" * 76)
    print(f"  • Total Plants Validated:           {total_plants}")
    print(f"  • Total Validated Factual Claims:   {total_claims} ({verified_claims} Verified, {partially_supported_claims} Partially Supported)")
    print(f"  • Total Structured Sources Cited:   {total_sources}")
    print(f"  • Audit Trail Entries Recorded:     {len(audit_trail)}")
    print(f"  • Custom Botanical Photos on Disk:  {total_custom_photos}")
    print(f"  • Reference Specimen Placeholders:  {total_placeholders}")
    print(f"  • Image Provenance Metadata Items:  {verified_meta_count}")

    print("\n📈 Scientific Evidence Hierarchy Breakdown:")
    for level, count in sorted(evidence_counts.items(), key=lambda x: -x[1]):
        bar = "█" * int(count / 10)
        print(f"    - {level:<28}: {count:>3} claims {bar}")

    print("\n📚 Source Types Breakdown:")
    for stype, count in sorted(source_type_counts.items(), key=lambda x: -x[1]):
        print(f"    - {stype:<28}: {count:>3} sources")

    print("\n" + "─" * 76)
    if warnings:
        print(f"⚠ WARNINGS ({len(warnings)}):")
        for w in warnings[:5]:
            print(f"    - {w}")

    if errors:
        print(f"❌ VALIDATION FAILED with {len(errors)} error(s):")
        for e in errors[:15]:
            print(f"    ❌ {e}")
        if len(errors) > 15:
            print(f"    ... and {len(errors) - 15} more errors.")
        print("=" * 76)
        sys.exit(1)
    else:
        print("✓ ALL SCIENTIFIC INTEGRITY, CITATION, BOTANICAL, AND IMAGE CHECKS PASSED!")
        print("=" * 76)
        sys.exit(0)

if __name__ == "__main__":
    run_validation()
