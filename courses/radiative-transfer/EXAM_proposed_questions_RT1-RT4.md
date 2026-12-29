# Proposed Exam Questions — Radiative Transfer, Lectures RT1–RT4

> Two questions, 25 marks each (half of a 100-mark paper); five parts of 5 marks. A short model answer follows each part, with the marks in brackets. About 60 minutes.
> **Given:** $\sigma = 5.67\times10^{-8}$ W m$^{-2}$ K$^{-4}$, $L_\odot = 3.83\times10^{26}$ W, $R_\odot = 6.96\times10^8$ m, 1 AU $= 1.50\times10^{11}$ m, Wien constant $2.90\times10^{-3}$ m K.

---

## Question 1 — Radiation, black bodies and matter (RT1–RT2, 25 marks)

**(a)** Why does the Sun's intensity stay the same with distance while its flux falls as $1/r^2$? Find the Sun's $T_{\rm eff}$ and the solar constant.

::: {custom-style="Answer"}
Intensity is the brightness per steradian; flux and the Sun's solid angle both fall as $1/r^2$, so their ratio stays fixed [2]. $F_\odot = L_\odot/4\pi R_\odot^2 = 6.3\times10^7$ W m$^{-2}$, so $T_{\rm eff} = (F_\odot/\sigma)^{1/4} = 5770$ K [2]; $F_\oplus = F_\odot(R_\odot/{\rm AU})^2 = 1360$ W m$^{-2}$ [1].
:::

**(b)** Define optical depth and source function. What do we see through a thin ($\tau\ll1$) and a thick ($\tau\gg1$) cloud?

::: {custom-style="Answer"}
$d\tau_\nu = \alpha_\nu ds$ counts mean free paths; $S_\nu = j_\nu/\alpha_\nu$ is the brightness the gas imposes on a beam [2]. Thin: the background shows through and the cloud adds only $\approx\tau S$ [1.5]. Thick: the background is hidden and we see $I\to S$ [1.5].
:::

**(c)** What is a black body? Where does the Sun's spectrum peak, and how much more power does a star twice as hot emit per m$^2$?

::: {custom-style="Answer"}
A perfect absorber, hence a perfect emitter, whose spectrum depends only on $T$ [1]. Wien: $\lambda_{\max} = 2.90\times10^{-3}/5770 = 500$ nm [2]. Stefan–Boltzmann: $F = \sigma T^4$, so $2^4 = 16$ times more [2].
:::

**(d)** Name the three radiative processes of an atom. Why is stimulated emission "negative absorption", and how does it make a maser?

::: {custom-style="Answer"}
Absorption, spontaneous emission, stimulated emission [1.5]. Stimulated emission grows with the light present but adds photons, so it is subtracted from absorption [1.5]. With more atoms in the upper level (population inversion) net absorption turns negative and the beam is amplified: a maser [2].
:::

**(e)** Define TE, LTE and non-LTE, with one example each. Why is "in LTE, $I_\nu = B_\nu$" wrong?

::: {custom-style="Answer"}
TE: one temperature for matter and light, $I = B$ (stellar core). LTE: collisions keep matter at the local $T$, so $S = B$ (solar photosphere). NLTE: radiation sets the populations, $S\ne B$ (strong line cores, nebulae) [3]. LTE concerns matter only: light escapes, and at the surface no light comes in, so $I\ne B$ [2].
:::

---

## Question 2 — The transfer equation and stellar atmospheres (RT3–RT4, 25 marks)

**(a)** Write the transfer equation along a ray, name its gains and losses, and say why scattering makes it hard to solve.

::: {custom-style="Answer"}
$dI_\nu/d\tau_\nu = S_\nu - I_\nu$: the beam relaxes toward $S$ [1.5]. Losses: absorption, scattering out; gains: thermal emission, scattering in [2]. Scattering in depends on light from all directions, so no ray can be solved alone [1.5].
:::

**(b)** For a uniform slab, $I = I_0e^{-\tau} + S(1-e^{-\tau})$. Use it to explain Kirchhoff's three laws of spectroscopy.

::: {custom-style="Answer"}
Background dimmed by the slab, plus the slab's own light [1]. Hot opaque body: continuum [1]. Thin gas on a dark sky ($I_0 = 0$): $I\approx\tau_\nu S$, emission lines [1.5]. Gas before a brighter background ($I_0 > S$): lines pulled down to $S$, absorption lines [1.5].
:::

**(c)** A thick base at 6500 K lies under a thin layer at 4500 K ($B_C = 0.217\,B_H$). With $\tau = 0.02$ in the continuum and $2.02$ at line centre, find the line depth. What if the layer were hotter?

::: {custom-style="Answer"}
$I = B_He^{-\tau} + B_C(1-e^{-\tau})$ [1]. Continuum $I_c = 0.985\,B_H$; line $I_l = 0.321\,B_H$ [2]; depth $= 1 - I_l/I_c = 0.67$ [1]. A hotter layer (thermal inversion, as in the chromosphere) gives emission lines [1].
:::

**(d)** State the Eddington–Barbier relation and explain limb darkening. If $I(\mu)/I(1) = 0.36 + 0.64\mu$, what is $S(0)/S(1)$, and what does it tell us?

::: {custom-style="Answer"}
$I(0,\mu)\approx S(\tau = \mu)$: we see about one optical depth along the line of sight [1.5]. Near the limb we see only to $\tau\approx\mu$, in higher, cooler layers, so the limb is darker [1.5]. $S(0)/S(1) = 0.36$: $S$, hence $T$, rises inward (about 5150 K to 6300 K at 500 nm), so the Sun is not isothermal and shows absorption lines [2].
:::

**(e)** An isothermal atmosphere has $S = \varepsilon B + (1-\varepsilon)J$. Why is $S < B$ at the surface? Give $S(0)$ and the thermalization depth for $\varepsilon = 10^{-4}$.

::: {custom-style="Answer"}
Photons escape and none return, so $J < B$, and scattering ties $S$ to $J$ [2]. $S(0) = \sqrt\varepsilon\,B = 0.01\,B$ [1.5]; $S\to B$ only below $\tau_{\rm th}\sim1/\sqrt\varepsilon = 100$ [1.5].
:::
