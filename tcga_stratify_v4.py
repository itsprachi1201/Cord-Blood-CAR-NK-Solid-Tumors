# tcga_stratify_v4.py — Empirical 4-Archetype Stratification of TCGA-BRCA (n = 1,100)
import requests
import pandas as pd
import numpy as np

STUDY_ID = "brca_tcga"
PROFILE_ID = "brca_tcga_rna_seq_v2_mrna_median_Zscores"
SAMPLE_LIST_ID = "brca_tcga_rna_seq_v2_mrna"

GENES = [
    "COL1A1", "LOX", "LOXL2", "FAP",          # Layer 3: Physical Stroma
    "TGFB1", "CD274",                         # Layer 2: Chemical Suppression
    "CXCL9", "CXCL10", "CCL5",                # Homing Chemokine Axis
    "KLRC1", "FCGR3A", "GZMB", "PRF1"         # Layer 1: NK Effector & Checkpoint
]

base = "https://www.cbioportal.org/api"

# 1. Fetch Entrez IDs
entrez_map = {}
for g in GENES:
    r = requests.get(f"{base}/genes/{g}").json()
    entrez_map[r["entrezGeneId"]] = g

# 2. Fetch sample IDs
samples = requests.get(f"{base}/sample-lists/{SAMPLE_LIST_ID}/sample-ids").json()

# 3. Query mRNA z-scores
payload = {
    "entrezGeneIds": list(entrez_map.keys()),
    "sampleIds": samples
}
resp = requests.post(
    f"{base}/molecular-profiles/{PROFILE_ID}/molecular-data/fetch",
    json=payload
).json()

rows = [{"sampleId": d["sampleId"], "gene": entrez_map[d["entrezGeneId"]], "z": d["value"]} for d in resp]
df = pd.DataFrame(rows).pivot(index="sampleId", columns="gene", values="z").dropna()

# Compute composite pathway indices
df["Stroma_Score"] = df[["COL1A1", "LOXL2", "FAP"]].mean(axis=1)
df["Homing_Score"] = df[["CXCL9", "CXCL10", "CCL5"]].mean(axis=1)
df["Checkpoint_Score"] = df[["CD274", "KLRC1"]].mean(axis=1)

# Classify each patient into 4 translational TME resistance archetypes
def classify_tme(row):
    if row["Stroma_Score"] > 0.35 and row["TGFB1"] > 0.25:
        return "1. Stroma-Locked & TGF-b1 Coupled"
    elif row["Homing_Score"] < -0.25:
        return "2. Chemokine-Desert (Poor Homing)"
    elif row["Checkpoint_Score"] > 0.35:
        return "3. Hot / Checkpoint-Exhausted"
    else:
        return "4. Low-Barrier / Permissive TME"

df["TME_Archetype"] = df.apply(classify_tme, axis=1)

summary = df.groupby("TME_Archetype").agg(
    Patients=("COL1A1", "count"),
    Pct=("COL1A1", lambda x: round(100 * len(x) / len(df), 1)),
    Med_COL1A1=("COL1A1", "median"),
    Med_TGFB1=("TGFB1", "median"),
    Med_CXCL9=("CXCL9", "median"),
    Med_CD274=("CD274", "median"),
    Med_KLRC1=("KLRC1", "median")
).round(2)

print(f"Total Complete TCGA-BRCA Profiles: {len(df)}")
print(summary.to_string())
df.to_csv("tcga_brca_tme_archetypes.csv")
