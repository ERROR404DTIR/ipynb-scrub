<div align="center">

<img src="assets/flow.svg" alt="ipynb-scrub workflow" width="100%">

# ipynb-scrub

**Remove saved cell output and execution state from Jupyter notebooks before committing or sharing them.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-8b9cfb)

</div>

## Why it exists

Remove saved cell output and execution state from Jupyter notebooks before committing or sharing them. It is designed for local workflows: input stays on your machine, and output is easy to inspect or pass to another program.

## Features

- Clears saved code-cell outputs and execution counts.
- Optionally removes widget and transient execution metadata.
- Uses a dry-run by default and writes a separate clean copy.
- Never executes notebook cells or imports notebook code.

## Quick start

Python 3.10 or newer. No third-party packages are required.

```bash
python3 main.py analysis.ipynb --write
```

Run `python3 main.py --help` for the complete command reference.

## Tests

```bash
python3 -m unittest discover -s tests -v
python3 main.py --self-test
```

## Project layout

- `main.py` — command-line application.
- `tests/test_main.py` — regression tests using temporary data.
- `assets/flow.svg` — animated workflow graphic.
- `LICENSE` — MIT.

## Contributing

Include a small reproducible fixture with bug reports. Keep changes focused and run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
