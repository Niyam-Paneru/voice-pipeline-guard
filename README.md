# Voice Pipeline Guard

The answer was perfect. The caller had already hung up. Tough crowd.

Voice Pipeline Guard checks two things for a Python voice app. Can it use this WAV recording? Did the reply arrive in time to play?

<a name="run-the-synthetic-walkthrough"></a>

**[Try the five scenarios](RUN.md#run-the-synthetic-walkthrough)** · [Read the timing rules](docs/latency-contract.md)

Give retrieval a **200 ms** budget. At **120 ms**, the reply can play. At **1,700 ms**, the app gets a signal to keep it quiet. A missing timestamp also holds the reply back.

The example makes its own audio. Your microphone gets the afternoon off.
