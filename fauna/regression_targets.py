from __future__ import annotations

from .simulation.headless_runner import run_headless


EXPECTED_COUNTS = {
    100: 4,
    200: 2,
    300: 2,
    400: 2,
    460: 0,
}


def main() -> int:
    actual = run_headless(max(EXPECTED_COUNTS))
    failed = False
    for tick, expected in EXPECTED_COUNTS.items():
        got = actual.get(tick)
        status = 'OK' if got == expected else 'FAIL'
        print(f'{status} tick={tick} expected={expected} actual={got}')
        if got != expected:
            failed = True
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
