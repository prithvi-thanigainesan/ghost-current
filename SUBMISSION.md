# Ghost Current

**[Run the live demo](https://ghost-current.prithvi005040.workers.dev/)** · **[Read the model and validation results](README.md)**

### The pitch

Two batteries can draw the same total current while current takes different paths inside each one. Could a magnetic scan tell those cases apart? Ghost Current turns that question into a blind experiment. It generates noisy measurements above two modeled current paths, hides the diverted fraction, and estimates it from the shape of the field. A judge can reveal the answer and challenge the model by moving the simulated sensor.

### A one-minute judging walkthrough

| Time | Do this | Look for |
| --- | --- | --- |
| 0–15 s | Open the demo and inspect the first blind sample. | Each dot is one simulated field reading. The line is the fitted model. It estimates 18.4% diversion. |
| 15–25 s | Select **Reveal answer**. | The hidden value is 18.1%. Use **New scan** for a fresh sample. |
| 25–40 s | Choose **Sensor height error**, then **Reveal answer**. | The fit assumes 2 mm. The readings came from 3.5 mm. How far off was the estimate? |
| 40–60 s | Select **Run 400 scans**. | Compare the blind and height-error rows. Average error climbs from 1.95 to 10.62 percentage points. |

### What we can defend

The underlying magnetic fields follow the straight-wire model. A least-squares fit estimates the single unknown current fraction. At the specified 8 µT noise level, the 95% interval contained the truth in 95 of 100 blind trials. For the 2.5% weak signal, only 22 of 100 trials resolved positive diversion. Those results quantify the limits of this geometry and noise model.

The quantum connection is the proposed sensor: a diamond nitrogen-vacancy center can translate an axial magnetic field into a resonance shift. The software starts with simulated field readings. A physical test would need a sensor, calibrated height and orientation, and an independently known current split. Hardware accuracy and performance on real batteries remain open questions.

### Implementation

The interactive experiment runs entirely in the browser and exports its readings to CSV. The repository includes an offline copy, a Python forward model, and a Node.js check that reproduces the benchmark. The README contains the equations, assumptions, and research references.
