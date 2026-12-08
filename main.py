"""Keep the original source-checkout command available."""

from rekor_monitor.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
