# FaunaFuck

## 中文说明

FaunaFuck 是一个受 Brainfuck 启发的细胞自动机模拟器。项目把 DNA 到 RNA 的转录规则映射成细胞行为，让你在一个可交互生态箱里观察生成、复制、死亡、状态变化和运行日志。

### 核心特点

- 从空生态箱启动，按命令动态投放细胞。
- 提供 GUI 控制面板，支持运行、暂停、单步、回退、存档和读档。
- 支持 DNA 规则查看、历史命令复用和日志摘要导出。
- 提供无头回归能力，便于固定随机种子下做行为验证。

### 快速开始

1. 准备 Python 环境，并安装依赖：

```bash
pip install pygame numpy pytest
```

如果你已经有合适环境，也可以直接使用仓库中的 `requirements.txt`。

2. 启动图形界面：

```bash
PYTHONPATH=. python3 -m fauna.cli
```

或者：

```bash
./cli
```

3. 运行测试：

```bash
PYTHONPATH=. pytest -q
```

无显示环境下可使用：

```bash
SDL_VIDEODRIVER=dummy PYTHONPATH=. pytest -q
```

### 常用命令

- `help`
- `spawn`
- `set CellConfig.reproduction_fail_rate=0.25`
- `pause` / `resume` / `toggle`
- `step` / `back`
- `save saves/manual.txt`
- `load saves/manual.txt`
- `dna`
- `log5`

### 仓库结构

- `fauna/`：核心运行代码
- `tests/`：回归与交互测试
- `tools/`：日志分析和辅助脚本
- `docs/`：PRD、架构、实现计划和规则说明
- `STRUCTURE.md`：更完整的仓库结构概览

### 项目状态

FaunaFuck 当前已经具备完整的可玩闭环和基础测试能力，但仍然是一个带明显实验气质的模拟器项目。它适合继续向系统规则设计、可视化调试和可重复实验方向演进。

---

## English

FaunaFuck is a Brainfuck-inspired cellular automata simulator. It maps DNA-to-RNA transcription rules into cell behavior and lets you explore spawning, replication, death, state transitions, and runtime logs inside an interactive sandbox.

### Highlights

- Starts from an empty world and lets you inject cells at runtime.
- Includes a GUI control panel for run, pause, step, rewind, save, and load.
- Supports DNA rule inspection, command history reuse, and recent-log summaries.
- Provides headless regression capability for deterministic behavior checks.

### Quick start

Install the core dependencies:

```bash
pip install pygame numpy pytest
```

Run the application:

```bash
PYTHONPATH=. python3 -m fauna.cli
```

or:

```bash
./cli
```

Run tests:

```bash
PYTHONPATH=. pytest -q
```

For headless environments:

```bash
SDL_VIDEODRIVER=dummy PYTHONPATH=. pytest -q
```

### Repository layout

- `fauna/`: core runtime code
- `tests/`: regression and interaction tests
- `tools/`: analysis and helper scripts
- `docs/`: design and implementation documents

### Status

The project already has a working gameplay loop and baseline regression support, but it is still intentionally experimental. It is a good fit for further work on rule systems, visualization, and reproducible simulations.
