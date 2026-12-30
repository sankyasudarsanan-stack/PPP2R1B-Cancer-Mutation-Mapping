# Structural mapping and interpretation of selected PPP2R1B variants

## Project scope

This project follows the supplied *Bioinformatics Projects – Part 1* guide: retrieve a disease-associated protein structure, collect disease-associated variants, map variant positions, inspect structural context, and explain plausible effects. The chosen target is human **PPP2R1B**, encoding the PP2A Aβ scaffold subunit (UniProt P30154). The structure is PDB **9MF5**, chain **A**, in the human PP2A Aβ–B56γ–Cα holoenzyme.

The 10 substitutions below are UniProt natural-variant records described as occurring in cancer patients. That wording is not equivalent to a pathogenic classification or proof that the variant caused the cancer. Several of these substitutions were studied experimentally in earlier publications; the project must not present those as new discoveries.

## Structural method and limits

- The reference structure is the deposited wild-type 9MF5 complex (cryo-EM, 3.20 Å; RCSB entry released 9 July 2025).
- Target: PPP2R1B chain A. Partner chains: B = PPP2R5C/B56γ and C = PPP2CA/catalytic Cα.
- The PPP2R1B canonical sequence is 601 residues. Chain A has coordinates for residues 25–601; residues 1–24 are absent from the coordinate model. All 10 selected positions are present and their reference amino acids match the PDB file.
- HEAT-repeat assignments use UniProt P30154 annotations: HEAT 2 (59–96), HEAT 3 (97–135), HEAT 9 (334–372), HEAT 11 (412–450), HEAT 13 (490–528), and HEAT 14 (529–567).
- SASA was calculated on the full deposited complex using Biopython Shrake–Rupley (200 points; 1.4 Å probe radius). SASA is reported in Å² and describes the reference residue in the wild-type complex.
- Partner distances are minimum Euclidean distances between heavy atoms of the Chain A variant residue and all heavy atoms in the indicated partner chain. A distance is geometric proximity; it does not by itself prove a biologically meaningful contact or a mutation-induced change.
- No mutant structure was generated. No docking, molecular dynamics, biochemical assay, or cell-based assay was performed as part of this mapping project.

## Variant-by-variant interpretation

