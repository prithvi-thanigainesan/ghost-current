# Ghost Current

**[Launch the live scanner demo](https://ghost-current.prithvi005040.workers.dev/)** · [One-minute judging walkthrough](SUBMISSION.md)

Runs in your browser without an account.

**Can a magnetic scan reveal that current has changed paths inside a battery?** Ghost Current explores that question with a two-path cell model. Slide a virtual sensor across the cell, compare its field with a reference scan, and look for the signature of redistributed current.

![Simulated transverse magnetic scan showing the reference, diverted current, and their difference](scan.svg)

## Try the blind scan in 60 seconds

For an offline copy, choose **Code → Download ZIP**, extract it, and double-click **index.html**. The entire scan bench runs offline in your browser. No installation or account is needed once you have the file.

1. Start on **Blind sample**. The dots are 61 noisy synthetic field differences, measured across two known candidate current paths. The line is the best fit to the dots.
2. Read the estimated fraction of current diverted, then choose **Reveal answer**. Use **New scan** for another hidden fraction and noise realization.
3. Select **Weak signal** and raise the noise. Watch the interval widen. Then select **Sensor height error** and reveal the true sensor height. A precise-looking estimate can still be wrong.
4. Choose **Run 400 scans** to replay the benchmark. Export individual scans as CSV or choose **Print report** to save the current view as a PDF.

## What the estimator knows

For each position, compute a template $t_i$ equal to the field from 1 A in the second path minus the field from 1 A in the first. Fit the observed differences $d_i$ by least squares. The estimated diverted fraction is $\hat f=\sum_i t_i d_i / \sum_i t_i^2$. With independent Gaussian errors of known standard deviation $\sigma$ on the difference readings, its standard error is $\sigma/\sqrt{\sum_i t_i^2}$. The displayed interval extends 1.96 standard errors on either side. Estimates are unconstrained so near-zero controls can return either sign.

### Reproducible benchmark

100 paired noise seeds per condition, 8 µT standard deviation per difference reading. The fit assumes a 2 mm sensor height throughout. A positive call requires the lower interval endpoint to exceed zero.

| Synthetic condition | Mean absolute error (percentage points) | True fraction inside interval | Positive calls |
| --- | ---: | ---: | ---: |
| Blind sample, 12–58% diverted | 1.95 | 95/100 | 100/100 |
| Zero diversion | 1.95 | 95/100 | 3/100 |
| Weak signal, 2.5% diverted | 1.95 | 95/100 | 22/100 |
| Height error, 25% diverted at 3.5 mm | 10.62 | 1/100 | 100/100 |

The first three rows share the same geometry and paired noise, so their absolute errors match. The last row isolates calibration bias. The benchmark checks recovery under specified synthetic conditions. Experimental accuracy on physical cells remains unmeasured. Run `node validate.cjs` to reproduce the table and check analytic field values, noiseless recovery, deterministic sampling, and interval scaling.

## The experiment

Start with 1 A flowing along a path at −3 mm. Divert 0.25 A to a parallel path at +3 mm while keeping the total current fixed. Sample the magnetic field 2 mm above both paths. At the midpoint, the reference reads **−46.15 µT** and the second scan reads **−23.08 µT**. Subtracting the reference gives a **+23.08 µT** signature at a point where the total current alone would tell you nothing had changed.

## Reproduce the scan

Download and extract the repository, open a terminal in the extracted folder, and run with Python 3. The simulator uses the standard library.

```sh
python3 scan.py
python3 scan.py --height 4 --diverted 0.25 --output higher.csv
python3 scan.py --diverted 0 --output control.csv
```

Open the CSV in a spreadsheet and plot the three field columns against `x_mm`. The first command reproduces the figure. The second raises the sensor. The third gives a zero difference at every position and serves as a control.

## Physics

Treat each path as a long, straight wire along the positive y-axis. The sensor samples the normal component of the magnetic field along a transverse line. For a wire at $x_i$ and sensor height $h$, projecting the azimuthal field onto the z-axis gives

$$
B_z(x,h)=-\frac{\mu_0}{2\pi}\sum_i I_i\frac{x-x_i}{(x-x_i)^2+h^2}.
$$

Distances in this equation are in meters and the field is in tesla. The program accepts millimeters and reports microtesla. Each path contributes zero normal field directly above itself. Its sign changes as the sensor crosses it. Superposition gives the complete scan.

A nitrogen-vacancy center in diamond could sense the field component along its crystal axis through a shift in spin resonance frequency. This simulation assumes that sensing axis is aligned with z and expresses the readout in calibrated field units. It models an idealized section of a cell using synthetic data. Real-cell geometry, return currents, sensor orientation, noise, and experimental calibration would all matter for a hardware comparison.

## Explore the model

| Change | What to examine |
| --- | --- |
| Double the sensor height | Compare the widths and amplitudes of the field features. |
| Increase the diverted fraction from 0.25 to 0.50 | The difference doubles at each position because the field is linear in current. |
| Set the diverted fraction to zero | The reference and sample curves overlap. |

## Project files

| File | Purpose |
| --- | --- |
| [index.html](index.html) | Offline interactive scan bench, estimator, and benchmark |
| [validate.cjs](validate.cjs) | Reproducible engine checks with Node.js |
| [scan.py](scan.py) | Adjustable forward model and CSV exporter |
| [scan.svg](scan.svg) | Reference scan, redistributed-current scan, and their difference |

## Scientific context

Brauchle et al. measured current distribution in lithium-ion cells by magnetic field imaging. Their physical measurements motivate the question posed here. [Journal of Power Sources (2021)](https://doi.org/10.1016/j.jpowsour.2021.230292)

For the role of diamond nitrogen-vacancy magnetometry and the challenge of sensor distance in battery imaging, see [Magnetic microscopy for operando imaging of battery dynamics (2025)](https://www.nature.com/articles/s41467-025-63409-y).
