# Changelog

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