| Variant | HEAT repeat | SASA (Å²) | Min. distance to B (Å) | Min. distance to C (Å) | Structural observation and cautious interpretation | Published functional evidence |
|---|---|---:|---:|---:|---|---|
| **P65S** | 2 | 51.8 | 18.37 | 21.53 | Solvent-accessible in the reference complex; not in direct heavy-atom contact with B or C in this model. Proline-to-serine may alter local backbone conformational preference. | Sablina et al. (2007) reported reduced mutant-associated phosphatase activity (~48% reduction relative to WT immune-complex activity). Review literature reports reduced binding to a B-family regulatory subunit. |
| **G90D** | 2 | 51.9 | 29.83 | 24.61 | Solvent-accessible; no close partner-chain contact in this model. Glycine-to-aspartate adds a larger, acidic side chain and may alter local flexibility/surface electrostatics. | Esplin et al. (2006) reported reduced interaction with B56γ while PR72 binding was retained. The article discussed G90D as a polymorphism and reported a case-control association; this is not proof of causation. |
| **L101P** | 3 | 0.0 | 21.38 | 19.46 | Zero calculated SASA in this model, consistent with burial. Leucine-to-proline changes side-chain packing and backbone conformational preference; a local structural effect is plausible. | Sablina et al. (2007) reported no detectable Aβ-attributable phosphatase activity in cells expressing L101P. Review literature reports reduced binding to a B-family regulatory subunit. |
| **K343E** | 9 | 86.3 | 17.43 | 25.00 | Highly solvent-accessible in the reference complex and not in close partner-chain contact. Lysine-to-glutamate reverses side-chain charge and may alter local electrostatics. | Sablina et al. (2007) reported reduced mutant-associated phosphatase activity (~52% reduction relative to WT immune-complex activity). Do not infer a proven interface defect from the 9MF5 distance alone. |
| **S365P** | 9 | 0.0 | 29.34 | 23.91 | Zero calculated SASA in this model, consistent with burial. Serine-to-proline can constrain local backbone geometry. | Reported in colorectal cancer material by Takagi et al. (2000); a later review listed its functional consequence as unknown. The effect proposed from this structure remains a hypothesis. |
| **V448A** | 11 | 34.2 | 45.40 | 28.68 | Partly solvent-accessible. Valine-to-alanine reduces hydrophobic side-chain volume; the structural consequence cannot be determined from the static wild-type structure alone. | Sablina et al. (2007) reported no detectable Aβ-attributable phosphatase activity in cells expressing V448A; the study also examined the L101P/V448A combination. This is previously published functional evidence, not a new finding from this project. |
| **V498E** | 13 | 0.6 | 40.13 | 15.37 | Very low calculated SASA, consistent with burial. Valine-to-glutamate introduces a charged side chain into a low-accessibility environment; this may affect packing or stability, but no mutant model or assay was performed. | Reported in colorectal cancer material by Takagi et al. (2000); a later review listed its functional consequence as unknown. The effect proposed from this structure remains a hypothesis. |
| **V500G** | 13 | 107.6 | 44.01 | 13.89 | Highly solvent-accessible. Valine-to-glycine removes side-chain bulk and may increase local flexibility; functional impact is unknown from this analysis. | Reported in colorectal cancer material by Takagi et al. (2000); a later review listed its functional consequence as unknown. |
| **D504G** | 13 | 46.6 | 38.64 | 6.55 | Partly solvent-accessible. The nearest heavy-atom distance to chain C is 6.55 Å: near the partner in this model but outside a 4.5 Å direct-contact cutoff. Aspartate-to-glycine removes a negative charge and may alter local interactions. | Sablina et al. (2007) reported reduced mutant-associated phosphatase activity (~71% reduction relative to WT immune-complex activity). A review table reports different binding-assay findings; binding and enzyme activity are distinct measurements. |
| **V545A** | 14 | 10.9 | 37.14 | 3.67 | Low SASA in the reference complex. The nearest heavy-atom distance to chain C is 3.67 Å, placing the reference residue in close geometric proximity to the A–C interface. Valine-to-alanine reduces side-chain volume and may alter local interface packing; this project did not test the mutant interface. | Sablina et al. (2007) reported reduced mutant-associated phosphatase activity (~70% reduction relative to WT immune-complex activity); review literature reports impaired binding to B and C subunits. |

## Interpretation of structural features

PPP2R1B is an elongated HEAT-repeat scaffold. The selected positions span HEAT repeats 2, 3, 9, 11, 13 and 14. As a broad structural model, the N-terminal repeats contribute to interaction with regulatory B subunits, whereas the C-terminal repeats contribute to catalytic C-subunit association; the exact holoenzyme geometry depends on the B-subunit isoform and conformational state.

In the 9MF5 reference complex, V545 is the clearest of the selected residues by simple distance-based proximity to catalytic chain C (3.67 Å). D504 is nearby but is not a direct contact under the stated 4.5 Å criterion (6.55 Å). Other selected sites are more distant from the partner chains in this deposited conformation. This does not negate published functional evidence for some sites: a mutation can influence complex behaviour through local folding, dynamics or indirect conformational effects even when its reference side chain is not in direct contact with a partner.

## What this project establishes—and what it does not

**Established by this project:** variant identities and positions were transcribed from UniProt cancer-patient natural-variant annotations; each reference amino acid was checked against 9MF5 chain A; the structural coordinates, SASA values and chain-partner distances were calculated from the deposited reference complex; selected positions were visualised in Mol*.

**Not established by this project:** that these variants caused cancer; that they are clinically pathogenic; that the mutations change stability or holoenzyme binding in the mutant state; or that any predicted structural effect is experimentally true. The structural images use highlighted residues but do not label every residue individually; exact identities and positions are supplied in the results table.

## Overall conclusion

The mapped variants occupy multiple HEAT repeats of the PPP2R1B scaffold. The wild-type 9MF5 model shows two residues with particularly relevant structural observations near the catalytic chain C: D504 at 6.55 Å and V545 at 3.67 Å. Published work already provides functional evidence for several of the selected substitutions (including P65S, G90D, L101P, K343E, D504G and V545A). S365P, V498E and V500G have historical cancer-patient reports but were listed as lacking functional characterisation in a later review. Consequently, this project is a structure-mapping and evidence-integration exercise, not a claim of novel discovery or a validated mechanism. Additional mutant-specific computational modelling and experimental validation would be required for a funded follow-up study.
