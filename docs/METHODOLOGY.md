# Development methodology

## 1. Software development lifecycle

The group project develops incrementally through planning, design, prototype implementation, and verification. This Lab 8 fork demonstrates GitHub Flow on the existing Phase 2 baseline.

Record a task as a GitHub Issue with a concrete completion condition. Keep related work together, inspect the diff, run the relevant checks, and integrate it through a pull request. A GitHub Project board can provide a shared task view, but creating a board is not demonstrated by this lab.

The original implementation belongs to the Group 19 contributors in the inherited history. The Lab 8 changes add documentation and container packaging. The lab does not claim an independent teammate review when the author inspects and merges their own demonstration pull request.

## 2. Version control and branching strategy

- `main` holds integrated work that passes its applicable checks.
- `feature/*`, `fix/*`, `docs/*`, and `build/*` branches isolate changes from `main`.
- Commit messages describe the change. Lab examples use `Docs:` messages; future changes can use Conventional Commits such as `docs:`, `fix:`, and `build:`.
- Open a pull request against the fork's `main`. Inspect the changed files and validation results before merging.
- Use `Closes #<issue-number>` only when the pull request satisfies that issue. Pull merged changes locally and delete the merged feature branch when it is no longer needed.
- Do not rewrite shared history or commit credentials, local databases, environment files, virtual environments, or generated test caches.

## 3. Code review and definition of done

A change is ready to integrate when:

1. It satisfies the linked task and the diff contains only related files.
2. The application runs for the intended scenario and the relevant tests pass.
3. Documentation describes implemented behaviour and identifies limitations.
4. Any changed diagram renders correctly and README links resolve.
5. The pull request records the checks and any remaining limitations.

For team development, request another member's review before merging. The Lab 8 exercise records the author's own diff inspection separately from independent approval.

## 4. Testing and quality assurance strategy

From the repository root:

```sh
python -m pip install -r requirements-solver.txt
python -m pytest -q import/test_hr_import.py
python -m pytest -q tests/test_solver.py
python -m pytest -q --cov=scheduler --cov=hr_import --cov-branch --cov-report=term-missing
```

The inherited suite has 42 tests covering importer validation, role and licence eligibility, availability, time off, hours, rest, consecutive days, infeasibility, and the CLI. The Lab 8 baseline run passed all 42 tests with 89% combined line and branch coverage. Coverage describes exercised code, not proof of correctness for untested scenarios.

Before release, run the packaged demo and verify its exit status, solver status, and expected 21 assignments. Also verify that an image pulled from the published registry runs without project files mounted from the host.

The demonstrated acceptance scenario is a single store-week with same-day shifts. Larger workloads, overnight shifts, cross-week rules, and production deployment require additional verification.
