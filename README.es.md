<p align="center"><img src="assets/demo.gif" alt="ARA 1162 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1162 logo" width="120"></p>

# ARA 1162 — Diario de Embarazo

**Pétalos alrededor de tus semanas — síntomas, ánimo y sueño, con privacidad.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1162/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1162 analiza un diario de embarazo: intensidad de síntomas, ánimo y sueño por semana, con promedios, tendencia, semana pico y avisos suaves que sugieren hablar con un profesional cuando la intensidad es alta o sube.

- Interfaz rosa de pétalos alrededor del promedio semanal
- Promedios, tendencia, semana pico y avisos suaves
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1162](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Solo biblioteca estándar. (Python, solo biblioteca estándar)

```bash
./bin/ara1162 demo
./bin/ara1162 analyze exemplo/diario.json
./bin/ara1162 grafico assets/grafico.svg
./bin/ara1162 serve   # http://127.0.0.1:11620
make check
```

## Demo determinista

```text
ARA 1162 — Diario de Embarazo (demo, 2026-12-17)
- week 20  intensity 3  mood 7  sleep 7.5h
- week 21  intensity 4  mood 7  sleep 7h
- week 22  intensity 6  mood 6  sleep 6.5h
- week 23  intensity 5  mood 8  sleep 7.5h
- week 24  intensity 4  mood 8  sleep 8h
- week 25  intensity 3  mood 8  sleep 8h
avg intensity 4.2 · avg mood 7.3 · avg sleep 7.4h · trend -0.3 · peak week 22
```

## Ejemplo de entrada

Consulta [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | comprobación de estado `{"ok":true,"agente":"ara1162","porta":11620}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/analyze` | analiza registros del diario |

## Pruebas

```bash
make check
```

El núcleo, la API, los diccionarios trilingües y los README están cubiertos por las pruebas.

## Privacidad

Todo funciona en tu máquina, solo en `127.0.0.1`. Sin cuentas, sin telemetría, sin llamadas de red externa; tus datos nunca salen del ordenador.

## Límites honestos

No sustituye a un obstetra ni a ningún profesional de la salud. Solo organiza la información que aportas; ante síntomas, dolor, sangrado, reducción de los movimientos del bebé o cualquier preocupación, busca atención profesional sin demora.

## Licencia

MIT — consulta [LICENSE](LICENSE).
