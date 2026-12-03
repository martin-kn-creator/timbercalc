"""Basic timber calculations using SI units."""
import math

def nonnegative(x):
    if not math.isfinite(x) or x < 0: raise ValueError('Expected a finite nonnegative value')
    return x

def volume(length, width, thickness):
    return math.prod(map(nonnegative, (length, width, thickness)))

def density(mass, volume_m3):
    nonnegative(mass)
    if nonnegative(volume_m3) == 0: raise ValueError('Volume must be positive')
    return mass / volume_m3

def dry_mass(wet_mass, moisture_dry_basis_percent):
    return nonnegative(wet_mass) / (1 + nonnegative(moisture_dry_basis_percent)/100)

def water_content(moisture_dry_basis_percent):
    u = nonnegative(moisture_dry_basis_percent)
    return 100 * (u / (100 + u))

def stored_co2_equivalent(dry_mass_kg, carbon_fraction=0.5):
    if not 0 <= carbon_fraction <= 1: raise ValueError('Carbon fraction must be between 0 and 1')
    return nonnegative(dry_mass_kg) * carbon_fraction * 44/12
