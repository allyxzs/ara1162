<p align="center"><img src="assets/demo.gif" alt="ARA 1162 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1162 logo" width="120"></p>

# ARA 1162 — Diário de Gestantes

**Pétalas ao redor das suas semanas — sintomas, humor e sono, com privacidade.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1162/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1162 analisa um diário de gestante: intensidade de sintomas, humor e sono por semana, com médias, tendência, semana de pico e avisos gentis que sugerem conversar com um profissional quando a intensidade está alta ou subindo.

- Interface rosa de pétalas ao redor da média semanal
- Médias, tendência, semana de pico e avisos gentis
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código

## Interface

![ARA 1162](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python, só biblioteca padrão)

```bash
./bin/ara1162 demo
./bin/ara1162 analyze exemplo/diario.json
./bin/ara1162 grafico assets/grafico.svg
./bin/ara1162 serve   # http://127.0.0.1:11620
make check
```

## Demo determinística

```text
ARA 1162 — Diário de Gestantes (demo, 2026-12-17)
- week 20  intensity 3  mood 7  sleep 7.5h
- week 21  intensity 4  mood 7  sleep 7h
- week 22  intensity 6  mood 6  sleep 6.5h
- week 23  intensity 5  mood 8  sleep 7.5h
- week 24  intensity 4  mood 8  sleep 8h
- week 25  intensity 3  mood 8  sleep 8h
avg intensity 4.2 · avg mood 7.3 · avg sleep 7.4h · trend -0.3 · peak week 22
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | verificação de saúde `{"ok":true,"agente":"ara1162","porta":11620}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/analyze` | analisa registros do diário |

## Testes

```bash
make check
```

Núcleo, API, dicionários trilíngues e READMEs são cobertos pelos testes.

## Privacidade

Tudo roda na sua máquina, só em `127.0.0.1`. Sem contas, sem telemetria, sem chamadas de rede externa; seus dados nunca saem do computador.

## Limites honestos

Não substitui obstetra nem qualquer profissional de saúde. Apenas organiza as informações que você fornece; diante de sintomas, dor, sangramento, redução dos movimentos do bebê ou qualquer preocupação, procure atendimento profissional sem demora.

## Licença

MIT — veja [LICENSE](LICENSE).
