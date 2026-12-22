# Shear-Alfvén continuum: MILCA, ALFVEX and STELLGAP

MILCA's `alfven_continuum` (docs/alfven.md in MILCA) against ALFVEX
(uwplasma/ALFVEX 2.1.0) and STELLGAP (ORNL-Fusion/Stellgap 9be3aa9) on the same
Boozer files. Each case directory holds `case.toml`, `SOURCE` of the VMEC deck,
STELLGAP's continuum and `out/` with `continuum.png` and `summary.json`.

| case | equilibrium | MILCA vs ALFVEX, max | MILCA vs STELLGAP, mean |
|---|---|---|---|
| ctok | STELLGAP/AE3D test tokamak, packet boozmn | 9.3e-6 | 0.50 % |
| qa | Landreman-Paul QA, VMEC++ ns = 201, booz_xform 32/24 | 4.5e-5 | 0.23 % |
| w7x | VMEC++ example deck, beta 4 %, booz_xform 48/32 | 2.2e-4 | 0.18 % |

ALFVEX against STELLGAP differs by the same amounts as MILCA against STELLGAP.

Reproduce (Python with alfvex, vmecpp, booz_xform, netCDF4; libneo for `.bc`):

```
python make_boozer.py qa/input.LandremanPaul2021_QA qa 32 24      # LIBNEO_PYTHON=<libneo>/python
STELLGAP_TOOLS=<dir> python run_stellgap.py qa/case.toml            # tools built by ALFVEX tests/data/make_stellgap_ctok_edge.py
MILCA_BUILD=<milca build> python continuum_compare.py qa/case.toml
```

CTOK reads `boozmn_ctok.nc` and the STELLGAP answer from the ALFVEX checkout named
by the environment variable `ALFVEX_DIR` and `ctok.bc` from `booz_xform_to_bc`.

## Global modes

`itpa/global_compare.py` runs MILCA's `alfven_global` on the ITPA-EP TAE case
(Koenies et al. 2018, VMEC++ ns = 201) against ALFVEX on the same boozmn:
TAE 65.6852 kHz (MILCA, converged) and 65.6835 kHz (ALFVEX, 200 linear
elements), see `itpa/global/summary.json` and `itpa_tae.png`.
