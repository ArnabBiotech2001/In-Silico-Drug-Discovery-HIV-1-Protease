# In-Silico Drug Discovery: HIV-1 Protease (`1HSG`)

Molecular docking workflow targeting **HIV-1 Protease (`PDB: 1HSG`)** using **AutoDock Vina v1.2.5** in GitHub Codespaces.

## Docking Configuration (`vina_config.txt`)
* **Receptor:** `data/02_Docking/1hsg_protein.pdbqt`
* **Ligand:** `data/02_Docking/1hsg_ligand.pdbqt`
* **Grid Center (`x, y, z`):** `13.26, 22.56, 5.56`
* **Grid Box Size (`x, y, z`):** `22.0 Å × 22.0 Å × 22.0 Å`
* **Exhaustiveness:** `8`
* **Output Poses:** `data/02_Docking/1hsg_out.pdbqt`

## Docking Results (`results/docking.log`)
* **Best Binding Affinity (Mode 1):** `-11.55 kcal/mol`
* **Affinity Range (Modes 1–9):** `-11.55 kcal/mol` to `-9.227 kcal/mol`

| Mode | Affinity (kcal/mol) | RMSD l.b. (Å) | RMSD u.b. (Å) |
| :--- | :---: | :---: | :---: |
| 1 | -11.55 | 0 | 0 |
| 2 | -10.57 | 1.291 | 4.252 |
| 3 | -10.35 | 2.009 | 11.01 |
| 4 | -10.31 | 2.055 | 10.35 |
| 5 | -9.764 | 2.484 | 10.31 |
| 6 | -9.63 | 1.969 | 4.607 |
| 7 | -9.625 | 2.525 | 11.23 |
| 8 | -9.391 | 2.684 | 11.23 |
| 9 | -9.227 | 2.146 | 10.1 |

## Repository Structure
* `1HSG.cif` — Source structure file
* `scripts/` — Protein inspection and cleaning scripts (`inspect_protein.py`, `clean_protein.py`)
* `data/02_Docking/` — Prepared `.pdbqt` receptor/ligand files and docked output (`1hsg_out.pdbqt`)
* `results/` — Inspection report and `docking.log`
* `vina_config.txt` — AutoDock Vina configuration
