# Spin-Dependent Photon Rings and Shadow Substructure of Kerr Black Holes

<p align="center">
  <b>General Relativity | Kerr Black Holes | Photon Rings | Relativistic Astrophysics</b>
</p>

<p align="center">
  ![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
  ![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy)
  ![SciPy](https://img.shields.io/badge/SciPy-Scientific%20Computing-8CAAE6?logo=scipy)
  ![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?logo=plotly)
  ![Status](https://img.shields.io/badge/Status-Completed-success)
</p>

## Overview

Black holes are among the most extreme predictions of general relativity. Their gravitational fields strongly bend the trajectories of photons, producing characteristic shadow boundaries and intricate photon-ring structures.

For rotating black holes, the Kerr spacetime introduces frame dragging, which changes the trajectories of photons and produces spin-dependent distortions in the apparent shadow.

This project develops a computational framework to investigate the relationship between black-hole spin, observer inclination, critical photon trajectories, and photon-subring demagnification.

Using analytical Kerr photon-orbit expressions, numerical evaluation of critical curves, and complete elliptic integrals, the simulation calculates black-hole shadow boundaries for different dimensionless spin parameters and viewing angles.

It also investigates the exponential demagnification associated with higher-order photon subrings, providing insight into the structure of relativistic images surrounding rotating black holes.

## Scientific Objectives

- Calculate the apparent shadow boundaries of rotating Kerr black holes.
- Investigate how black-hole spin changes the geometry of the critical curve.
- Compare shadow structures at different observer inclinations.
- Examine the relationship between photon trajectories and higher-order subring structure.
- Calculate the instability-related demagnification factor of photon subrings.
- Explore the dependence of relativistic lensing observables on the Kerr spin parameter.
- Connect dimensionless black-hole shadow measurements with an approximate angular scale for M87*.

## Theoretical Framework

### 1. Kerr Black Hole Geometry

The Kerr solution describes the spacetime surrounding a rotating, uncharged black hole.

The dimensionless spin parameter is:

\[
a_*=\frac{Jc}{GM^2}
\]

where:

- \(J\) is the black-hole angular momentum.
- \(M\) is the black-hole mass.
- \(G\) is the gravitational constant.
- \(c\) is the speed of light.

In geometrized units, \(G=c=M=1\), the spin parameter ranges from zero to the extremal limit.

The simulation investigates:

\[
a_* = 0,\ 0.5,\ 0.94,\ 0.998
\]

These values represent non-rotating, moderately rotating, rapidly rotating, and near-extremal black-hole configurations.

### 2. Critical Photon Orbits

The apparent boundary of a black-hole shadow is associated with unstable spherical photon orbits.

For a Kerr black hole, the critical photon trajectories are described using conserved quantities associated with photon energy, axial angular momentum, and the Carter constant.

The dimensionless impact parameters are expressed as:

\[
\xi=\frac{r^2(3-r)-a^2(r+1)}
{a(r-1)}
\]

\[
\eta=
\frac{r^3[4a^2-r(r-3)^2]}
{a^2(r-1)^2}
\]

where \(r\) represents the spherical photon-orbit radius in units of black-hole mass.

### 3. Black-Hole Shadow Coordinates

The apparent shadow boundary is calculated using celestial screen coordinates.

The horizontal coordinate is:

\[
\alpha=-\frac{\xi}{\sin i}
\]

The vertical coordinate is:

\[
\beta^2=
\eta+a^2\cos^2 i-\xi^2\cot^2 i
\]

where \(i\) is the observer inclination.

Only trajectories satisfying

\[
\beta^2\geq 0
\]

contribute to the physical shadow boundary.

The resulting critical curves are evaluated for two viewing configurations:

- \(i=17^\circ\): nearly face-on viewing geometry.
- \(i=90^\circ\): edge-on viewing geometry.

### 4. Photon Subring Demagnification

Photons approaching a critical orbit can execute additional angular motion around the black hole before escaping toward an observer.

These trajectories contribute to higher-order relativistic images and photon subrings.

The instability-related demagnification is represented by:

\[
\mathcal{D}=\exp(-\gamma)
\]

where \(\gamma\) is calculated using the complete elliptic integral of the first kind.

The elliptic integral is:

\[
K(m)=\int_0^{\pi/2}
\frac{d\theta}{\sqrt{1-m\sin^2\theta}}
\]

The corresponding calculation incorporates the radial properties of the critical photon orbit and the Kerr spin.

The demagnification factor provides a measure of the suppression associated with higher-order subring contributions.

## Computational Methodology

The simulation follows these stages:

1. Define the Kerr spin parameters and observer inclinations.
2. Calculate the allowed spherical photon-orbit radial interval.
3. Generate a dense radial sampling of critical photon trajectories.
4. Evaluate the conserved photon impact parameters.
5. Calculate the celestial screen coordinates.
6. Apply the physical admissibility condition to the vertical screen coordinate.
7. Evaluate the elliptic-integral expression for the instability-related parameter.
8. Calculate the shadow width, height, and horizontal displacement.
9. Estimate the corresponding angular shadow scale for M87*.
10. Compute and visualize spin-dependent subring demagnification.

The numerical framework uses 20,000 radial samples for each critical-curve calculation.

## Computational Results

The simulation compares four Kerr spin configurations at two observer inclinations.

| Parameter | Values |
|---|---|
| Dimensionless spin | 0.0, 0.5, 0.94, 0.998 |
| Observer inclination | 17°, 90° |
| Radial sampling | 20,000 points |
| Shadow coordinates | α, β |
| Subring quantity | exp(−γ) |
| Angular scale | M87* approximation |

### 1. Spin-Dependent Shadow Geometry

The first visualization compares the shadow boundaries for different spin parameters at an inclination of 17°.

The second visualization examines the same spin configurations at an inclination of 90°.

The comparison demonstrates:

- Changes in the horizontal extent of the shadow.
- Spin-dependent displacement of the critical curve.
- Changes in shadow asymmetry.
- The influence of observer inclination on the apparent shadow geometry.
- Differences between low-inclination and edge-on observations.

### 2. Photon Subring Demagnification

The third visualization presents the demagnification factor as a function of screen angle for different black-hole spin values.

The curves illustrate how the instability-related photon-subring demagnification changes with the Kerr spin parameter.

The near-extremal configuration exhibits a stronger variation in the calculated demagnification profile than the non-rotating configuration.

## Results and Visualizations

### Kerr Black-Hole Shadow and Photon Subring Demagnification

![Kerr Black Hole Shadow and Photon Subring Demagnification](dbcadc96-9d0f-4386-81c3-76e50903786e.png)

**Figure 1.** Spin-dependent Kerr shadow boundaries at observer inclinations of 17° and 90°, together with the calculated photon-subring demagnification profiles.

## M87* Angular Scale

The simulation adopts an approximate conversion factor:

\[
\frac{GM}{c^2D}\approx3.8\ \mu as
\]

for M87*.

The characteristic angular scale is estimated from the average of the calculated shadow width and height:

\[
\theta_{\mathrm{scale}}=
\frac{W+H}{2}\times3.8\ \mu as
\]

where \(W\) and \(H\) are expressed in units of gravitational radius.

This provides an approximate connection between the dimensionless Kerr shadow geometry and an observable angular scale.

## Technologies and Tools

- **Python:** Computational implementation.
- **NumPy:** Numerical arrays and mathematical operations.
- **SciPy:** Complete elliptic integral evaluation.
- **Matplotlib:** Scientific visualization and plotting.

## Repository Structure

```text
Spin-Dependent-Photon-Rings-and-Shadow-Substructure-of-Kerr-Black-Holes/
│
├── man.py
│
├── dbcadc96-9d0f-4386-81c3-76e50903786e.png
│
└── README.md
```

## Installation and Execution

Clone the repository:

```bash
git clone https://github.com/srikth/Spin-Dependent-Photon-Rings-and-Shadow-Substructure-of-Kerr-Black-Holes.git
```

Navigate to the project directory:

```bash
cd Spin-Dependent-Photon-Rings-and-Shadow-Substructure-of-Kerr-Black-Holes
```

Install the dependencies:

```bash
pip install numpy scipy matplotlib
```

Execute the simulation:

```bash
python man.py
```

The program calculates the critical curves, prints the shadow geometry parameters and M87* angular-scale estimates, and generates:

```text
kerr_shadows.png
```

## Scientific Significance

The Kerr black-hole shadow provides a connection between strong-field general relativity and astronomical observations.

Understanding the influence of spin and inclination on photon trajectories is important for interpreting black-hole images and investigating the relativistic structure of photon rings.

This project demonstrates the application of analytical black-hole geometry, numerical computation, and special-function evaluation to investigate:

- Strong gravitational lensing.
- Kerr black-hole shadow morphology.
- Spherical photon orbits.
- Relativistic photon-ring structure.
- Higher-order photon subrings.
- Spin-dependent gravitational effects.
- Black-hole imaging and observational astrophysics.

## Scope and Limitations

The current implementation calculates analytical Kerr critical curves and an elliptic-integral-based instability and demagnification quantity.

The plotted demagnification is a theoretical proxy for higher-order subring suppression, rather than a complete simulated telescope image or an observational measurement of individual photon-ring brightness.

The project does not perform full backward ray tracing through an emitting accretion flow, radiative-transfer modelling, or synthetic interferometric reconstruction.

The M87* conversion is an approximate angular scaling rather than a complete observational parameter inference.

## Conclusion

This project investigates the influence of Kerr black-hole spin and observer inclination on shadow geometry and photon-subring demagnification.

By combining analytical critical photon-orbit expressions, numerical evaluation of celestial screen coordinates, and complete elliptic integrals, the simulation explores the relationship between rotating black-hole spacetime and relativistic photon propagation.

The work connects general relativity, black-hole imaging, strong gravitational lensing, and computational astrophysics through a reproducible numerical framework.

---

**Author:** Srikanth Shanmugam

**Research Interests:** General Relativity | Black Hole Astrophysics | Computational Astrophysics | Gravitational Lensing | High-Energy Astrophysics

**GitHub:** https://github.com/srikth

**Portfolio:** https://srikth.github.io/
