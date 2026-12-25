# Guia de Emergências Pet · ARA 4194

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara4194/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara4194/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Guia de Emergências Pet logo">

**Guia interativo de emergências pet com orientações educativas, mitos e verdades e perguntas frequentes.** Crystal, local-first, trilingual (EN/PT/ES).

## O que faz

Guia interativo de emergências pet com orientações educativas, mitos e verdades e perguntas frequentes. A demo é offline e determinística: mesma entrada, mesma saída, sempre.

- Mitos viajam mais rápido que fatos: confira qualquer dica com o veterinário ou uma fonte confiável de saúde animal antes de testar.
- Numa emergência de verdade, não use este app primeiro: ligue para o veterinário ou a clínica de emergência mais próxima e vá. Esta ferramenta só ajuda a preparar contatos e kits antes.
- Progresso é informação, não pressão: uma semana mais lenta é dado para o plano, nunca falha de cuidado.
- Tudo fica neste aparelho: exporte um backup JSON local sob seu controle; nada sobre seu pet ou você é enviado a lugar nenhum.

![Print da interface](assets/print.png)

## Como rodar

Você precisa do [Crystal](https://crystal-lang.org/install/) 1.10+ (sem shards, só stdlib).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Depois abra <http://127.0.0.1:41940> — inglês padrão, PT/ES no seletor (preferência salva).

## Exemplo real (demo determinística)

Entradas (veja `exemplo/entrada.json`):

- **Tópicos do guia** = `12.0`
- **Tópicos lidos** = `9.0`
- **Tópicos por semana** = `2.0`
- **Semanas de leitura** = `4.0`

Saídas:

- **Tópicos restantes**: `3.0`
- **Necessário por semana**: `0.75`
- **Projeção de tópicos lidos**: `12.0`
- **Lido até aqui (%)**: `75.0`

```console
$ ./bin/ara4194 demo
Pet Emergencies Guide
{"agent": "ara4194", "name": "Pet Emergencies Guide", "inputs": [12.0, 9.0, 2.0, 4.0], "result": [3.0, 0.75, 12.0, 75.0]}
$ ./bin/ara4194 calculate 12.0 9.0 2.0 4.0 1
```

![Figura principal por ritmo](assets/grafico.svg)

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agent":"ara4194","port":41940}` |
| `GET /api/demo` | Deterministic demo as JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Arquitetura

Programa Crystal único: núcleo de cálculo puro, CLI e `HTTP::Server` da stdlib ligado só em `127.0.0.1`. A página trilíngue (inglês padrão, PT, ES, preferência salva em `localStorage`) vai embutida no binário; a mesma fórmula roda no navegador, na CLI e em `POST /api/calculate`, e os testes prendem os três aos mesmos números.

## Privacidade

Local e privado: sem conta, sem nuvem, sem telemetria, sem requisições externas. Dados do seu pet e seus nunca saem desta máquina; exportar e importar são arquivos JSON locais sob seu controle.

## Limites honestos

Ferramenta educativa e local: não substitui o veterinário e não dá diagnóstico nem tratamento. Decisões de saúde são com o veterinário; numa emergência, procure atendimento veterinário imediatamente. Numa emergência de verdade, não use este app primeiro: ligue para o veterinário ou a clínica de emergência mais próxima e vá. Esta ferramenta só ajuda a preparar contatos e kits antes.

## Testes

`make check` roda `crystal tool format --check`, `crystal spec` (conta central com caso conferido à mão, fator de ritmo, validação, limites educativos nos três idiomas, export/import local, página trilíngue, exemplo de acessibilidade - link de pular, foco visível, aria-live, movimento reduzido, texto alternativo - READMEs ligados, gráfico determinístico), a demo, um diff do gráfico e um build limpo.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (41xx · Pets, Animais Domésticos & Cuidado Animal).
