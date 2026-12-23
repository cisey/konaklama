"""Prevent candidate tools from writing to the production data tree."""
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=(ROOT/'data').resolve()

def outside_data(path):
    path=Path(path).resolve()
    if path==ROOT or path==DATA or DATA in path.parents:
        raise ValueError('candidate output must be outside production data')
    return path

def candidate_directory(path):
    path=outside_data(path)
    if DATA in path.parents or path in DATA.parents:
        raise ValueError('candidate directory must not contain production data')
    return path
