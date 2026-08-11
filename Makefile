.PHONY: check

check:
	@test -s profile/README.md
	@test -s CONTRIBUTING.md
	@test -s SUPPORT.md
	@test -s SECURITY.md
	@grep -q '^# AIMORA$$' profile/README.md
	@grep -q 'https://aimora-dev.github.io/AIMORAResources/' profile/README.md
	@if git grep -nE 'AIMORASolvers|AIMORAValidation|AIMORAWorkspace|/home/|runs/oracles|MEMORY\.md' -- '*.md'; then \
		echo "Private workspace detail found in public community Markdown" >&2; \
		exit 1; \
	fi
	@git diff --check
	@echo "AIMORA community profile check passed"
