<p align="center"><img src="assets/demo.gif" alt="ARA 1822 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1822 logo" width="120"></p>

# ARA 1822 — Planificador de Ruta en Autocaravana

**Paradas nocturnas, conexiones y límites de altura — revisados antes de rodar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1822/actions/workflows/ci.yml/badge.svg)

## Qué hace

Planifica una ruta en autocaravana desde tus paradas: distancias entre tramos, días de conducción, bloqueos de altura, cobertura de agua/electricidad y coste de las noches.

- Panel oscuro premium con metáfora visual propia, números grandes y tarjetas de cristal
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión
- Gráfico (`assets/grafico.svg`) generado por el propio código, verificado byte a byte

## Interfaz

![ARA 1822](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1822 demo
./bin/ara1822 plan exemplo/rota.json
./bin/ara1822 grafico assets/grafico.svg
./bin/ara1822 serve   # http://127.0.0.1:18220
make check
```

## Demo determinista

```text
ARA 1822 — Motorhome Route Planner (demo, 2026-12-18)
- name=Lagoa Serena · km_from_start=0 · leg_km=0 · status=ok · hookups=water+power+sewer · cost=90
- name=Ponte Baixa · km_from_start=210 · leg_km=210 · status=blocked · hookups=power · cost=30
- name=Serra Alta · km_from_start=560 · leg_km=350 · status=caution · hookups=water+power · cost=165
- name=Vale do Rio · km_from_start=790 · leg_km=230 · status=ok · hookups=— · cost=0
- name=Praia do Farol · km_from_start=1040 · leg_km=250 · status=ok · hookups=water+power+sewer · cost=280
total_km=1040km · nights=11 · total_cost=565 · hookup_pct=82% · longest_leg_km=350km · driving_days=4
verdict=blocked warnings=w_height_blocked,w_long_leg
```

## Ejemplo de entrada

Mira [`exemplo/`](exemplo/): datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Edita el JSON en la página o pasa tu archivo al comando `plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | comprobación de salud |
| GET | `/api/demo` | resultado de la demo determinista |
| POST | `/api/plan` | analiza tu plan en JSON |

Health returns `{"ok":true,"agente":"ara1822","porta":18220}`.

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Razona solo sobre paradas y límites que escribes. No conoce cierres en vivo, restricciones reales de altura ni disponibilidad en campings: confirma siempre con la señalización oficial y el camping.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
