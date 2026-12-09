# Voice Pipeline Guard

A voice assistant can produce a perfectly good answer after the caller has hung up. This Python library checks whether a WAV capture is usable and whether a reply arrived in time to display.

## Run the synthetic walkthrough

With Git and Python 3.10 or newer, run these in a terminal. The example uses only the standard library.

```sh
git clone https://github.com/Niyam-Paneru/voice-pipeline-guard.git
cd voice-pipeline-guard/src
python -m audio_guard.demo
```

The demo generates audio in memory and supplies the timings. You can leave your microphone off.

| Scenario | What the demo reports |
| --- | --- |
| 48 kHz mono PCM, 0.1 seconds | Accept the capture |
| Stereo audio | Reject with `wrong_channel_count` |
| Retrieval takes 120 ms against a 200 ms budget | Reply eligible to display |
| Retrieval takes 1,700 ms against the same budget | Suppress the reply |
| A stage has no completion timestamp | Timing incomplete. Suppress the reply |

[Walkthrough source](src/audio_guard/demo.py) · [Timing contract](docs/latency-contract.md)

## What the caller must enforce

The default capture contract requires uncompressed 48 kHz, mono, 16-bit PCM WAV, at most 15 seconds and 25 MiB including the container. The reader asks for at most the byte limit plus one probe byte. Its callback must honor the requested read size.

Record every required stage with comparable monotonic timestamps and honor `displayable` in your application. Even a fractional overrun counts. Pure timing checks cannot silence an external player by themselves.

[Capture validation](src/audio_guard/capture.py) · [Timing gate](src/audio_guard/latency.py) · [Verification](docs/verification.md)

<details>
<summary>Set up a development environment and run the tests</summary>

From the repository root, run `python -m venv .venv`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pip install -e . pytest
.\.venv\Scripts\python.exe -m pytest
```

**macOS or Linux**

```sh
.venv/bin/python -m pip install -e . pytest
.venv/bin/python -m pytest
```

</details>
