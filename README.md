# Voice Pipeline Guard

Imagine the AI receptionist finally giving the perfect answer. The caller hung up six seconds ago. A perfect answer to an audience of zero.

I built this Python module around the less glamorous parts of a voice assistant: checking bounded WAV input, evaluating supplied processing timestamps, and deciding whether a result is still eligible to display. It can't make a slow model faster. It can stop me from pretending it was fast enough.

## Run the synthetic walkthrough

Requires **Python 3.10+**. The package uses the standard library; `pytest` is needed only for tests. No microphone, model download, API key, or service account is needed.

```sh
git clone https://github.com/Niyam-Paneru/voice-pipeline-guard.git
cd voice-pipeline-guard
python -m venv .venv
```

**Windows PowerShell** (no environment activation required):

```powershell
.\.venv\Scripts\python.exe -m pip install -e . pytest
.\.venv\Scripts\python.exe -m audio_guard.demo
.\.venv\Scripts\python.exe -m pytest
```

**macOS / Linux:**

```sh
.venv/bin/python -m pip install -e . pytest
.venv/bin/python -m audio_guard.demo
.venv/bin/python -m pytest
```

Excerpt from the [runnable demo](src/audio_guard/demo.py):

```text
  2 KiB input, 1 KiB limit                     REJECT  too_large
  bytes requested from the source              1025
  bytes read from the source                   1025
```

The same run also accepts a synthetic 0.1-second WAV, rejects format mismatches, and produces all three timing verdicts. The durations supplied to the gate are fixtures, **not measured provider latency**.

## Two doors between “hello” and an actual answer

First, reject invalid audio. Then check the timing. A beautiful response that missed its deadline does not get a consolation prize.

```mermaid
flowchart TB
    A["Audio arrives"] --> B{"Valid WAV within limits?"}
    B -- No --> R["Reject capture"]
    B -- Yes --> C["Record processing timings"]
    C --> D{"Complete and within budget?"}
    D -- No --> S["Suppress output"]
    D -- Yes --> P["Eligible to display"]
```

The capture reader reads at most the configured size limit **plus a probe byte**; it doesn't need to swallow a huge upload before noticing it's huge. The supplied `read(n)` callback must honor `n` and return bytes until EOF. The guard cannot undo memory already allocated inside a misbehaving callback.

The [default capture contract](src/audio_guard/models.py) is uncompressed **48 kHz, mono, 16-bit PCM WAV**, at most **15 seconds** and **25 MiB** including the WAV container. Both size and duration must pass.

The timing gate makes three distinctions:

| Timing result | What it means | Display eligible? |
| --- | --- | --- |
| WITHIN_BUDGET | Every recorded stage complete and in budget | Yes |
| EXCEEDED_BUDGET | A stage exceeded its configured limit | No |
| INCOMPLETE | No stages, missing/invalid timing, or invalid budget | No |

That last case matters: a missing end timestamp is not proof that the answer was fast. Fractional milliseconds are compared before any rounding; a 1,000.4 ms stage fails a 1,000 ms budget. Missing or invalid evidence takes precedence over an overrun in the overall verdict.

The [capture code](src/audio_guard/capture.py), [latency gate](src/audio_guard/latency.py), [tests](tests/), and [timing contract](docs/latency-contract.md) are the useful starting points. Metrics declare timing/drop/display fields and no audio or transcript fields; Python type annotations do not sanitize values supplied by callers.

## What it isn't

No microphone, phone number, speech-to-text service, telephony provider, or production latency benchmark is bundled here. The test audio is synthetic, and this is a **guard module**, not an end-to-end voice receptionist.

The caller must record every required stage, supply comparable timestamps from a monotonic clock, and honor `displayable`. The gate does not discover omitted stages, enforce a total-turn deadline unless you record one, cancel work, or prevent another component from sending an answer.

[Verification](docs/verification.md) · [provenance](PROVENANCE.md).
