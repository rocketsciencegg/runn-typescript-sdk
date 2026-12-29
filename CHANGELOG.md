# Changelog

## 2.1.0

### Added

- **ES module build.** `dist/esm` holds the same code as ES modules, for Node and for bundlers. `import` loads it through `exports`, and `module` points to it. With `"sideEffects": false`, a bundler keeps only what you use, for example the request builders without the client class.
- `require()` still loads the CommonJS build in `dist/`, and `main` is unchanged. Deep imports such as `dist/api` and `dist/api.js` keep working.

### Fixed

- `dist/src` is gone. It was a stale copy of the SDK, committed by mistake in v1.2.0 and never rebuilt. Nothing in the package used it. The build now empties `dist/` first, and CI fails on files the build does not produce.

### Good to know

- **TypeScript may report errors it missed before.** With `"module": "esnext"` and `"moduleResolution": "bundler"`, the CommonJS typings did not resolve axios, and with `skipLibCheck` every response silently became `any`. The ES module typings fix that, so responses now have their real types.
- In Node, `import` now loads the ES modules, which have no default export. Use named imports (`import { Configuration } from 'runn-typescript-sdk'`), as the README shows. `import sdk from 'runn-typescript-sdk'` worked in Node by accident of CommonJS and does not any more; write `import * as sdk`.
- A program that both imports and requires the package loads two copies, so `instanceof` does not match across them.
- The generated files now import each other with a `.js` extension (generator option `importFileExtension`).

## 2.0.0

Refreshed from Runn's own OpenAPI download (https://developer.runn.io/openapi). 215 operations (was 196).

### Breaking

- `createHolidayTimeOff` and `deleteHolidayTimeOff` are gone: Runn no longer documents `POST /time-offs/holidays/` and `DELETE /time-offs/holidays/{timeOffId}`. The `TimeOffHolidayInput` type goes with them.
- Fields that Runn can return as `null` now say so: `nextCursor` on every list, `Project.budget`, `Project.expensesBudget`, `Person.teamId`, `Contract.endDate`, `Actual.phaseId`, `Assignment.workstreamId`, `User.firstName`, custom field values and others. Strict TypeScript code has to handle them.
- `PersonRequestStatusEnum` is now `PersonRequestStatus`.
- Some generated names for inline types changed, for example `listProjects` returns `ListProjects200Response` (was `ListClientProjects200Response`).

No method that still exists changed its name or its arguments. Runn renamed 44 operations in its spec; `scripts/merge_spec.py` keeps ours.

### Added

- Contracts: `createContract`, `updatePersonContract`, `deleteContract`.
- Phase budget roles: `listPhaseBudgetRoles`, `listProjectPhaseBudgetRoles`, `getProjectPhaseBudgetRole`, `createProjectPhaseBudgetRole`, `updateProjectPhaseBudgetRole`, `deleteProjectPhaseBudgetRole`, `upsertProjectPhaseBudgetRolesBulk`, `deleteProjectPhaseBudgetRolesBulk`.
- `rescheduleProjectPhase`, `createProjectRate`, `deleteProjectRate`, `deleteProjectOtherExpense`, `updateUser`, `createPeopleSkills`, `updatePeopleSkill`, `deletePeopleSkill`, `listPersonReports`, `listProjectReports`.
- `listProjects` filters `query`, `clientId`, `personId` and `includeTotal`; `modifiedAfter` on milestones and other project lists.
- `budgetMethod`, `noPhaseRevenueBudget` and `noPhaseExpensesBudget` on projects; `appliesTo` on custom fields; `isPlaceholder` on people; `account` on `getCurrentUser`.
- `just refresh` downloads the spec and regenerates.
