# Pet Emergencies Guide · ARA 4194

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara4194/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara4194/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Pet Emergencies Guide logo">

**Interactive guide to pet emergencies with educational guidance, myths vs facts and FAQs.** Crystal, local-first, trilingual (EN/PT/ES).

## What it does

Interactive guide to pet emergencies with educational guidance, myths vs facts and FAQs. The demo is offline and deterministic: same input, same output, every time.

- Myths travel faster than facts: check any tip against your veterinarian or a trusted animal-health source before trying it.
- In a real emergency, do not use this app first: call your veterinarian or the nearest emergency clinic and go. This tool only helps you prepare contacts and kits in advance.
- Progress is information, not pressure: a slower week is data for the plan, never a failure of care.
- Everything stays on this device: export a local JSON backup you control; nothing about your pet or you is sent anywhere.

![Screenshot](assets/print.png)

## Run it

You need [Crystal](https://crystal-lang.org/install/) 1.10+ (no shards, stdlib only).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Then open <http://127.0.0.1:41940> — EN by default, PT/ES in the selector (preference saved).

## Real example (deterministic demo)

Inputs (see `exemplo/entrada.json`):

- **Guide topics** = `12.0`
- **Topics read** = `9.0`
- **Topics per week** = `2.0`
- **Weeks of reading** = `4.0`

Outputs:

- **Topics remaining**: `3.0`
- **Needed per week**: `0.75`
- **Projected topics read**: `12.0`
- **Read so far (%)**: `75.0`

```console
$ ./bin/ara4194 demo
Pet Emergencies Guide
{"agent": "ara4194", "name": "Pet Emergencies Guide", "inputs": [12.0, 9.0, 2.0, 4.0], "result": [3.0, 0.75, 12.0, 75.0]}
$ ./bin/ara4194 calculate 12.0 9.0 2.0 4.0 1
```

![Headline figure by pace](assets/grafico.svg)

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agent":"ara4194","port":41940}` |
| `GET /api/demo` | Deterministic demo as JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Architecture

Single Crystal program: pure calculation core, CLI, and a stdlib `HTTP::Server` bound to `127.0.0.1` only. The trilingual page (EN default, PT, ES, preference saved in `localStorage`) is embedded in the binary; the same formula runs in the browser, the CLI and `POST /api/calculate`, and specs pin all three to the same numbers.

## Privacy

Local-first and private: no account, no cloud, no telemetry, no external requests. Data about your pet and about you never leaves this machine; export and import are local JSON files you control.

## Honest limits

Educational, local-first tool: it does not replace a veterinarian and gives no diagnosis or treatment. Health decisions belong with your vet; in an emergency, seek veterinary care immediately. In a real emergency, do not use this app first: call your veterinarian or the nearest emergency clinic and go. This tool only helps you prepare contacts and kits in advance.

## Tests

`make check` runs `crystal tool format --check`, `crystal spec` (core math with a hand-checked case, pace factor, validation, educational limits in the three languages, local export/import, trilingual page, accessibility example - skip link, visible focus, aria-live, reduced motion, alt text - linked READMEs, deterministic chart), the demo, a chart diff and a clean build.

## License

MIT © 2026 allyxzs. Part of the ARA family (41xx · Pets, Domestic Animals & Animal Care).
