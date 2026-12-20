"""Prepare a separate working copy for the two archived Dataset 1 notebooks."""
import argparse
from pathlib import Path
from shutil import copy2


def prepare(destination):
    root = Path(__file__).resolve().parent
    experiments = root / "experiments"
    correlation = experiments / "correlation-analysis"
    inputs = [
        root / "data" / "dataset_original.csv",
        experiments / "DS1-Visulisation.ipynb",
        *(experiments / name for name in (
            "crystalfeel.csv", "ibm_nlu.csv", "nlpcloud.csv", "paralleldots_emotions.csv",
            "senpy.csv", "symanto_ekman.csv", "text2emotions.csv", "textprobe.csv"
        )),
    ]
    matrices = [correlation / name for name in (
        "Correlation1-Dataset1.ipynb", "anger.csv", "fear.csv", "joy.csv", "sad.csv"
    )]
    missing = [str(p.relative_to(root)) for p in inputs + matrices if not p.is_file()]
    if missing:
        raise SystemExit("Missing notebook inputs: " + ", ".join(missing))
    try:
        destination.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        raise SystemExit(f"Destination already exists. Choose a new folder: {destination}") from None
    subfolder = destination / "correlation-analysis"
    subfolder.mkdir()
    for path in inputs:
        copy2(path, destination / path.name)
    for path in matrices:
        copy2(path, subfolder / path.name)
    print(f"Prepared both notebooks and their CSV inputs in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", nargs="?", type=Path,
                        default=Path(__file__).resolve().parent.parent / "emotion-dataset1-work",
                        help="New output directory. Existing paths are never overwritten.")
    prepare(parser.parse_args().destination.expanduser().resolve())
