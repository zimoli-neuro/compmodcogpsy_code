"""Prepare and read the behavioral CSV used in the book's companion notebook.

The MAT preprocessing is kept in this companion file so the chapter can work
from the prepared CSV directly. Each CSV row represents one retained trial.
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
from scipy.io import loadmat


def load_blocks(data_dir: str | Path, animal_name: str = "V",
                trial_start: int = 11, trial_end: int = 70) -> list[dict]:
    """Read complete sessions and return one dictionary per retained block."""
    data_dir = Path(data_dir)
    mat_files = sorted(data_dir.glob(
        f"SPKcounts_{animal_name}*cue_MW_250X250ms.mat"))
    if not mat_files:
        raise FileNotFoundError(f"No MAT files found for animal {animal_name} in {data_dir}.")

    blocks = []
    for file_path in mat_files:
        behavior = loadmat(file_path, variable_names=["Y"])["Y"]
        token = file_path.stem.split("_")[1]
        session_name = token.removesuffix("cue")
        orders = behavior[:, 8].astype(int)
        for block_order in dict.fromkeys(orders):
            rows = behavior[orders == block_order]
            block_id = int(rows[0, 7])
            if not (1 <= block_id <= 24) or not np.all(rows[:, 12] == 1):
                continue
            trial_numbers = rows[:, 5].astype(int)
            task_type = int(rows[0, 9])
            if task_type not in (1, 2):
                raise ValueError(f"Invalid task type in {session_name}, block {block_order}.")
            if not np.array_equal(trial_numbers, np.arange(1, 81)):
                raise ValueError(f"{session_name}, block {block_order} is not a complete ordered block.")
            reversals = trial_numbers[rows[:, 6] == 1]
            if len(reversals) != 1:
                raise ValueError(f"{session_name}, block {block_order} must have one reversal.")

            selected = (trial_numbers >= trial_start) & (trial_numbers <= trial_end)
            action_column = 0 if task_type == 1 else 1
            actions = rows[selected, action_column].astype(int)
            rewards = rows[selected, 2].astype(int)
            retained_trials = trial_numbers[selected]
            if not np.isin(actions, [0, 1]).all() or not np.isin(rewards, [0, 1]).all():
                raise ValueError("Actions and rewards must use binary 0/1 values.")
            blocks.append({
                "animal_name": animal_name,
                "session_name": session_name,
                "block_order": int(block_order),
                "block_type": "what" if task_type == 1 else "where",
                "trial_numbers": retained_trials,
                "actions": actions,
                "rewards": rewards,
                "reversal_trial": int(reversals[0]),
            })
    return blocks


def prepare_preprocessed_csv(data_dir: str | Path, csv_path: str | Path,
                             animal_name: str = "V", trial_start: int = 11,
                             trial_end: int = 70) -> Path:
    """Convert raw MAT behavior into the row-per-trial CSV distributed with the book."""
    blocks = load_blocks(data_dir, animal_name, trial_start, trial_end)
    csv_path = Path(csv_path)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    columns = ["animal_name", "session_name", "block_order", "block_type",
               "trial_number", "action", "reward", "reversal_trial"]
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        for block in blocks:
            for trial, action, reward in zip(
                    block["trial_numbers"], block["actions"], block["rewards"]):
                writer.writerow({
                    "animal_name": block["animal_name"],
                    "session_name": block["session_name"],
                    "block_order": block["block_order"],
                    "block_type": block["block_type"],
                    "trial_number": int(trial),
                    "action": int(action),
                    "reward": int(reward),
                    "reversal_trial": block["reversal_trial"],
                })
    return csv_path


def load_preprocessed_blocks(csv_path: str | Path) -> list[dict]:
    """Load the provided CSV and restore its independent block sequences."""
    csv_path = Path(csv_path)
    grouped: dict[tuple[str, str, int], list[dict]] = {}
    with csv_path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        required = {"animal_name", "session_name", "block_order", "block_type",
                    "trial_number", "action", "reward", "reversal_trial"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(f"CSV must contain columns: {sorted(required)}")
        for row in reader:
            key = (row["animal_name"], row["session_name"], int(row["block_order"]))
            grouped.setdefault(key, []).append(row)

    blocks = []
    for (animal_name, session_name, block_order), rows in grouped.items():
        rows.sort(key=lambda row: int(row["trial_number"]))
        trials = np.asarray([int(row["trial_number"]) for row in rows], dtype=int)
        actions = np.asarray([int(row["action"]) for row in rows], dtype=int)
        rewards = np.asarray([int(row["reward"]) for row in rows], dtype=int)
        types = {row["block_type"] for row in rows}
        reversals = {int(row["reversal_trial"]) for row in rows}
        if len(types) != 1 or len(reversals) != 1:
            raise ValueError(f"Inconsistent metadata in {session_name}, block {block_order}.")
        if not np.array_equal(trials, np.arange(trials[0], trials[-1] + 1)):
            raise ValueError(f"Missing or repeated trials in {session_name}, block {block_order}.")
        if not np.isin(actions, [0, 1]).all() or not np.isin(rewards, [0, 1]).all():
            raise ValueError("Actions and rewards must use binary 0/1 values.")
        blocks.append({
            "animal_name": animal_name,
            "session_name": session_name,
            "block_order": block_order,
            "block_type": types.pop(),
            "trial_numbers": trials,
            "actions": actions,
            "rewards": rewards,
            "reversal_trial": reversals.pop(),
        })
    return blocks
