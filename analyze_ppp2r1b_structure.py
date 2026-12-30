#!/usr/bin/env python3
"""Reproduce structural measurements for selected PPP2R1B variants in PDB 9MF5.

Run from the repository root:
    python analyze_ppp2r1b_structure.py

Requires Biopython and NumPy. The script analyses the deposited wild-type
complex; it does not build mutant structures or predict pathogenicity.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path
from typing import Iterable

import numpy as np
from Bio.PDB import PDBParser, ShrakeRupley

ROOT = Path(__file__).resolve().parent
PDB_FILE = ROOT / "data" / "9MF5.pdb"
OUTPUT_FILE = ROOT / "results" / "PPP2R1B_structure_metrics_reproduced.csv"

VARIANTS = [
    ("P65S", "P", "S", 65),
    ("G90D", "G", "D", 90),
    ("L101P", "L", "P", 101),
    ("K343E", "K", "E", 343),
    ("S365P", "S", "P", 365),
    ("V448A", "V", "A", 448),
    ("V498E", "V", "E", 498),
    ("V500G", "V", "G", 500),
    ("D504G", "D", "G", 504),
    ("V545A", "V", "A", 545),
]

AA3_TO_1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
    "GLU": "E", "GLN": "Q", "GLY": "G", "HIS": "H", "ILE": "I",
    "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
    "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
}


def is_heavy(atom) -> bool:
    element = (atom.element or "").strip().upper()
    if element:
        return element not in {"H", "D"}
    # Fallback for atoms lacking an element field.
    return not atom.get_name().strip().upper().startswith(("H", "D"))


def protein_residues(chain) -> Iterable:
    # Standard polymer residues only; excludes waters and metal ions.
    return (res for res in chain if res.id[0] == " " and res.resname in AA3_TO_1)


def nearest_partner(target_residue, partner_chain):
    target_atoms = [a for a in target_residue if is_heavy(a)]
    partner_atoms = [
        atom
        for residue in protein_residues(partner_chain)
        for atom in residue
        if is_heavy(atom)
    ]
    if not target_atoms or not partner_atoms:
        raise ValueError(f"No heavy atoms available for chain {partner_chain.id} distance calculation")

    best = None
    for atom_a in target_atoms:
        for atom_b in partner_atoms:
            distance = float(np.linalg.norm(atom_a.coord - atom_b.coord))
            if best is None or distance < best[0]:
                best = (distance, atom_a, atom_b)
    distance, atom_a, atom_b = best
    partner_residue = atom_b.get_parent()
    partner_label = f"{partner_residue.resname}{partner_residue.id[1]}"
    return distance, partner_label, atom_a.get_name(), atom_b.get_name()


def main() -> int:
    if not PDB_FILE.is_file():
        print(f"ERROR: PDB file not found: {PDB_FILE}", file=sys.stderr)
        return 1

    structure = PDBParser(QUIET=True).get_structure("9MF5", str(PDB_FILE))
    model = structure[0]
    for chain_id in ("A", "B", "C"):
        if chain_id not in model:
            print(f"ERROR: expected chain {chain_id} is missing from 9MF5", file=sys.stderr)
            return 1

    # Calculate residue SASA with the full deposited complex present.
    ShrakeRupley(n_points=200, probe_radius=1.4).compute(structure, level="R")

    rows = []
    target_chain = model["A"]
    for mutation, reference_aa, alternate_aa, position in VARIANTS:
        residue = next(
            (res for res in protein_residues(target_chain) if res.id[1] == position),
            None,
        )
        if residue is None:
            raise ValueError(f"Residue A:{position} is absent from the coordinate model")

        observed_aa = AA3_TO_1[residue.resname]
        if observed_aa != reference_aa:
            raise ValueError(
                f"Reference mismatch at A:{position}: expected {reference_aa}, found {observed_aa}"
            )

        b_dist, b_res, b_target_atom, b_partner_atom = nearest_partner(residue, model["B"])
        c_dist, c_res, c_target_atom, c_partner_atom = nearest_partner(residue, model["C"])

        rows.append({
            "Mutation": mutation,
            "Reference_AA": reference_aa,
            "Alternate_AA": alternate_aa,
            "Position": position,
            "PDB_ID": "9MF5",
            "Target_Chain": "A",
            "Observed_PDB_Residue": observed_aa,
            "Residue_SASA_A2": f"{float(residue.sasa):.1f}",
            "Min_Heavy_Atom_Distance_to_Chain_B_A": f"{b_dist:.2f}",
            "Nearest_Chain_B_Residue": b_res,
            "Target_Atom_to_Chain_B": b_target_atom,
            "Nearest_Chain_B_Atom": b_partner_atom,
            "Min_Heavy_Atom_Distance_to_Chain_C_A": f"{c_dist:.2f}",
            "Nearest_Chain_C_Residue": c_res,
            "Target_Atom_to_Chain_C": c_target_atom,
            "Nearest_Chain_C_Atom": c_partner_atom,
            "SASA_Method": "Biopython ShrakeRupley; 200 points; 1.4 A probe; full complex",
            "Distance_Method": "Minimum Euclidean distance between heavy atoms in target residue and partner-chain protein residues",
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} variant measurements to: {OUTPUT_FILE}")
    print("Reference amino-acid checks: PASS (10/10)")
    print("Note: measurements describe the deposited wild-type structure, not mutant structures.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
