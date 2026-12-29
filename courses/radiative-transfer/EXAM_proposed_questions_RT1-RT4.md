# Proposed Exam Questions — Radiative Transfer, Lectures RT1–RT4

## Question 1 (25 marks)

Explain how radiation is described and how it interacts with matter: intensity and flux, optical depth and source function, the black body (apply Wien's and Stefan–Boltzmann's laws to the Sun), and the difference between TE, LTE and non-LTE.

::: {custom-style="Answer"}
**Solution**

1. **Intensity and flux [6].** The specific intensity $I_\nu$ is the brightness of one beam: energy per unit area, time, frequency and solid angle. The flux is the net energy crossing a surface from all directions, $F_\nu = \oint I_\nu\cos\theta\,d\Omega$. With distance the flux falls as $1/r^2$, but so does the solid angle of the source, so the intensity is constant in empty space: $dI_\nu/ds = 0$.

   ![](../../figures/EX1_intensity_flux.png){width=95%}

2. **Optical depth and source function [6].** The optical depth counts mean free paths, $d\tau_\nu = \alpha_\nu\,ds$: a thin medium ($\tau\ll1$) lets the background through, a thick one ($\tau\gg1$) hides it. The source function $S_\nu = j_\nu/\alpha_\nu$ is the brightness the gas imposes on a beam, because $dI_\nu/d\tau_\nu = S_\nu - I_\nu$; a thick medium shows its own source function, $I_\nu\to S_\nu$.

   ![](../../figures/EX2_optical_depth.png){width=95%}

3. **The black body and the Sun [7].** A black body absorbs everything, and its spectrum, the Planck function $B_\nu(T)$, depends only on temperature. For the Sun, $\lambda_{\max} = 2.90\times10^{-3}/5772 = 500$ nm and $F = \sigma T^4 = 6.3\times10^7$ W m$^{-2}$; a star twice as hot emits $2^4 = 16$ times more power per square metre.

   ![](../../figures/EX3_blackbody.png){width=95%}

4. **TE, LTE and non-LTE [6].** **TE:** matter and light share one temperature, $I_\nu = B_\nu$ (the solar core). **LTE:** collisions keep only the matter at the local temperature, so $S_\nu = B_\nu(T)$, but the escaping light has $I_\nu\ne B_\nu$ (the solar photosphere). **Non-LTE:** the radiation sets the level populations, $S_\nu\ne B_\nu$ (strong line cores, nebulae).

   ![](../../figures/EX4_te_lte_nlte.png){width=95%}

:::

---

## Question 2 (25 marks)

Explain how the transfer equation is built and solved, and how it explains stellar spectra: gains and losses, the uniform-slab solution and Kirchhoff's laws, why stars show absorption lines, and limb darkening.

::: {custom-style="Answer"}
**Solution**

1. **Building the transfer equation [6].** Along a beam, change = gains − losses. Photons are lost by absorption and scattering out, and gained by thermal emission and scattering in: $dI_\nu/d\tau_\nu = S_\nu - I_\nu$. The intensity relaxes to $S_\nu$ over about one optical depth. Scattering in brings light from all directions, so no ray can be solved alone, and the equation is hard to solve.

   ![](../../figures/EX5_rte_bookkeeping.png){width=95%}

2. **The slab solution and Kirchhoff's laws [6].** For a uniform slab with background $I_0$, $I = I_0e^{-\tau} + S(1 - e^{-\tau})$: for $\tau\ll1$, $I\approx I_0 + \tau(S - I_0)$; for $\tau\gg1$, $I\to S$. Hence Kirchhoff's laws: an opaque hot body gives a continuum; thin gas on a dark sky ($I_0 = 0$) gives emission lines; gas in front of a brighter background ($I_0 > S$) gives absorption lines.

   ![](../../figures/EX6_kirchhoff.png){width=95%}

3. **Absorption lines and the two-layer star [7].** Stars show absorption lines because their temperature falls outward: at line frequencies we see higher, cooler gas. For a 6500 K base under a 4500 K layer ($\tau = 0.02$ in the continuum, 2.02 at line centre), $I_{\rm line}/I_{\rm cont} = 0.321\,B_H/0.985\,B_H = 0.33$, so H$\alpha$ is 67 % deep. If the top were hotter, as in a chromosphere, the lines would appear in emission.

   ![](../../figures/EX7_two_layer_star.png){width=95%}

4. **Eddington–Barbier and limb darkening [6].** $I(0,\mu)\approx S(\tau = \mu)$ and $F(0)\approx\pi S(\tau = 2/3)$. Near the limb ($\mu\to0$) we see higher, cooler layers, so the limb is darker. The solar limb darkening at 500 nm shows $T$ rising from about 5150 K at the surface to 6300 K at $\tau = 1$: the Sun is not isothermal.

   ![](../../figures/EX8_limb_darkening.png){width=95%}

:::
