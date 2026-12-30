# Structural mapping of cancer-patient-reported PPP2R1B variants in the PP2A holoenzyme

## Project question

Where do selected PPP2R1B amino-acid variants reported in cancer patients occur in the experimentally determined human PP2A holoenzyme structure, and what structural context and previously published functional evidence are available for those positions?

## Target and structural data

- **Gene:** `PPP2R1B`
- **Protein:** protein phosphatase 2A 65 kDa regulatory subunit A beta isoform (PP2A Aβ scaffold)
- **UniProt accession:** [P30154](https://www.uniprot.org/uniprotkb/P30154/entry)
- **Structure:** [RCSB PDB 9MF5](https://www.rcsb.org/structure/9MF5)
- **Experimental method:** cryo-electron microscopy
- **Resolution:** 3.20 Å
- **Complex:** PP2A Aβ–B56γ–Cα heterotrimer
- **Chains:** A = PPP2R1B; B = PPP2R5C/B56γ; C = PPP2CA/catalytic Cα

The coordinate file is `data/9MF5.pdb`. Chain A is the target. The full PPP2R1B sequence has 601 amino acids; residues 1–24 are not modelled in the deposited coordinates. All ten selected mutation positions are represented in chain A and the reference amino-acid identities were checked against the PDB file.

## Variant data and evidence standard

The starting dataset consists of 13 natural-variant records displayed in UniProt P30154, each described as having been reported in a cancer patient or cancer specimen. The ten-variant structural panel includes P65S, G90D, L101P, K343E, S365P, V448A, V498E, V500G, D504G and V545A. G8R and G15A were excluded because their residues are not modelled in 9MF5. L499I was excluded only to limit the panel to ten variants; this does not imply that it is benign or unimportant.

**Terminology:** “reported in a cancer patient” is not the same as “pathogenic” or “causal.” UniProt patient-context annotations do not, by themselves, demonstrate causality. The report therefore separates (i) database observation, (ii) previous experimental evidence, and (iii) structural hypotheses from this project.

## Methods

1. Retrieved the human PPP2R1B/PP2A Aβ structure from RCSB PDB entry 9MF5.
2. Transcribed the 13 natural-variant features displayed in UniProt P30154 and selected ten positions represented in chain A.
3. Checked each reference amino acid and residue number against chain A in the downloaded PDB file.
4. Visualised the PP2A complex in the RCSB Mol* viewer and highlighted selected PPP2R1B positions.
5. Calculated residue solvent-accessible surface area (SASA) using Biopython Shrake–Rupley (200 points; 1.4 Å probe radius) with the full deposited complex present.
6. Calculated minimum Euclidean heavy-atom distances from each selected chain-A residue to chains B and C.
7. Compared the structural observations with previously published functional studies. No new mutant structures or experiments were generated.

## Results

All ten selected variants (P65S, G90D, L101P, K343E, S365P, V448A, V498E, V500G, D504G and V545A) are represented in chain A of PDB 9MF5, and their reference amino-acid identities match the deposited wild-type sequence. The selected positions span HEAT repeats 2, 3, 9, 11, 13 and 14. The complete solvent-accessible surface area (SASA) and partner-chain distance measurements are provided in `results/PPP2R1B_mutation_structural_results_AUDITED.csv`.

Calculated residue SASA values range from 0.0 Å² for L101P and S365P to 107.6 Å² for V500G. These values describe the reference residues in the deposited wild-type complex, not mutant proteins.

Two notable coordinate-based observations are:

- **D504G (position 504):** the reference D504 residue is 6.55 Å from catalytic chain C. This indicates proximity but is outside the 4.5 Å direct-contact cutoff used here.
- **V545A (position 545):** the reference V545 residue is 3.67 Å from catalytic chain C, making it the closest selected position to this partner chain. This is geometric proximity; it does not demonstrate that V545A disrupts holoenzyme assembly.

Previously published functional findings exist for several selected substitutions. Sablina et al. (2007) reported reduced mutant-associated phosphatase activity for P65S, K343E, D504G and V545A, and no detectable Aβ-attributable phosphatase activity in cells expressing L101P and V448A. V448A is included in this project’s ten-variant panel; these are previously published findings, not new discoveries from this project. Esplin et al. (2006) reported reduced B56γ binding for G90D while PR72 binding was retained. S365P, V498E and V500G were reported in colorectal cancer material; a later review listed their functional consequences as unknown.

These results combine structural measurements from the wild-type 9MF5 complex with previously published experimental evidence. They do not establish that the variants caused cancer, prove clinical pathogenicity, or demonstrate mutation-induced structural disruption. No mutant modelling or experimental validation was performed in this project.
## Figures

See `figures/Figure_Captions.md` for full captions and colour key.

- `figures/Figure1_Overall_PP2A_Complex.png` — overall heterotrimer view.
- `figures/Figure2_Selected_PPP2R1B_Region.png` — close-up view of selected mutation-bearing region(s).
- `figures/Figure3_Interface_Oriented_View.png` — interface-oriented view of selected residues and neighbouring subunits.

The Mol* images show selected residues in yellow. Residue numbers are supplied in the results table rather than being individually labelled on every image.

## Interpretation and limitations

- The work maps variants reported in cancer patients; it does not prove that they caused cancer or are clinically pathogenic.
- The 9MF5 structure is a 3.20 Å cryo-EM model. Side-chain-level mechanistic claims should be cautious.
- Residues 1–24 are absent from the chain-A coordinate model; G8R and G15A therefore cannot be visualised in this structure.
- SASA and distances describe the deposited wild-type reference complex, not mutant proteins.
- Close distance indicates geometric proximity only; it does not by itself prove a functional contact or mutation-induced disruption.
- Several variants have previously published functional evidence. Such evidence is summarised separately from new structural observations.
- No mutant modelling, molecular docking, molecular dynamics, biochemical assays, or cell-based validation were performed in this project.
- This is a structural-mapping and evidence-integration project following the supplied Project 03 workflow. It is not by itself a novel therapeutic discovery or a validated mechanism.

## What I learned

This project linked cancer-patient-reported sequence variants to an experimentally determined protein complex. It involved retrieving PDB and UniProt data, verifying residue numbering and amino-acid identity, visualising selected residues, calculating solvent accessibility and partner-chain distances, and comparing structural hypotheses with existing functional literature.

## How to reproduce

1. Download PDB 9MF5 from [RCSB](https://www.rcsb.org/structure/9MF5) and save it as `data/9MF5.pdb`.
2. Review PPP2R1B natural variants in [UniProt P30154](https://www.uniprot.org/uniprotkb/P30154/entry).
3. Open 9MF5 in the RCSB Mol* viewer; identify chain A as PPP2R1B, chain B as PPP2R5C and chain C as PPP2CA.
4. Use the residue positions in the results table to select and highlight the corresponding chain-A residues.
5. Review methods and measurements documented in the audited CSV and `results/Mutation_Interpretation.md`.
6. Install the required Python packages from the repository root: `python -m pip install -r requirements.txt`.
7. Run the structural-analysis script from the repository root: `python analyze_ppp2r1b_structure.py`.
8. The script checks the ten reference amino-acid identities against chain A and writes `results/PPP2R1B_structure_metrics_reproduced.csv`. Its SASA and chain-distance values reproduce the corresponding measurements in the audited CSV. The script does not reproduce UniProt variant curation, HEAT-repeat assignments, literature review, or Mol* figures.

## Repository contents

- `data/9MF5.pdb` — downloaded coordinate file.
- `figures/` — three Mol* image exports and figure captions.
- `results/PPP2R1B_mutation_structural_results_AUDITED.csv` — PDB checks, HEAT-repeat assignments, SASA, partner distances and evidence notes.
- `results/PPP2R1B_UniProt_13_natural_variants.csv` — all 13 UniProt variants and selection/exclusion notes.
- `results/Mutation_Interpretation.md` — variant-by-variant structural interpretation and published evidence.
- `results/Published_Functional_Evidence.md` — concise summary of previously published functional findings.
- `analyze_ppp2r1b_structure.py` — Python script to reproduce the ten residues’ SASA and partner-chain distance measurements.
- `requirements.txt` — Python package requirements (Biopython and NumPy).
- `references/references.md` — data sources and papers.
