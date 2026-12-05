# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com), in Python, Haskell and Rust.

| Year | Stars | Languages |
|------|-------|-----------|
| 2015 | days 1–25 | Haskell, Python |
| 2016 | days 1–2 | Rust |
| 2024 | days 1–25 | Python |
| 2025 | days 1–12 | Python |

## Layout

```
solutions/<year>/day_<DD>_part_<N>.<py|hs|rs>   # e.g. solutions/2025/day_03_part_1.py
templates/                                      # starting point for a new solution
elf.py                                          # runs solutions (compiles Haskell/Rust into compiled/)
debug.py                                        # small window to run (and submit) one solution
```

Every solution reads the puzzle input from **stdin** and prints **only the answer**, so any
language works and every solution can also be run by hand:

```sh
aocd 3 2025 | uv run python solutions/2025/day_03_part_1.py
aocd 7 2015 | runghc solutions/2015/day_07_part_1.hs
rustc --edition 2024 -O solutions/2016/day_01_part_1.rs -o /tmp/day && aocd 1 2016 | /tmp/day
```

Puzzle inputs and puzzle text are never stored in the repo, as the
[AoC author requests](https://adventofcode.com/about#faq_copying).

## Setup

Requirements: [uv](https://docs.astral.sh/uv/), and optionally
[GHCup](https://www.haskell.org/ghcup/) (ghc) and [rustup](https://rustup.rs) (rustc)
for the Haskell and Rust solutions.

```sh
uv sync      # install Python + dependencies into .venv
```

Inputs, examples and answers come from [advent-of-code-data](https://github.com/wimglenn/advent-of-code-data)
(`aocd`), which caches them in `~/.config/aocd`. It needs your session cookie: in the browser
dev tools on adventofcode.com, copy the value of the `session` cookie, then:

```sh
mkdir -p ~/.config/aocd && echo "<session cookie>" > ~/.config/aocd/token
```

## Usage

```sh
./elf.py            # run all solutions, check them against your accepted answers, print a summary
./elf.py 2025       # same, only 2025 (also: ./elf.py 2025 3, ./elf.py 2025 3 1)

./debug.py          # opens a window: run a solution on the examples, the input or a pasted input
```

To start a new day, copy the template of your language from `templates/` to
`solutions/<year>/day_<DD>_part_<N>.<ext>`.

Each language uses its own build tooling:

| Language | Dependencies | How `elf.py` runs it |
|----------|--------------|----------------------|
| Python | `pyproject.toml` (uv) | `python day_DD_part_N.py` in the uv environment |
| Haskell | GHC boot packages (`base`, `containers`, ...) | compiled with `ghc -O2` into `compiled/` |
| Rust | standard library only | compiled with `rustc -O` into `compiled/` |

To add a Python dependency: `uv add <package>`. Haskell and Rust solutions are single files compiled
directly (no cabal, no cargo), so they use only the libraries bundled with the compiler.

## Development

| | Python | Rust | Haskell |
|---|---|---|---|
| Format | [ruff](https://docs.astral.sh/ruff/) `format` | rustfmt | [ormolu](https://github.com/tweag/ormolu) |
| Lint | ruff `check` | clippy | [hlint](https://github.com/ndmitchell/hlint) |
| Types in the editor | [ty](https://docs.astral.sh/ty/) | rust-analyzer | HLS |
| Versions pinned in | `pyproject.toml` | `rust-toolchain.toml` | — (`brew install hlint ormolu`) |

The same checks run in `.github/workflows/checks.yml`:

```sh
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked ty check
rustfmt --edition 2024 --check solutions/*/*.rs
for f in solutions/*/*.rs; do clippy-driver --edition 2024 -D warnings --emit=metadata --out-dir /tmp "$f"; done
```

Haskell is checked locally only:

```sh
ormolu --mode check solutions/*/*.hs && hlint solutions
```

In the editor, use the extensions of these tools (ty, ruff, rust-analyzer, Haskell) with format
on save; ty's `return-type-inference = "always"` is set in `pyproject.toml`.

On GitHub, pushes to `main` and pull requests run the Python and Rust checks above;
you can also start them by hand from the Actions tab.
