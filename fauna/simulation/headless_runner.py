from __future__ import annotations

from ..config import MapConfig, RandomConfig, set_global_seed
from ..world import World


def run_headless(max_ticks: int) -> dict[int, int]:
    """运行纯模拟，并记录百 tick 采样及提前终止状态。"""
    set_global_seed(RandomConfig.seed)
    width = int(MapConfig.width)
    height = int(MapConfig.height)
    world = World(width, height, max_history_frames=0)
    counts: dict[int, int] = {}
    while world.ticks < max_ticks:
        alive = world.step()
        if world.ticks % 100 == 0 or not alive:
            counts[world.ticks] = len(world.cells)
        if not alive:
            break
    return counts
