# System architecture

## 1. Architectural style

ShiftSync is a modular command-line application with separate import, data-access, scheduling, and presentation responsibilities. SQLite is the prototype database. The design targets PostgreSQL later, but the current schema and importer have been exercised with SQLite.

The importer validates data before loading it. The scheduler then loads a store-week, constructs an in-memory constraint model, and prints a result. Keeping these steps separate allows tests to isolate input validation from constraint solving.

## 2. Component interaction diagram

```mermaid
flowchart LR
    HR[HR CSV] --> Importer[Validate and import]
    Schema[SQL schema] --> Importer
    Importer --> DB[(SQLite database)]
    Args[CLI arguments] --> CLI[Scheduler CLI]
    DB --> Loader[Load store-week and eligibility]
    CLI --> Loader
    Loader --> Solver[OR-Tools CP-SAT]
    Solver --> Output[Status, assignments, and timings]
    Estimates[Project activity estimates] --> Simulation[Monte Carlo simulation]
    Simulation --> Risk[Completion-risk results and plots]
```

The simulation analyses the project schedule. It does not generate employee schedules or feed the CP-SAT solver.

## 3. Data flow and execution lifecycle

1. The HR importer reads CSV records, stages and validates them, transforms accepted values, and performs idempotent upserts. Import batches and validation errors remain available for audit.
2. A manager runs the scheduling CLI with a database, store, and Monday date. The loader reads staffing requirements, eligible roles and licences, effective availability, approved time off, and applicable hour and rest limits.
3. CP-SAT creates assignment variables and enforces the supported hard constraints. It minimizes assignment count while satisfying coverage.
4. The CLI prints a feasible schedule or an explicit failure status and returns the corresponding exit code. It does not publish a schedule to employees or persist new assignments.
5. In demo mode, synthetic scheduling inputs are added to an in-memory copy. The checked-in HR sample and source database remain unchanged.

The current solver supports same-day shifts within one week. Overnight shifts and constraints spanning week boundaries need further implementation and testing.

## 4. Architecture decision records

### ADR-01: Use CP-SAT for employee assignment

Staffing, role eligibility, overlapping shifts, hours, rest, and consecutive-day limits interact. A constraint model makes these rules explicit and can identify infeasible inputs. The trade-off is an OR-Tools dependency and the need to distinguish solver time limits from proven infeasibility.

### ADR-02: Use SQLite for the prototype

SQLite gives the importer and solver a shared relational schema without a database server. This makes the demonstration and tests reproducible. It does not establish production scalability or PostgreSQL compatibility.

### ADR-03: Separate synthetic demo inputs from source data

Demo mode uses an in-memory database copy so repeated demonstrations do not overwrite stored availability or staffing requirements. The trade-off is that the demo proves only the documented fictional scenario.
