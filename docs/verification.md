# Verification

CircleCI uses Python 3.12 and installs `pytest` before running the public checks. See the [README setup](../README.md#run-the-synthetic-walkthrough) to create a virtual environment and install the package.

From the repository root, run the compile check, behavior tests, and demo using that environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\python.exe -m compileall -q src
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m audio_guard.demo
```

**macOS / Linux:**

```sh
.venv/bin/python -m compileall -q src
.venv/bin/python -m pytest
.venv/bin/python -m audio_guard.demo
```

Expected result: source compilation succeeds, the behavior tests pass, and the synthetic walkthrough completes without requiring a microphone, provider account, credentials, or live audio.

The tests cover bounded and chunked reads, an exact size boundary, format/duration rejection, complete and missing timing, fractional overruns, non-finite timing/budgets, per-stage report consistency, and declared metrics fields. The oversized-read test uses a reader that honors the requested byte count and checks both the reader position and `bytes_read`.

The demo's latency values are supplied fixtures. Running it does not measure provider response time or prove production performance. The metrics tests verify schema fields and output for valid typed inputs; they do not prove that Python prevents arbitrary values being passed to the dataclass.

CircleCI also checks that the public boundary documents exist: `docs/invariants.md`, `docs/failure-modes.md`, `docs/verification.md`, `SECURITY.md`, and `PROVENANCE.md`.
