# TimberCalc

An early-stage, dependency-free Python toolkit for basic wood science calculations. Intended for education and reproducible calculations, not certified engineering or carbon accounting.

## Usage

Requires Python 3.8+. Clone or download this repository and run Python from its directory.

```python
import timbercalc as t
print(t.volume(2, 0.2, 0.05))  # cubic metres
print(t.density(10, 0.02))  # kg/m³
print(t.dry_mass(120, 20))  # kg
print(t.water_content(20))  # wet-basis percent
print(t.stored_co2_equivalent(100))  # kg CO2 corresponding to stored carbon
```

## Methods and limitations

- Rectangular volume = length × width × thickness, all in metres.
- Density = mass / volume at the stated moisture condition.
- Dry-basis moisture = water mass / dry mass × 100; wet-basis water content = water mass / wet mass × 100.
- Dry mass = wet mass / (1 + dry-basis moisture / 100).
- Stored carbon expressed as CO2 mass = dry mass × carbon fraction × 44/12. The default carbon fraction of 0.5 is an illustrative assumption, not a species-specific measurement. This is not avoided emissions, net climate benefit or a lifecycle assessment.

## Tests

`python -m unittest -v`

## Roadmap

CSV batch processing, species-specific reference data with citations, improved validation and documentation.

Contributions and corrections are welcome. Licensed under MIT.
