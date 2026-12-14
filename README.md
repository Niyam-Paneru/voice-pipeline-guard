# Voice Pipeline Guard

**A 100.4 ms reply misses a 100 ms deadline.** Rounding it first makes the wrong answer look right.

Voice Pipeline Guard checks two things for a Python voice app. Can it use this WAV recording? Did the reply arrive in time to play?

<a name="run-the-synthetic-walkthrough"></a>

**[Try the five scenarios](RUN.md#run-the-synthetic-walkthrough)** · [Read the timing rules](docs/latency-contract.md)

Give retrieval a **200 ms** budget. At **120 ms**, the reply can play. At **1,700 ms**, the app gets a signal to keep it quiet. A missing timestamp also holds the reply back.

## Two ways to break it

- [Return 100,000 bytes when asked for 33.](tests/test_audio_guard.py) The guard keeps the 33-byte probe and rejects the oversized capture. The reader still controls how much memory it allocates.
- [Pass a timestamp as a string.](tests/test_latency.py) The report marks the stage incomplete and the reply stays off screen if the app honors the verdict.

The walkthrough generates the WAV in memory. Your microphone gets the afternoon off.
