<p align="center"><img src="assets/demo.gif" alt="ARA 1822 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1822 logo" width="120"></p>

# ARA 1822 — Planejador de Rota de Motorhome

**Pernoites, ligações e limites de altura — conferidos antes de rodar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1822/actions/workflows/ci.yml/badge.svg)

## O que faz

Planeja uma rota de motorhome a partir das suas paradas: distâncias entre trechos, dias de direção, bloqueios de altura, cobertura de água/energia e custo dos pernoites.

- Dashboard escuro premium com metáfora visual própria, números grandes e cartões de vidro
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline
- Gráfico (`assets/grafico.svg`) gerado pelo próprio código, conferido byte a byte

## Interface

![ARA 1822](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1822 demo
./bin/ara1822 plan exemplo/rota.json
./bin/ara1822 grafico assets/grafico.svg
./bin/ara1822 serve   # http://127.0.0.1:18220
make check
```

## Demo determinística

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

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Edite o JSON na página ou passe seu arquivo ao comando `plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | verificação de saúde |
| GET | `/api/demo` | resultado da demo determinística |
| POST | `/api/plan` | analisa seu plano em JSON |

Health returns `{"ok":true,"agente":"ara1822","porta":18220}`.

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Ele raciocina só sobre paradas e limites que você digita. Não conhece interdições ao vivo, restrições reais de altura nem vagas em campings — confirme sempre na sinalização oficial e no camping.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
