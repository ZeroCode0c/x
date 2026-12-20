.PHONY: build test check install screenshots
build:
	nix build
test:
	python3 tests/catalogs.py
	nix flake check
check: test
	nix run . -- --help
install:
	nix profile install .
screenshots: build
	python3 docs/screenshots.py
