"""Verify locally built archives and the installed API from an isolated venv."""
import hashlib
import importlib
import importlib.metadata as metadata
import json
from pathlib import Path, PurePosixPath
import sys
import tarfile
import tomllib
import zipfile


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    root, dist = (Path(arg).resolve() for arg in sys.argv[1:])
    contract = json.loads((root / "contracts/api.json").read_text())
    component = json.loads((root / "config/component.json").read_text())
    project = tomllib.loads((root / "pyproject.toml").read_text())["project"]
    version = contract["api_version"]
    require(version == component["version"] == project["version"], "version mismatch")
    require(project["dependencies"] == component["dependencies"] == [], "runtime dependencies")
    installed = metadata.distribution(project["name"])
    require(installed.version == version, "installed version mismatch")
    require(not installed.requires, "unexpected installed runtime requirements")
    require(installed.metadata["License-Expression"] == "Apache-2.0", "license mismatch")
    wheel, = dist.glob("*.whl")
    sdist, = dist.glob("*.tar.gz")
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        require(all(PurePosixPath(n).parts[0] == "lib_track" or
                    PurePosixPath(n).parts[0].endswith(".dist-info") for n in names),
                "unexpected wheel contents")
        require(all(any(n.endswith(".dist-info/licenses/" + lic) for n in names)
                    for lic in ("LICENSE", "NOTICE")), "missing license files")
        require(all(symbol.rsplit(".", 1)[0].replace(".", "/") + ".py" in names
                    for symbol in contract["public_entrypoints"]), "missing API module")
        require(wheel.name.endswith("-py3-none-any.whl"), "unexpected wheel platform tag")
    with tarfile.open(sdist, "r:gz") as archive:
        members = archive.getmembers()
        top = {PurePosixPath(m.name).parts[0] for m in members}
        require(len(top) == 1, "unexpected sdist root")
        names = {PurePosixPath(m.name).parts[1] for m in members
                 if len(PurePosixPath(m.name).parts) > 1}
        require(names <= {"LICENSE", "NOTICE", "README.md", "PKG-INFO", "pyproject.toml",
                          "setup.cfg", "src", "tests"}, "unexpected sdist contents")
        require({"LICENSE", "NOTICE", "pyproject.toml", "src"} <= names, "incomplete sdist")
        require(all(m.isfile() or m.isdir() for m in members), "unexpected sdist member type")
    for symbol in contract["public_entrypoints"]:
        module_name, name = symbol.rsplit(".", 1)
        module = importlib.import_module(module_name)
        require(Path(module.__file__).resolve().is_relative_to(Path(sys.prefix).resolve()),
                "API imported outside clean venv: " + symbol)
        require(callable(getattr(module, name)), "missing callable: " + symbol)
    from lib_track.association.tracker import PointTracker2D
    from lib_track.core.observation import TrackObservation
    tracker = PointTracker2D(stream_id="cam", clock_domain="clock", frame_id="image",
                             max_distance_px=5)
    for t in range(3):
        state, = tracker.update(t, [TrackObservation(str(t), "cam", t, "clock", "image", (t, 0))])
        require(state.track_id == 1 and state.position_px == (t, 0), "installed tracker smoke")
    for artifact in (wheel, sdist):
        print(f"SHA256 {hashlib.sha256(artifact.read_bytes()).hexdigest()} {artifact.name}")
    print(f"PASS: installed public API and synthetic tracking, {project['name']} {version}")


if __name__ == "__main__":
    main()
