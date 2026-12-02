import subprocess
from pathlib import Path


def calculate_ligand_center(ligand_path: Path) -> tuple[float, float, float]:
    """Calculate the average (x, y, z) coordinates from ATOM/HETATM records."""
    coords = []
    with ligand_path.open("r", encoding="utf-8") as file:
        for line in file:
            if line.startswith(("ATOM", "HETATM")):
                x = float(line[30:38])
                y = float(line[38:46])
                z = float(line[46:54])
                coords.append((x, y, z))

    if not coords:
        raise ValueError(f"No ATOM/HETATM coordinates found in {ligand_path}")

    center_x = round(sum(c[0] for c in coords) / len(coords), 2)
    center_y = round(sum(c[1] for c in coords) / len(coords), 2)
    center_z = round(sum(c[2] for c in coords) / len(coords), 2)
    return center_x, center_y, center_z


def write_vina_config(
    config_path: Path,
    receptor_path: Path,
    ligand_path: Path,
    output_path: Path,
    center: tuple[float, float, float],
    box_size: float = 22.0,
    exhaustiveness: int = 8,
) -> None:
    """Write the AutoDock Vina configuration file."""
    center_x, center_y, center_z = center
    content = (
        f"receptor = {receptor_path.as_posix()}\n"
        f"ligand = {ligand_path.as_posix()}\n\n"
        f"center_x = {center_x}\n"
        f"center_y = {center_y}\n"
        f"center_z = {center_z}\n\n"
        f"size_x = {box_size}\n"
        f"size_y = {box_size}\n"
        f"size_z = {box_size}\n\n"
        f"exhaustiveness = {exhaustiveness}\n"
        f"out = {output_path.as_posix()}\n"
    )
    config_path.write_text(content, encoding="utf-8")


def run_vina(config_path: Path, log_path: Path) -> None:
    """Execute AutoDock Vina and save stdout/stderr to the log file."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    command = f"vina --config {config_path.as_posix()} | tee {log_path.as_posix()}"
    subprocess.run(["bash", "-c", command], check=True)


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    receptor_path = project_root / "data/02_Docking/1hsg_protein.pdbqt"
    ligand_path = project_root / "data/02_Docking/1hsg_ligand.pdbqt"
    output_path = project_root / "data/02_Docking/1hsg_out.pdbqt"
    config_path = project_root / "vina_config.txt"
    log_path = project_root / "results/docking.log"

    center = calculate_ligand_center(ligand_path)
    print(f"Ligand center (x, y, z): {center}")

    write_vina_config(
        config_path=config_path,
        receptor_path=receptor_path,
        ligand_path=ligand_path,
        output_path=output_path,
        center=center,
        box_size=22.0,
        exhaustiveness=8,
    )
    print(f"Wrote configuration to {config_path}")

    run_vina(config_path=config_path, log_path=log_path)
    print(f"Docking complete. Log saved to {log_path}")


if __name__ == "__main__":
    main()
