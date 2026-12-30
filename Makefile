PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := rashba-zeeman-dot-2d-quartic-three-states.pdf

.PHONY: all check figures pdf lean sums verify-sums clean

all: check figures pdf

check: results/verify_identities.txt results/verify_rashba_dot.txt

results/verify_%.txt: code/verify_%.py
	@mkdir -p results
	$(PYTHON) -B $< > $@
	@tail -n 1 $@

figures:
	$(PYTHON) -B code/make_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.png)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard figures/*.png)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

lean:
	cd lean && lake exe cache get && lake build && lake env lean AxiomsCheck.lean && ulimit -s unlimited && lake env leanchecker RashbaDot.Core && lean-challenge-check Challenge.lean --json

README_SRC := $(if $(wildcard README.md),README.md,release/README.md)

sums:
	@(sha256sum $(README_SRC) | sed 's|  release/README\.md|  README.md|'; \
	  find paper.md $(PAPER_PDF) intro code figures lean/RashbaDot lean/RashbaDot.lean lean/Challenge.lean lean/AxiomsCheck.lean lean/lakefile.lean lean/lean-toolchain lean/lake-manifest.json results -maxdepth 2 -type f ! -name SHA256SUMS ! -name '*.pyc' | LC_ALL=C sort | xargs sha256sum) | LC_ALL=C sort -k2 > results/SHA256SUMS

verify-sums:
	@if [ -f README.md ]; then sha256sum -c --quiet results/SHA256SUMS; \
	else sed 's|  README\.md|  release/README.md|' results/SHA256SUMS | sha256sum -c --quiet -; fi

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
