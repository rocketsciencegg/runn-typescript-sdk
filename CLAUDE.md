# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Auto-generated TypeScript SDK for the [Runn API](https://api.runn.io) (resource planning and project management). Generated from an OpenAPI spec (`runn.json`) using OpenAPI Generator v7.19.0 with the `typescript-axios` template. Uses Axios as the HTTP client.

## Build Commands

```bash
pnpm install           # Install dependencies from pnpm-lock.yaml
pnpm run build         # Empty dist/, then compile: dist/ (CommonJS) and dist/esm (ES modules)
just refresh           # Download Runn's spec into runn.json, regenerate + compile
just build             # Full regeneration: generate SDK from runn.json OpenAPI spec + compile
just compile           # Compile TypeScript only (no regeneration)
just install-jdk       # Install system dependencies (openjdk via Homebrew)
just clean             # Remove dist/ directory
```

There are **no tests, linting, or formatting** configured. Source files contain `/* tslint:disable */` / `/* eslint-disable */` markers from the generator.

Installs use pnpm `12.25.1` (`packageManager`). `pnpm-workspace.yaml` sets `minimumReleaseAge` to `10080` (7 days) with no exclude list, so a release younger than that is not installed.

## Architecture

All TypeScript source files in the root directory are **auto-generated** from the OpenAPI spec. Do not manually edit these files — changes will be overwritten on next `just build`.

| File | Purpose |
|------|---------|
| `api.ts` | `DefaultApi` class with 200+ methods (the main SDK surface) |
| `configuration.ts` | `Configuration` class for auth setup (bearer token) |
| `base.ts` | `BaseAPI` base class, `RequiredError`, server config |
| `common.ts` | Internal utilities (auth, serialization, request helpers) |
| `index.ts` | Re-exports from `api.ts` and `configuration.ts` |

**Key files that are NOT auto-generated:**
- `justfile` — build/generation orchestration
- `tsconfig.json` and `tsconfig.esm.json` — the CommonJS and ES module builds. Both outputs are committed; `scripts/esm-package.json` is copied to `dist/esm/package.json`, so Node reads that folder as ES modules
- `scripts/check-package.mjs` — checks that `require()`, `import` and the older deep paths all load (runs in CI)
- `runn.json` — OpenAPI spec the SDK is generated from: Runn's download (https://developer.runn.io/openapi) with our method names. Do not hand-edit it; `just fetch-spec` overwrites it
- `scripts/merge_spec.py` — keeps the `operationId` (so the method name) of every operation already in `runn.json`, because Runn renames them. Prints what was added and removed
- `pnpm-lock.yaml` — dependency lockfile
- `pnpm-workspace.yaml` — pnpm settings (`minimumReleaseAge`)
- `.openapi-generator-ignore` — controls which files the generator preserves
- `.github/` — CI/CD workflows and Dependabot config
- `LICENSE` — MIT license

## SDK Usage Patterns

Authentication uses bearer token via `Configuration.accessToken`. Every API call requires `acceptVersion: '1.0.0'` in the request parameters object.

```typescript
import { DefaultApi, Configuration } from 'runn-typescript-sdk';

const config = new Configuration({ accessToken: process.env.RUNN_API_KEY });
const api = new DefaultApi(config);

const people = await api.listPeople({ acceptVersion: '1.0.0', limit: 50 });
// response.data: { values: T[], nextCursor?: string, hasMore: boolean }
```

All methods follow the pattern: `api.methodName({ acceptVersion, ...params }, axiosOptions?)` returning `Promise<AxiosResponse<T>>`. List endpoints return cursor-based pagination with `{ values, nextCursor, hasMore }`.

## Key Conventions

- Entity IDs are numbers, dates are ISO 8601 `YYYY-MM-DD`, time values are in minutes
- API categories: People/Teams, Projects/Clients, Assignments, Actuals (time tracking), Roles/Skills, Reporting, Custom Fields, Time Off, Contracts, Views
- Bulk operations available for actuals (`createActualsBulk`) and clients (`createClientsBulk`)
- See `docs/` for the full method reference
