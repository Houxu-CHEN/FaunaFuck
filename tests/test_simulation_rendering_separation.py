import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import numpy as np
import pygame

from fauna.config import UITheme
from fauna.rendering import AGE_2PLUS_COLOR, AGE_YOUNGEST_COLOR, render_world
from fauna.simulation.world_runner import cells_act
from fauna.world import World


def test_world_step_needs_no_surface_and_can_disable_history(monkeypatch):
    world = World(4, 4, start_empty=True, max_history_frames=0)

    assert world._history == []

    def fail_if_snapshot_is_built():
        raise AssertionError("history-disabled worlds must not build snapshots")

    monkeypatch.setattr(world, "_build_snapshot", fail_if_snapshot_is_built)

    assert world.step(record_history=True) is True
    assert world.ticks == 1
    assert world._history == []


def test_render_world_does_not_mutate_simulation_state():
    cell = SimpleNamespace(
        x=1,
        y=2,
        dead=False,
        gene_RNA=["d"],
        age_ticks=0,
    )
    older_cell = SimpleNamespace(
        x=2,
        y=1,
        dead=False,
        gene_RNA=["d"],
        age_ticks=2,
    )
    dead_cell = SimpleNamespace(
        x=0,
        y=0,
        dead=True,
        gene_RNA=["d"],
        age_ticks=0,
    )
    before = vars(cell).copy()
    surface = pygame.Surface((8, 8))

    render_world(surface, [cell, older_cell, dead_cell], (4, 4))

    assert vars(cell) == before
    assert surface.get_at((0, 0))[:3] == UITheme.bg_base
    assert surface.get_at((2, 4))[:3] == AGE_YOUNGEST_COLOR
    assert surface.get_at((4, 2))[:3] == AGE_2PLUS_COLOR


def test_cells_are_committed_in_batches_and_newborns_wait_one_tick():
    class NoRemoveList(list):
        def remove(self, value):
            raise AssertionError("the tick loop must not remove cells one by one")

    class StubCell:
        def __init__(self, name, action=None):
            self.name = name
            self.action = action
            self.x = 0
            self.y = 0
            self.dead = False
            self.age_ticks = 0
            self.acted = 0

        def act(self):
            self.acted += 1
            if self.action is not None:
                self.action()

    victim = StubCell("victim")
    newborn = StubCell("newborn")
    world = SimpleNamespace(
        width=2,
        height=2,
        cells_map=np.zeros((3, 3), dtype=bool),
        pending_positions=set(),
        new_cells=[],
    )
    killer = StubCell("killer", lambda: setattr(victim, "dead", True))
    parent = StubCell("parent", lambda: world.new_cells.append(newborn))
    world.cells = NoRemoveList([victim, killer, parent])
    cells_map = world.cells_map

    cells_act(world)

    assert [cell.name for cell in world.cells] == ["killer", "parent", "newborn"]
    assert victim.acted == killer.acted == parent.acted == 1
    assert newborn.acted == 0
    assert world.cells_map is cells_map


def test_headless_runner_imports_and_runs_without_pygame():
    project_root = Path(__file__).resolve().parents[1]
    script = """
import builtins

real_import = builtins.__import__

def guarded_import(name, *args, **kwargs):
    if name == "pygame" or name.startswith("pygame."):
        raise AssertionError("headless simulation imported pygame")
    return real_import(name, *args, **kwargs)

builtins.__import__ = guarded_import

from fauna.simulation.headless_runner import run_headless

assert run_headless(1) == {}
"""
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=project_root,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
