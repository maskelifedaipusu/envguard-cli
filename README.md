# envguard-cli

Lightweight Python CLI tool to verify `.env` files against `.env.example` and scan codebases for accidentally leaked secrets.

## Installation

```bash
pip install envsentinel-cli
```

## Usage

Check missing environment variables:

```bash
envguard check
```

Scan the current directory for hardcoded secrets:

```bash
envguard scan
```

Run both checks together (useful in CI pipelines):

```bash
envguard all
```

## License

MIT
