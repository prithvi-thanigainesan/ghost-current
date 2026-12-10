# Ghost Current

**Can a magnetic scan reveal that current has changed paths inside a battery?** Ghost Current explores that question with a two-path cell model. Slide a virtual sensor across the cell, compare its field with a reference scan, and look for the signature of redistributed current.

![Simulated transverse magnetic scan showing the reference, diverted current, and their difference](scan.svg)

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

A nitrogen-vacancy center in diamond could sense the field component along its crystal axis through a shift in spin resonance frequency. This simulation assumes that sensing axis is aligned with z and ends at the predicted magnetic field. It models an idealized section of a cell using synthetic data. Real-cell geometry, return currents, sensor orientation, noise, and experimental calibration would all matter for a hardware comparison.

## Explore the model

| Change | What to examine |
| --- | --- |
| Double the sensor height | Compare the widths and amplitudes of the field features. |
| Increase the diverted fraction from 0.25 to 0.50 | The difference doubles at each position because the field is linear in current. |
| Set the diverted fraction to zero | The reference and sample curves overlap. |

## Project files

| File | Purpose |
| --- | --- |
| [scan.py](scan.py) | Adjustable forward model and CSV exporter |
| [scan.svg](scan.svg) | Reference scan, redistributed-current scan, and their difference |
