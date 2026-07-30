from __future__ import annotations

from collections.abc import Iterable

import pygame

from .config import UITheme

EMPTY_RNA_COLOR = UITheme.state_error
AGE_YOUNGEST_COLOR = (76, 201, 240)
AGE_1TICK_COLOR = (67, 97, 238)
AGE_2PLUS_COLOR = (114, 9, 183)


def _cell_color(cell) -> tuple[int, int, int]:
    if not getattr(cell, 'gene_RNA', ()):
        return EMPTY_RNA_COLOR
    age = max(0, int(getattr(cell, 'age_ticks', 0)))
    if age == 0:
        return AGE_YOUNGEST_COLOR
    if age == 1:
        return AGE_1TICK_COLOR
    return AGE_2PLUS_COLOR


def render_world(
    screen: pygame.surface.Surface,
    cells: Iterable,
    world_size: tuple[int, int],
) -> None:
    """把只读细胞状态直接绘制到目标 Surface。"""
    world_width = max(1, int(world_size[0]))
    world_height = max(1, int(world_size[1]))
    screen_width, screen_height = screen.get_size()
    screen.fill(UITheme.bg_base)
    for cell in cells:
        if getattr(cell, 'dead', False):
            continue
        x = int(cell.x) % world_width
        y = int(cell.y) % world_height
        left = x * screen_width // world_width
        top = y * screen_height // world_height
        right = (x + 1) * screen_width // world_width
        bottom = (y + 1) * screen_height // world_height
        pygame.draw.rect(
            screen,
            _cell_color(cell),
            (left, top, max(1, right - left), max(1, bottom - top)),
        )
