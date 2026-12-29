# Proposed Exam Questions — Radiative Transfer, Lectures RT1–RT4

> Two questions, 25 marks each (half of a 100-mark paper), about 25 minutes each. A model answer and marking guide follow each question.
> **Given:** $\sigma = 5.67\times10^{-8}$ W m$^{-2}$ K$^{-4}$; Wien constant $2.90\times10^{-3}$ m K; the Sun's effective temperature is 5772 K.

---

## Question 1 (25 marks)

Explain how radiation is described and how it interacts with matter: intensity and flux, optical depth and source function, the black body (apply Wien's and Stefan–Boltzmann's laws to the Sun), stimulated emission and masers, and the difference between TE, LTE and non-LTE.

::: {custom-style="Answer"}
**Model answer.** The **specific intensity** is the brightness of one beam, energy per area, time, frequency and solid angle; the **flux** is the net energy crossing a surface from all directions. With distance the flux falls as $1/r^2$, but so does the source's solid angle, so the intensity stays constant in empty space. The **optical depth** $d\tau = \alpha\,ds$ counts mean free paths: a thin medium ($\tau\ll1$) lets the background through, a thick one ($\tau\gg1$) hides it. The **source function** $S = j/\alpha$ is the brightness the gas imposes on a beam, since $dI/d\tau = S - I$: a thick medium shows its own $S$.

A **black body** absorbs everything and emits a spectrum, the Planck function, that depends only on temperature. Wien's law gives the Sun's peak at $2.90\times10^{-3}/5772 = 500$ nm; Stefan–Boltzmann gives its surface flux $\sigma T^4 = 6.3\times10^7$ W m$^{-2}$, and twice the temperature means 16 times the power.

Atoms absorb, emit spontaneously, and emit by **stimulation**: a passing photon triggers an identical twin. Because stimulated emission grows with the light present but adds photons, it acts as negative absorption. With more atoms in the upper level (a population inversion) the beam is amplified: a **maser**.

In **TE** matter and light share one temperature and $I = B$ (the solar core). In **LTE** collisions keep only the matter at the local temperature, so $S = B$ but the escaping light has $I\ne B$ (the solar photosphere). In **non-LTE** the radiation sets the populations and $S\ne B$ (strong line cores, nebulae).

**Marking guide:** intensity and flux (5); optical depth and source function (5); black body and the Sun (5); stimulated emission and masers (5); TE, LTE and non-LTE (5).
:::

---

## Question 2 (25 marks)

Explain how the transfer equation is built and solved, and how it explains stellar spectra: gains and losses, the uniform-slab solution and Kirchhoff's laws, why stars show absorption lines, limb darkening, and why scattering makes $S < B$ near the surface.

::: {custom-style="Answer"}
**Model answer.** Along a beam, change = gains − losses. Photons are lost by absorption and scattering out, and gained by thermal emission and scattering in, giving $dI/d\tau = S - I$: the intensity relaxes to $S$ over about one optical depth. Scattering in brings light from all directions, so the equation is hard to solve.

For a uniform slab, $I = I_0e^{-\tau} + S(1 - e^{-\tau})$: thin slabs barely change the background, thick ones show $S$. Hence **Kirchhoff's laws**: an opaque hot body gives a continuum; thin gas on a dark sky gives emission lines; gas before a brighter background ($I_0 > S$) gives absorption lines.

Stars show **absorption lines** because their temperature falls outward: at line frequencies we see higher, cooler gas. In a two-layer star (6500 K base, 4500 K layer) H$\alpha$ is 67 % deep; if the top were hotter, as in a chromosphere, the lines would appear in emission. By **Eddington–Barbier**, $I(0,\mu)\approx S(\tau = \mu)$: near the limb we see higher, cooler layers, so the limb is darker, and the solar limb darkening shows $T$ rising from about 5150 K to 6300 K over one optical depth.

With **scattering**, $S = \varepsilon B + (1-\varepsilon)J$. Photons escape near the surface, so $J < B$ and therefore $S < B$, even in an isothermal gas: $S(0) = \sqrt\varepsilon\,B$, reaching $B$ only below $\tau\sim1/\sqrt\varepsilon$. Strong-line cores are therefore darker than LTE predicts.

**Marking guide:** the equation and scattering (5); slab solution and Kirchhoff's laws (5); absorption lines and the two-layer star (5); Eddington–Barbier and limb darkening (5); scattering and the $\sqrt\varepsilon$ law (5).
:::
