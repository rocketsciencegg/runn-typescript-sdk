# DefaultApi

All URIs are relative to *https://api.runn.io*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**addPeopleToSkill**](#addpeopletoskill) | **POST** /skills/{skillId}/people/ | Add people to a skill|
|[**addPersonSkill**](#addpersonskill) | **POST** /people/{personId}/skills/ | Add a skill to a person or placeholder|
|[**addPersonToProject**](#addpersontoproject) | **POST** /people/{personId}/projects/ | Add project to a person or placeholder|
|[**addPersonToTeam**](#addpersontoteam) | **POST** /people/{personId}/teams/ | Add a person or placeholder to a team|
|[**addPlaceholderSkill**](#addplaceholderskill) | **POST** /placeholders/{placeholderId}/skills/ | Add a skill to a placeholder|
|[**addPlaceholderToTeam**](#addplaceholdertoteam) | **POST** /placeholders/{placeholderId}/teams/ | Add a placeholder to a team|
|[**addProjectTagToProject**](#addprojecttagtoproject) | **POST** /project-tags/{projectTagId}/project/{projectId} | Add a project tag to a project|
|[**addWorkstreamToProject**](#addworkstreamtoproject) | **POST** /projects/{projectId}/project-workstreams/{workstreamId}/ | Add a workstream to a project|
|[**allocateViewToUser**](#allocateviewtouser) | **POST** /users/{userId}/views/{viewId} | Allocate a view to a user|
|[**convertLegacyId**](#convertlegacyid) | **GET** /legacy-id/{model}/{legacyId} | Convert a legacy ID from API v0 to a new ID|
|[**createActual**](#createactual) | **POST** /actuals/ | Create or overwrite an actual|
|[**createActualsBulk**](#createactualsbulk) | **POST** /actuals/bulk/ | Create or overwrite actuals in bulk|
|[**createAssignment**](#createassignment) | **POST** /assignments/ | Create an assignment|
|[**createCheckboxCustomField**](#createcheckboxcustomfield) | **POST** /custom-fields/checkbox/ | Create a checkbox custom field|
|[**createClient**](#createclient) | **POST** /clients/ | Create a client|
|[**createClientsBulk**](#createclientsbulk) | **POST** /clients/bulk/ | Create clients in bulk|
|[**createContract**](#createcontract) | **POST** /contracts/ | Add a new contract to a person|
|[**createDateCustomField**](#createdatecustomfield) | **POST** /custom-fields/date/ | Create a date custom field|
|[**createInvitation**](#createinvitation) | **POST** /invitations/ | Create an invitation for a user|
|[**createLeaveTimeOff**](#createleavetimeoff) | **POST** /time-offs/leave/ | Create a leave time off|
|[**createLeaveTimeOffsBulk**](#createleavetimeoffsbulk) | **POST** /time-offs/leave/bulk/ | Create leave time offs in bulk|
|[**createNoteForProject**](#createnoteforproject) | **POST** /projects/{projectId}/notes/ | Create a project note|
|[**createPeopleSkills**](#createpeopleskills) | **POST** /people/skills/ | Add skills to people or placeholders|
|[**createPeopleTag**](#createpeopletag) | **POST** /people-tags/ | Create a people tag|
|[**createPerson**](#createperson) | **POST** /people/ | Create a person|
|[**createPersonContract**](#createpersoncontract) | **POST** /people/{personId}/contracts/ | Add a new contract to a person|
|[**createPlaceholder**](#createplaceholder) | **POST** /placeholders/ | Create a placeholder|
|[**createProject**](#createproject) | **POST** /projects/ | Create a project|
|[**createProjectBudgetRole**](#createprojectbudgetrole) | **POST** /projects/{projectId}/budget-roles/ | Create a project budget role|
|[**createProjectMilestone**](#createprojectmilestone) | **POST** /projects/{projectId}/milestones/ | Create a milestone for a project|
|[**createProjectOtherExpense**](#createprojectotherexpense) | **POST** /projects/{projectId}/other-expenses/ | Create an other expense for a project|
|[**createProjectPersonRequest**](#createprojectpersonrequest) | **POST** /projects/{projectId}/person-requests/ | Create a person request on a project|
|[**createProjectPhase**](#createprojectphase) | **POST** /projects/{projectId}/phases/ | Create a phase for a project|
|[**createProjectPhaseBudgetRole**](#createprojectphasebudgetrole) | **POST** /projects/{projectId}/phase-budget-roles/ | Create a phase budget role|
|[**createProjectRate**](#createprojectrate) | **POST** /projects/{projectId}/project-rates/ | Create a rate for a role on a project|
|[**createProjectTag**](#createprojecttag) | **POST** /project-tags/ | Create a project tag|
|[**createRateCard**](#createratecard) | **POST** /rate-cards/ | Create a rate card|
|[**createRole**](#createrole) | **POST** /roles/ | Create a role|
|[**createSelectCustomField**](#createselectcustomfield) | **POST** /custom-fields/select/ | Create a select custom field|
|[**createSelectCustomFieldOption**](#createselectcustomfieldoption) | **POST** /custom-fields/select/{selectFieldId}/options | Create a select custom field option|
|[**createSkill**](#createskill) | **POST** /skills/ | Create a skill|
|[**createTeam**](#createteam) | **POST** /teams/ | Create a team|
|[**createTextCustomField**](#createtextcustomfield) | **POST** /custom-fields/text/ | Create a text custom field|
|[**createWorkstream**](#createworkstream) | **POST** /workstreams/ | Create a workstream|
|[**deleteActual**](#deleteactual) | **DELETE** /actuals/{actualId}/ | Delete a specific actual|
|[**deleteAssignment**](#deleteassignment) | **DELETE** /assignments/{assignmentId}/ | Delete an assignment|
|[**deleteCheckboxCustomField**](#deletecheckboxcustomfield) | **DELETE** /custom-fields/checkbox/{checkboxFieldId} | Delete a checkbox custom field|
|[**deleteContract**](#deletecontract) | **DELETE** /contracts/{contractId} | Delete a contract|
|[**deleteDateCustomField**](#deletedatecustomfield) | **DELETE** /custom-fields/date/{dateFieldId} | Delete a date custom field|
|[**deleteInvitation**](#deleteinvitation) | **DELETE** /invitations/{invitationId} | Delete an invitation|
|[**deleteLeaveTimeOff**](#deleteleavetimeoff) | **DELETE** /time-offs/leave/{timeOffId}/ | Delete a leave time off|
|[**deleteLeaveTimeOffsBulk**](#deleteleavetimeoffsbulk) | **DELETE** /time-offs/leave/bulk/ | Delete leave time offs in bulk|
|[**deletePeopleSkill**](#deletepeopleskill) | **DELETE** /people/skills/ | Remove a skill from a person or placeholder|
|[**deletePeopleTag**](#deletepeopletag) | **DELETE** /people-tags/{peopleTagId} | Delete a people tag|
|[**deletePerson**](#deleteperson) | **DELETE** /people/{personId} | Delete a person or placeholder|
|[**deletePersonContract**](#deletepersoncontract) | **DELETE** /people/{personId}/contracts/{contractId} | Delete a contract for a person|
|[**deleteProject**](#deleteproject) | **DELETE** /projects/{projectId}/ | Delete a project|
|[**deleteProjectBudgetRole**](#deleteprojectbudgetrole) | **DELETE** /projects/{projectId}/budget-roles/{roleId} | Delete a project budget role|
|[**deleteProjectMilestone**](#deleteprojectmilestone) | **DELETE** /projects/{projectId}/milestones/{milestoneId} | Delete a milestone for a project|
|[**deleteProjectOtherExpense**](#deleteprojectotherexpense) | **DELETE** /projects/{projectId}/other-expenses/{otherExpenseId}/ | Delete an other expense on a project|
|[**deleteProjectPhase**](#deleteprojectphase) | **DELETE** /projects/{projectId}/phases/{phaseId} | Delete a phase for a project|
|[**deleteProjectPhaseBudgetRole**](#deleteprojectphasebudgetrole) | **DELETE** /projects/{projectId}/phase-budget-roles/{phaseBudgetRoleId} | Delete a phase budget role|
|[**deleteProjectPhaseBudgetRolesBulk**](#deleteprojectphasebudgetrolesbulk) | **DELETE** /projects/{projectId}/phase-budget-roles/bulk/ | Delete phase budget roles in bulk|
|[**deleteProjectRate**](#deleteprojectrate) | **DELETE** /projects/{projectId}/project-rates/{projectRateId}/ | Delete a rate for a role on a project|
|[**deleteRateCard**](#deleteratecard) | **DELETE** /rate-cards/{rateCardId} | Delete a rate card|
|[**deleteRosteredTimeOff**](#deleterosteredtimeoff) | **DELETE** /time-offs/rostered-off/{timeOffId} | Delete a rostered time off|
|[**deleteSelectCustomField**](#deleteselectcustomfield) | **DELETE** /custom-fields/select/{selectFieldId} | Delete a select custom field|
|[**deleteSelectCustomFieldOption**](#deleteselectcustomfieldoption) | **DELETE** /custom-fields/select/{selectFieldId}/options/{selectOptionId} | Delete a select custom field option|
|[**deleteSkill**](#deleteskill) | **DELETE** /skills/{skillId} | Delete a skill|
|[**deleteTeam**](#deleteteam) | **DELETE** /teams/{teamId}/ | Delete a team|
|[**deleteTextCustomField**](#deletetextcustomfield) | **DELETE** /custom-fields/text/{textFieldId} | Delete a text custom field|
|[**deleteUser**](#deleteuser) | **DELETE** /users/{userId} | Delete a user|
|[**deleteWorkstream**](#deleteworkstream) | **DELETE** /workstreams/{workstreamId}/ | Delete a workstream|
|[**getClient**](#getclient) | **GET** /clients/{clientId} | Show a client|
|[**getCurrentUser**](#getcurrentuser) | **GET** /me/ | Who am I?|
|[**getHolidayGroup**](#getholidaygroup) | **GET** /holiday-groups/{holidayGroupId} | Show a holiday group|
|[**getLeaveTimeOff**](#getleavetimeoff) | **GET** /time-offs/leave/{timeOffId}/ | Show a leave time off|
|[**getPeopleTag**](#getpeopletag) | **GET** /people-tags/{peopleTagId} | Show a people tag|
|[**getPerson**](#getperson) | **GET** /people/{personId} | Show a person or placeholder|
|[**getPersonCurrentContract**](#getpersoncurrentcontract) | **GET** /people/{personId}/contracts/current | Show current contract for a person|
|[**getPersonCurrentTeam**](#getpersoncurrentteam) | **GET** /people/{personId}/teams/current | Show current team for a person or placeholder|
|[**getPersonHoursReport**](#getpersonhoursreport) | **GET** /reports/hours/people/{personId} | Get by-day entries for a person with assignments and actuals|
|[**getPersonReport**](#getpersonreport) | **GET** /reports/people/{personId}/ | Show metrics (beta)|
|[**getProject**](#getproject) | **GET** /projects/{projectId} | Show a project|
|[**getProjectBudgetRole**](#getprojectbudgetrole) | **GET** /projects/{projectId}/budget-roles/{roleId} | Get a project budget role|
|[**getProjectHoursReport**](#getprojecthoursreport) | **GET** /reports/hours/projects/{projectId} | Get by-day entries for a project with assignments and actuals|
|[**getProjectPersonRequest**](#getprojectpersonrequest) | **GET** /projects/{projectId}/person-requests/{personRequestId} | Show a single person request for a project|
|[**getProjectPhase**](#getprojectphase) | **GET** /projects/{projectId}/phases/{phaseId} | Show a phase for a project|
|[**getProjectPhaseBudgetRole**](#getprojectphasebudgetrole) | **GET** /projects/{projectId}/phase-budget-roles/{phaseBudgetRoleId} | Get a phase budget role|
|[**getProjectReport**](#getprojectreport) | **GET** /reports/projects/{projectId}/ | Show metrics (beta)|
|[**getProjectTag**](#getprojecttag) | **GET** /project-tags/{projectTagId} | Show a project tag|
|[**getProjectTimesheetLock**](#getprojecttimesheetlock) | **GET** /projects/{projectId}/timesheet-lock/ | Show a timesheet lock for a project|
|[**getProjectTotalsReport**](#getprojecttotalsreport) | **GET** /reports/totals/projects/{projectId} | Show totals for a project with assignments and actuals|
|[**getProjectWorkstream**](#getprojectworkstream) | **GET** /projects/{projectId}/project-workstreams/{workstreamId}/ | View project workstream|
|[**getRateCard**](#getratecard) | **GET** /rate-cards/{rateCardId} | Show a rate card|
|[**getRole**](#getrole) | **GET** /roles/{roleId} | Show a role|
|[**getSkill**](#getskill) | **GET** /skills/{skillId} | Show a skill|
|[**getTeam**](#getteam) | **GET** /teams/{teamId}/ | Show a team|
|[**getUser**](#getuser) | **GET** /users/{userId} | Show a user|
|[**getWorkstream**](#getworkstream) | **GET** /workstreams/{workstreamId}/ | Show a workstream|
|[**listActuals**](#listactuals) | **GET** /actuals/ | List actuals|
|[**listAssignments**](#listassignments) | **GET** /assignments/ | List assignments|
|[**listBudgetRoles**](#listbudgetroles) | **GET** /budget-roles/ | List budget roles|
|[**listCheckboxCustomFields**](#listcheckboxcustomfields) | **GET** /custom-fields/checkbox/ | List checkbox custom fields|
|[**listClientProjects**](#listclientprojects) | **GET** /clients/{clientId}/projects/ | List a client\&#39;s projects|
|[**listClients**](#listclients) | **GET** /clients/ | List clients|
|[**listContracts**](#listcontracts) | **GET** /contracts/ | List contracts|
|[**listDateCustomFields**](#listdatecustomfields) | **GET** /custom-fields/date/ | List date custom fields|
|[**listEvents**](#listevents) | **GET** /activity-log/ | List events|
|[**listHolidayGroupHolidays**](#listholidaygroupholidays) | **GET** /holiday-groups/{holidayGroupId}/holidays | Show holidays for a holiday group|
|[**listHolidayGroups**](#listholidaygroups) | **GET** /holiday-groups/ | List holiday groups|
|[**listHolidayTimeOffs**](#listholidaytimeoffs) | **GET** /time-offs/holidays/ | List holiday time offs|
|[**listInvitations**](#listinvitations) | **GET** /invitations/ | List invitations|
|[**listLeaveTimeOffs**](#listleavetimeoffs) | **GET** /time-offs/leave/ | List leave time offs|
|[**listMilestones**](#listmilestones) | **GET** /milestones/ | List project milestones|
|[**listNotesForProject**](#listnotesforproject) | **GET** /projects/{projectId}/notes/ | List notes for a project|
|[**listOtherExpenses**](#listotherexpenses) | **GET** /other-expenses/ | List other expenses|
|[**listPeople**](#listpeople) | **GET** /people/ | List people|
|[**listPeopleCurrentContracts**](#listpeoplecurrentcontracts) | **GET** /people/contracts/current | List people current contracts|
|[**listPeopleCustomFields**](#listpeoplecustomfields) | **GET** /people/custom-fields | List people custom fields|
|[**listPeopleNotes**](#listpeoplenotes) | **GET** /people/notes | List people notes|
|[**listPeopleSkills**](#listpeopleskills) | **GET** /people/skills | List people skills|
|[**listPeopleTags**](#listpeopletags) | **GET** /people-tags/ | List people tags|
|[**listPersonActuals**](#listpersonactuals) | **GET** /people/{personId}/actuals/ | List actuals for a person|
|[**listPersonAssignments**](#listpersonassignments) | **GET** /people/{personId}/assignments/ | List assignments for a person or placeholder|
|[**listPersonContracts**](#listpersoncontracts) | **GET** /people/{personId}/contracts/ | List contracts for a person|
|[**listPersonHolidays**](#listpersonholidays) | **GET** /people/{personId}/time-offs/holidays | List holidays for a person|
|[**listPersonLeave**](#listpersonleave) | **GET** /people/{personId}/time-offs/leave | List leave for a person|
|[**listPersonProjects**](#listpersonprojects) | **GET** /people/{personId}/projects/ | List projects for a person or placeholder|
|[**listPersonReports**](#listpersonreports) | **GET** /reports/people/ | List people metrics (beta)|
|[**listPersonRequests**](#listpersonrequests) | **GET** /person-requests/ | List person requests|
|[**listPersonRosteredTimeOffs**](#listpersonrosteredtimeoffs) | **GET** /people/{personId}/time-offs/rostered-off | List rostered time offs for a person|
|[**listPersonSkills**](#listpersonskills) | **GET** /people/{personId}/skills/ | List skills for a person or placeholder|
|[**listPhaseBudgetRoles**](#listphasebudgetroles) | **GET** /phase-budget-roles/ | List phase budget roles|
|[**listPhases**](#listphases) | **GET** /phases/ | List phases|
|[**listPlaceholders**](#listplaceholders) | **GET** /placeholders/ | List placeholders|
|[**listProjectActuals**](#listprojectactuals) | **GET** /projects/{projectId}/actuals/ | List actuals for a project|
|[**listProjectAssignments**](#listprojectassignments) | **GET** /projects/{projectId}/assignments/ | List assignments for a project|
|[**listProjectBudgetRoles**](#listprojectbudgetroles) | **GET** /projects/{projectId}/budget-roles/ | Get a paginated list of project budget roles for a project|
|[**listProjectCustomFields**](#listprojectcustomfields) | **GET** /projects/custom-fields | List project custom fields|
|[**listProjectMembers**](#listprojectmembers) | **GET** /project-members/ | List members of projects|
|[**listProjectMilestones**](#listprojectmilestones) | **GET** /projects/{projectId}/milestones/ | List milestones for a project|
|[**listProjectNotes**](#listprojectnotes) | **GET** /project-notes/ | List project notes|
|[**listProjectOtherExpenses**](#listprojectotherexpenses) | **GET** /projects/{projectId}/other-expenses/ | List other expenses for a project|
|[**listProjectPeople**](#listprojectpeople) | **GET** /projects/{projectId}/people/ | List people assigned to a project|
|[**listProjectPersonRequests**](#listprojectpersonrequests) | **GET** /projects/{projectId}/person-requests/ | List the person requests for a project|
|[**listProjectPhaseBudgetRoles**](#listprojectphasebudgetroles) | **GET** /projects/{projectId}/phase-budget-roles/ | List phase budget roles for a project|
|[**listProjectPhases**](#listprojectphases) | **GET** /projects/{projectId}/phases/ | List phases for a project|
|[**listProjectRates**](#listprojectrates) | **GET** /project-rates/ | List role rates|
|[**listProjectReports**](#listprojectreports) | **GET** /reports/projects/ | List project metrics (beta)|
|[**listProjectRoleRates**](#listprojectrolerates) | **GET** /projects/{projectId}/project-rates/ | List role rates for a project|
|[**listProjectTags**](#listprojecttags) | **GET** /project-tags/ | List project tags|
|[**listProjectTotalsReport**](#listprojecttotalsreport) | **GET** /reports/totals/projects/ | List totals for projects with assignments and actuals|
|[**listProjectWorkstreams**](#listprojectworkstreams) | **GET** /project-workstreams/ | List project workstreams|
|[**listProjectWorkstreamsForProject**](#listprojectworkstreamsforproject) | **GET** /projects/{projectId}/project-workstreams/ | List workstreams assigned to a project|
|[**listProjects**](#listprojects) | **GET** /projects/ | List projects|
|[**listRateCards**](#listratecards) | **GET** /rate-cards/ | List rate cards|
|[**listRoles**](#listroles) | **GET** /roles/ | List roles|
|[**listRosteredTimeOffs**](#listrosteredtimeoffs) | **GET** /time-offs/rostered-off/ | List rostered time offs|
|[**listSelectCustomFields**](#listselectcustomfields) | **GET** /custom-fields/select/ | Show a select custom field|
|[**listSkillPeople**](#listskillpeople) | **GET** /skills/{skillId}/people/ | List people for a skill|
|[**listSkills**](#listskills) | **GET** /skills/ | List skills|
|[**listTeamPeople**](#listteampeople) | **GET** /teams/{teamId}/people/ | List people in a team|
|[**listTeams**](#listteams) | **GET** /teams/ | List teams|
|[**listTextCustomFields**](#listtextcustomfields) | **GET** /custom-fields/text/ | Show a text custom field|
|[**listUserViews**](#listuserviews) | **GET** /users/{userId}/views/ | List allocated views for a user|
|[**listUsers**](#listusers) | **GET** /users/ | List users|
|[**listViews**](#listviews) | **GET** /views/ | List views|
|[**listWorkstreams**](#listworkstreams) | **GET** /workstreams/ | List workstreams|
|[**removePersonFromTeam**](#removepersonfromteam) | **DELETE** /people/{personId}/teams/{teamId} | Remove a person or placeholder from a team|
|[**removePersonSkill**](#removepersonskill) | **DELETE** /people/{personId}/skills/{skillId} | Remove a skill from a person or placeholder|
|[**removePlaceholderFromTeam**](#removeplaceholderfromteam) | **DELETE** /placeholders/{placeholderId}/teams/{teamId} | Remove a placeholder from a team|
|[**removePlaceholderSkill**](#removeplaceholderskill) | **DELETE** /placeholders/{placeholderId}/skills/{skillId} | Remove a skill from a placeholder|
|[**removeProjectTagFromProject**](#removeprojecttagfromproject) | **DELETE** /project-tags/{projectTagId}/project/{projectId} | Remove a project tag from a project|
|[**removeViewFromUser**](#removeviewfromuser) | **DELETE** /users/{userId}/views/{viewId}/ | Remove allocated view from user|
|[**removeWorkstreamFromProject**](#removeworkstreamfromproject) | **DELETE** /projects/{projectId}/project-workstreams/{workstreamId}/ | Delete project workstream|
|[**rescheduleProjectPhase**](#rescheduleprojectphase) | **PATCH** /projects/{projectId}/phases/{phaseId}/reschedule | Reschedule a phase and its assignments (beta)|
|[**updateActualTimeEntry**](#updateactualtimeentry) | **POST** /actuals/time-entry | Create or add to an existing actual|
|[**updateCheckboxCustomField**](#updatecheckboxcustomfield) | **PATCH** /custom-fields/checkbox/{checkboxFieldId} | Update a checkbox custom field|
|[**updateClient**](#updateclient) | **PATCH** /clients/{clientId} | Update a client|
|[**updateContract**](#updatecontract) | **PATCH** /contracts/{contractId} | Update a contract|
|[**updateDateCustomField**](#updatedatecustomfield) | **PATCH** /custom-fields/date/{dateFieldId} | Update a date custom field|
|[**updatePeopleSkill**](#updatepeopleskill) | **PATCH** /people/skills/ | Update the level of a person or placeholder\&#39;s skill|
|[**updatePeopleTag**](#updatepeopletag) | **PATCH** /people-tags/{peopleTagId} | Update a people tag|
|[**updatePerson**](#updateperson) | **PATCH** /people/{personId} | Update a person or placeholder|
|[**updatePersonCheckboxCustomField**](#updatepersoncheckboxcustomfield) | **PATCH** /people/{personId}/custom-fields/checkbox/ | Add a checkbox custom value to a person or placeholder|
|[**updatePersonContract**](#updatepersoncontract) | **PATCH** /people/{personId}/contracts/{contractId} | Update a contract for a person|
|[**updatePersonDateCustomField**](#updatepersondatecustomfield) | **PATCH** /people/{personId}/custom-fields/date/ | Add a date custom value to a person or placeholder|
|[**updatePersonSelectCustomField**](#updatepersonselectcustomfield) | **PATCH** /people/{personId}/custom-fields/select/ | Add custom select options to a person or placeholder|
|[**updatePersonSkill**](#updatepersonskill) | **PATCH** /people/{personId}/skills/{skillId} | Update a skill for a person or placeholder|
|[**updatePersonTextCustomField**](#updatepersontextcustomfield) | **PATCH** /people/{personId}/custom-fields/text/ | Add a text custom value to a person or placeholder|
|[**updateProject**](#updateproject) | **PATCH** /projects/{projectId} | Update a project|
|[**updateProjectBudgetRole**](#updateprojectbudgetrole) | **PATCH** /projects/{projectId}/budget-roles/{roleId} | Update a project budget role|
|[**updateProjectCheckboxCustomField**](#updateprojectcheckboxcustomfield) | **PATCH** /projects/{projectId}/custom-fields/checkbox/ | Add a checkbox custom value to a project|
|[**updateProjectDateCustomField**](#updateprojectdatecustomfield) | **PATCH** /projects/{projectId}/custom-fields/date/ | Add a date custom field value to a project|
|[**updateProjectMilestone**](#updateprojectmilestone) | **PATCH** /projects/{projectId}/milestones/{milestoneId} | Update a milestone for a project|
|[**updateProjectOtherExpense**](#updateprojectotherexpense) | **PATCH** /projects/{projectId}/other-expenses/{otherExpenseId}/ | Update an other expense on a project|
|[**updateProjectPersonRequest**](#updateprojectpersonrequest) | **PATCH** /projects/{projectId}/person-requests/{personRequestId} | Update the status of a person request on a project|
|[**updateProjectPhase**](#updateprojectphase) | **PATCH** /projects/{projectId}/phases/{phaseId} | Update a phase for a project|
|[**updateProjectPhaseBudgetRole**](#updateprojectphasebudgetrole) | **PATCH** /projects/{projectId}/phase-budget-roles/{phaseBudgetRoleId} | Update a phase budget role|
|[**updateProjectRoleRate**](#updateprojectrolerate) | **PATCH** /projects/{projectId}/project-rates/{projectRateId}/ | Update a rate for a role on a project|
|[**updateProjectSelectCustomField**](#updateprojectselectcustomfield) | **PATCH** /projects/{projectId}/custom-fields/select/ | Add a select custom field to a project|
|[**updateProjectTag**](#updateprojecttag) | **PATCH** /project-tags/{projectTagId} | Update a project tag|
|[**updateProjectTextCustomField**](#updateprojecttextcustomfield) | **PATCH** /projects/{projectId}/custom-fields/text/ | Add a text custom field value to a project|
|[**updateProjectTimesheetLock**](#updateprojecttimesheetlock) | **PATCH** /projects/{projectId}/timesheet-lock/ | Update a timesheet lock for a project|
|[**updateRateCard**](#updateratecard) | **PATCH** /rate-cards/{rateCardId} | Update a rate card|
|[**updateRole**](#updaterole) | **PATCH** /roles/{roleId} | Update a role|
|[**updateSelectCustomField**](#updateselectcustomfield) | **PATCH** /custom-fields/select/{selectFieldId} | Update a select custom field|
|[**updateSelectCustomFieldOption**](#updateselectcustomfieldoption) | **PATCH** /custom-fields/select/{selectFieldId}/options/{selectOptionId} | Update a select custom field option|
|[**updateSkill**](#updateskill) | **PATCH** /skills/{skillId} | Update a skill|
|[**updateTeam**](#updateteam) | **PATCH** /teams/{teamId}/ | Update a team|
|[**updateTextCustomField**](#updatetextcustomfield) | **PATCH** /custom-fields/text/{textFieldId} | Update a text custom field|
|[**updateUser**](#updateuser) | **PATCH** /users/{userId} | Update a user|
|[**updateWorkstream**](#updateworkstream) | **PATCH** /workstreams/{workstreamId}/ | Update a workstream|
|[**upsertProjectPhaseBudgetRolesBulk**](#upsertprojectphasebudgetrolesbulk) | **POST** /projects/{projectId}/phase-budget-roles/bulk/ | Create or update phase budget roles in bulk|

# **addPeopleToSkill**
> AddPeopleToSkill201Response addPeopleToSkill(addPeopleToSkillRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    AddPeopleToSkillRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let addPeopleToSkillRequest: AddPeopleToSkillRequest; //

const { status, data } = await apiInstance.addPeopleToSkill(
    skillId,
    acceptVersion,
    addPeopleToSkillRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **addPeopleToSkillRequest** | **AddPeopleToSkillRequest**|  | |
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**AddPeopleToSkill201Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **addPersonSkill**
> Competency addPersonSkill(addPersonSkillRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    AddPersonSkillRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let addPersonSkillRequest: AddPersonSkillRequest; //

const { status, data } = await apiInstance.addPersonSkill(
    personId,
    acceptVersion,
    addPersonSkillRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **addPersonSkillRequest** | **AddPersonSkillRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Competency**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **addPersonToProject**
> addPersonToProject(addPersonToProjectRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    AddPersonToProjectRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let addPersonToProjectRequest: AddPersonToProjectRequest; //

const { status, data } = await apiInstance.addPersonToProject(
    personId,
    acceptVersion,
    addPersonToProjectRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **addPersonToProjectRequest** | **AddPersonToProjectRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **addPersonToTeam**
> addPersonToTeam(addPersonToTeamRequest)

This endpoint is deprecated. You may assign the person to a team using the `PATCH /people/:personId/` endpoint.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    AddPersonToTeamRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let addPersonToTeamRequest: AddPersonToTeamRequest; //

const { status, data } = await apiInstance.addPersonToTeam(
    personId,
    acceptVersion,
    addPersonToTeamRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **addPersonToTeamRequest** | **AddPersonToTeamRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **addPlaceholderSkill**
> Competency addPlaceholderSkill(addPlaceholderSkillRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    AddPlaceholderSkillRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let placeholderId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let addPlaceholderSkillRequest: AddPlaceholderSkillRequest; //

const { status, data } = await apiInstance.addPlaceholderSkill(
    placeholderId,
    acceptVersion,
    addPlaceholderSkillRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **addPlaceholderSkillRequest** | **AddPlaceholderSkillRequest**|  | |
| **placeholderId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Competency**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **addPlaceholderToTeam**
> addPlaceholderToTeam(addPersonToTeamRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    AddPersonToTeamRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let placeholderId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let addPersonToTeamRequest: AddPersonToTeamRequest; //

const { status, data } = await apiInstance.addPlaceholderToTeam(
    placeholderId,
    acceptVersion,
    addPersonToTeamRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **addPersonToTeamRequest** | **AddPersonToTeamRequest**|  | |
| **placeholderId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **addProjectTagToProject**
> ProjectTag addProjectTagToProject()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectTagId: number; // (default to undefined)
let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.addProjectTagToProject(
    projectTagId,
    projectId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectTagId** | [**number**] |  | defaults to undefined|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectTag**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **addWorkstreamToProject**
> ProjectWorkstream addWorkstreamToProject()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let workstreamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.addWorkstreamToProject(
    projectId,
    workstreamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **workstreamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectWorkstream**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **allocateViewToUser**
> allocateViewToUser()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let userId: number; //The Id of the user to allocate the view to. (default to undefined)
let viewId: number; //The Id of the view to allocate to the user. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.allocateViewToUser(
    userId,
    viewId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**number**] | The Id of the user to allocate the view to. | defaults to undefined|
| **viewId** | [**number**] | The Id of the view to allocate to the user. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **convertLegacyId**
> number convertLegacyId()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let model: 'accounts' | 'actuals' | 'assignments' | 'clients' | 'contracts' | 'help_documents' | 'invitations' | 'milestones' | 'notes' | 'people' | 'phases' | 'project_member' | 'project_rates' | 'projects' | 'rate_cards' | 'role_charge_our_rate' | 'roles' | 'tags' | 'teams' | 'time_offs' | 'users' | 'user_accounts' | 'holiday_groups' | 'skills' | 'other_expenses' | 'people_notes'; // (default to undefined)
let legacyId: string; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.convertLegacyId(
    model,
    legacyId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **model** | [**&#39;accounts&#39; | &#39;actuals&#39; | &#39;assignments&#39; | &#39;clients&#39; | &#39;contracts&#39; | &#39;help_documents&#39; | &#39;invitations&#39; | &#39;milestones&#39; | &#39;notes&#39; | &#39;people&#39; | &#39;phases&#39; | &#39;project_member&#39; | &#39;project_rates&#39; | &#39;projects&#39; | &#39;rate_cards&#39; | &#39;role_charge_our_rate&#39; | &#39;roles&#39; | &#39;tags&#39; | &#39;teams&#39; | &#39;time_offs&#39; | &#39;users&#39; | &#39;user_accounts&#39; | &#39;holiday_groups&#39; | &#39;skills&#39; | &#39;other_expenses&#39; | &#39;people_notes&#39;**]**Array<&#39;accounts&#39; &#124; &#39;actuals&#39; &#124; &#39;assignments&#39; &#124; &#39;clients&#39; &#124; &#39;contracts&#39; &#124; &#39;help_documents&#39; &#124; &#39;invitations&#39; &#124; &#39;milestones&#39; &#124; &#39;notes&#39; &#124; &#39;people&#39; &#124; &#39;phases&#39; &#124; &#39;project_member&#39; &#124; &#39;project_rates&#39; &#124; &#39;projects&#39; &#124; &#39;rate_cards&#39; &#124; &#39;role_charge_our_rate&#39; &#124; &#39;roles&#39; &#124; &#39;tags&#39; &#124; &#39;teams&#39; &#124; &#39;time_offs&#39; &#124; &#39;users&#39; &#124; &#39;user_accounts&#39; &#124; &#39;holiday_groups&#39; &#124; &#39;skills&#39; &#124; &#39;other_expenses&#39; &#124; &#39;people_notes&#39;>** |  | defaults to undefined|
| **legacyId** | [**string**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**number**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createActual**
> Actual createActual(actualInput)

Actuals are matched on date, project, person, role, and workstream. Minutes values represent the total time for the day and overwrite any previous actual with the same `date`, `projectId`, `personId`, `roleId`, and `workstreamId`. When phase rescheduling is on for the account, a person can have an actual on each phase of a project on the same day, so actuals are also matched on `phaseId`. Include `phaseId`, or `null` for no phase, so the minutes go to that phase\'s actual. Sending the same day again with a different `phaseId` writes to that phase\'s actual instead of moving the minutes. [Learn more](https://developer.runn.io/docs/actuals-notes).

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ActualInput
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let actualInput: ActualInput; //

const { status, data } = await apiInstance.createActual(
    acceptVersion,
    actualInput
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **actualInput** | **ActualInput**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Actual**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createActualsBulk**
> Array<Actual> createActualsBulk(createActualsBulkRequest)

Create or overwrite up to 100 \'actuals\' in a single API call. Each actual is matched on date, project, person, role, and workstream, and its minutes overwrite any previous actual for that combination. [Learn more](https://developer.runn.io/docs/actuals-notes).

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateActualsBulkRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createActualsBulkRequest: CreateActualsBulkRequest; //

const { status, data } = await apiInstance.createActualsBulk(
    acceptVersion,
    createActualsBulkRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createActualsBulkRequest** | **CreateActualsBulkRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Array<Actual>**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createAssignment**
> Array<Assignment> createAssignment(createAssignmentRequest)

Creates a new assignment covering every working day between `startDate` and `endDate`, and returns it in an array. The same `minutesPerDay` applies to each of those days, and is never derived from the person\'s contract. For people, `minutesPerDay` must be between 0 and 1440; placeholders can go up to 99999999. [Learn more](https://developer.runn.io/docs/assignments).

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateAssignmentRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createAssignmentRequest: CreateAssignmentRequest; //

const { status, data } = await apiInstance.createAssignment(
    acceptVersion,
    createAssignmentRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createAssignmentRequest** | **CreateAssignmentRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Array<Assignment>**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Assignment created successfully. Returns an array containing the created assignment. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createCheckboxCustomField**
> CustomFieldCheckbox createCheckboxCustomField(createCheckboxCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateCheckboxCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createCheckboxCustomFieldRequest: CreateCheckboxCustomFieldRequest; //

const { status, data } = await apiInstance.createCheckboxCustomField(
    acceptVersion,
    createCheckboxCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createCheckboxCustomFieldRequest** | **CreateCheckboxCustomFieldRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldCheckbox**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createClient**
> Client createClient(clientInput)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ClientInput
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let clientInput: ClientInput; //

const { status, data } = await apiInstance.createClient(
    acceptVersion,
    clientInput
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **clientInput** | **ClientInput**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Client**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createClientsBulk**
> Array<Client> createClientsBulk(createClientsBulkRequest)

Create up to 100 \'clients\' in a single API call. [Learn more](https://developer.runn.io/docs/clients-notes).

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateClientsBulkRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createClientsBulkRequest: CreateClientsBulkRequest; //

const { status, data } = await apiInstance.createClientsBulk(
    acceptVersion,
    createClientsBulkRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createClientsBulkRequest** | **CreateClientsBulkRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Array<Client>**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createContract**
> Contract createContract(createContractRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateContractRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createContractRequest: CreateContractRequest; //

const { status, data } = await apiInstance.createContract(
    acceptVersion,
    createContractRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createContractRequest** | **CreateContractRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Contract**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createDateCustomField**
> CustomFieldDate createDateCustomField(createDateCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateDateCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createDateCustomFieldRequest: CreateDateCustomFieldRequest; //

const { status, data } = await apiInstance.createDateCustomField(
    acceptVersion,
    createDateCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createDateCustomFieldRequest** | **CreateDateCustomFieldRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldDate**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createInvitation**
> Invitation createInvitation(createInvitationRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateInvitationRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createInvitationRequest: CreateInvitationRequest; //

const { status, data } = await apiInstance.createInvitation(
    acceptVersion,
    createInvitationRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createInvitationRequest** | **CreateInvitationRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Invitation**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createLeaveTimeOff**
> TimeOff createLeaveTimeOff(timeOffLeaveInput)

 #### Create or Update  This endpoint may return an existing time off if the new time off is a subset of an existing one.  #### Automatic Merging  If one or more existing time offs overlap with the specified start/end date, they will be automatically merged.  #### Partial Time Offs  If the `minutesPerDay` field is provided, automatic merging will only occur if any overlapping time off has the same `minutesPerDay` value. If the `minutesPerDay` value differs, the request will fail.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    TimeOffLeaveInput
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let timeOffLeaveInput: TimeOffLeaveInput; //

const { status, data } = await apiInstance.createLeaveTimeOff(
    acceptVersion,
    timeOffLeaveInput
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **timeOffLeaveInput** | **TimeOffLeaveInput**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**TimeOff**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createLeaveTimeOffsBulk**
> Array<TimeOff> createLeaveTimeOffsBulk(createLeaveTimeOffsBulkRequest)

 #### Create or Update  This endpoint may return existing time offs if the new time off is a subset of an existing one.  #### Automatic Merging  If one or more existing time offs overlap with the specified start/end date, they will be automatically merged.  #### Partial Time Offs  If the `minutesPerDay` field is provided, automatic merging will only occur if any overlapping time off has the same `minutesPerDay` value. If the `minutesPerDay` value differs, the request will fail.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateLeaveTimeOffsBulkRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createLeaveTimeOffsBulkRequest: CreateLeaveTimeOffsBulkRequest; //

const { status, data } = await apiInstance.createLeaveTimeOffsBulk(
    acceptVersion,
    createLeaveTimeOffsBulkRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createLeaveTimeOffsBulkRequest** | **CreateLeaveTimeOffsBulkRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Array<TimeOff>**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createNoteForProject**
> ProjectNote createNoteForProject(createNoteForProjectRequest)

Defaults creator to \'API\' user

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateNoteForProjectRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createNoteForProjectRequest: CreateNoteForProjectRequest; //

const { status, data } = await apiInstance.createNoteForProject(
    projectId,
    acceptVersion,
    createNoteForProjectRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createNoteForProjectRequest** | **CreateNoteForProjectRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectNote**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createPeopleSkills**
> CreatePeopleSkills201Response createPeopleSkills(createPeopleSkillsRequestInner)

Adds every skill in the list or none: if one entry names a person or skill that doesn\'t exist, or a skill the person already has, nothing is added and the error names the entries. Use it for one person and one skill, or to give several people a skill in one request.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createPeopleSkillsRequestInner: Array<CreatePeopleSkillsRequestInner>; //

const { status, data } = await apiInstance.createPeopleSkills(
    acceptVersion,
    createPeopleSkillsRequestInner
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createPeopleSkillsRequestInner** | **Array<CreatePeopleSkillsRequestInner>**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CreatePeopleSkills201Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createPeopleTag**
> CreatePeopleTag201Response createPeopleTag(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.createPeopleTag(
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CreatePeopleTag201Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createPerson**
> Person createPerson(createPersonRequest)

Also creates a new contract for the person

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreatePersonRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createPersonRequest: CreatePersonRequest; //

const { status, data } = await apiInstance.createPerson(
    acceptVersion,
    createPersonRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createPersonRequest** | **CreatePersonRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Person**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createPersonContract**
> Contract createPersonContract(contractInput)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ContractInput
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let contractInput: ContractInput; //

const { status, data } = await apiInstance.createPersonContract(
    personId,
    acceptVersion,
    contractInput
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **contractInput** | **ContractInput**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Contract**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createPlaceholder**
> PlaceholderInput createPlaceholder(createPlaceholderRequest)

Also creates a contract that defaults to the role cost. Please note that placeholders that are not assigned to a project will be deleted within 24 hours.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreatePlaceholderRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createPlaceholderRequest: CreatePlaceholderRequest; //

const { status, data } = await apiInstance.createPlaceholder(
    acceptVersion,
    createPlaceholderRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createPlaceholderRequest** | **CreatePlaceholderRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PlaceholderInput**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProject**
> Project createProject(createProjectRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateProjectRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createProjectRequest: CreateProjectRequest; //

const { status, data } = await apiInstance.createProject(
    acceptVersion,
    createProjectRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createProjectRequest** | **CreateProjectRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Project**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectBudgetRole**
> createProjectBudgetRole(createProjectBudgetRoleRequest)

Create a project budget role for a project. You cannot create a              project budget role using estimated budget if a project rate does              not exist for the role because the project rate is used to set              the estimatedMinutes.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateProjectBudgetRoleRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createProjectBudgetRoleRequest: CreateProjectBudgetRoleRequest; //

const { status, data } = await apiInstance.createProjectBudgetRole(
    projectId,
    acceptVersion,
    createProjectBudgetRoleRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createProjectBudgetRoleRequest** | **CreateProjectBudgetRoleRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectMilestone**
> Milestone createProjectMilestone(createProjectMilestoneRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateProjectMilestoneRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createProjectMilestoneRequest: CreateProjectMilestoneRequest; //

const { status, data } = await apiInstance.createProjectMilestone(
    projectId,
    acceptVersion,
    createProjectMilestoneRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createProjectMilestoneRequest** | **CreateProjectMilestoneRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Milestone**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectOtherExpense**
> ProjectOtherExpense createProjectOtherExpense(projectOtherExpense)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ProjectOtherExpense
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; //Unique identifier for the project the expense is for. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let projectOtherExpense: ProjectOtherExpense; //A non-labour expense for a project.

const { status, data } = await apiInstance.createProjectOtherExpense(
    projectId,
    acceptVersion,
    projectOtherExpense
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectOtherExpense** | **ProjectOtherExpense**| A non-labour expense for a project. | |
| **projectId** | [**number**] | Unique identifier for the project the expense is for. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectOtherExpense**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | A non-labour expense for a project. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectPersonRequest**
> PersonRequest createProjectPersonRequest(createProjectPersonRequestRequest)

Person requests are used to request a placeholder role be filled with a person in the account or to request a new person be hired. This endpoint can be used to create a new person request.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateProjectPersonRequestRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createProjectPersonRequestRequest: CreateProjectPersonRequestRequest; //

const { status, data } = await apiInstance.createProjectPersonRequest(
    projectId,
    acceptVersion,
    createProjectPersonRequestRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createProjectPersonRequestRequest** | **CreateProjectPersonRequestRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PersonRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectPhase**
> ProjectPhase createProjectPhase(createProjectPhaseRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateProjectPhaseRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createProjectPhaseRequest: CreateProjectPhaseRequest; //

const { status, data } = await apiInstance.createProjectPhase(
    projectId,
    acceptVersion,
    createProjectPhaseRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createProjectPhaseRequest** | **CreateProjectPhaseRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectPhase**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Project phases divide your project into smaller sections so you can group similar tasks and assignments together. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectPhaseBudgetRole**
> PhaseBudgetRole createProjectPhaseBudgetRole(createProjectPhaseBudgetRoleRequest)

Budget minutes, or an amount, for a role on a phase of a project, or on its \'No Phase\' budget with a null phaseId. A second budget for the same phase and role is a conflict: update it instead. A role not yet on the project is added to it. Stored whatever the budget method; counts toward the project\'s budget only for \'PHASE_AND_ROLE\'. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateProjectPhaseBudgetRoleRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createProjectPhaseBudgetRoleRequest: CreateProjectPhaseBudgetRoleRequest; //

const { status, data } = await apiInstance.createProjectPhaseBudgetRole(
    projectId,
    acceptVersion,
    createProjectPhaseBudgetRoleRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createProjectPhaseBudgetRoleRequest** | **CreateProjectPhaseBudgetRoleRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PhaseBudgetRole**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | The budget for a role on a project phase, or on the project\&#39;s \&#39;No Phase\&#39; budget. Rows can exist whatever the project\&#39;s budget method, as in the app, but only count toward the project\&#39;s budget when its budget method is \&#39;PHASE_AND_ROLE\&#39;. For \&#39;ROLE\&#39; and \&#39;PHASE\&#39; projects estimatedBudget is what the row would be worth, and the phase &#x60;budget&#x60; ignores it; switching the project to \&#39;PHASE_AND_ROLE\&#39; brings the rows back into its budget. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectRate**
> ProjectRate createProjectRate(createProjectRateRequest)

Set a role\'s rate on the project, overriding the rate card. 409 if it has one. A role not yet on the project is added to it, with no hours, so the app lists the rate.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateProjectRateRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createProjectRateRequest: CreateProjectRateRequest; //

const { status, data } = await apiInstance.createProjectRate(
    projectId,
    acceptVersion,
    createProjectRateRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createProjectRateRequest** | **CreateProjectRateRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectRate**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createProjectTag**
> ProjectTag createProjectTag(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.createProjectTag(
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectTag**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createRateCard**
> RateCard createRateCard(createRateCardRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateRateCardRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createRateCardRequest: CreateRateCardRequest; //

const { status, data } = await apiInstance.createRateCard(
    acceptVersion,
    createRateCardRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createRateCardRequest** | **CreateRateCardRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**RateCard**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createRole**
> Role createRole(createRoleRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateRoleRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createRoleRequest: CreateRoleRequest; //

const { status, data } = await apiInstance.createRole(
    acceptVersion,
    createRoleRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createRoleRequest** | **CreateRoleRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Role**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createSelectCustomField**
> CustomFieldSelect createSelectCustomField(createSelectCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateSelectCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createSelectCustomFieldRequest: CreateSelectCustomFieldRequest; //

const { status, data } = await apiInstance.createSelectCustomField(
    acceptVersion,
    createSelectCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createSelectCustomFieldRequest** | **CreateSelectCustomFieldRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldSelect**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createSelectCustomFieldOption**
> UpdateSelectCustomFieldOption200Response createSelectCustomFieldOption(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let selectFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.createSelectCustomFieldOption(
    selectFieldId,
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **selectFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdateSelectCustomFieldOption200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createSkill**
> Skill createSkill(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.createSkill(
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Skill**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createTeam**
> Team createTeam(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.createTeam(
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Team**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createTextCustomField**
> CustomFieldText createTextCustomField(createCheckboxCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    CreateCheckboxCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let createCheckboxCustomFieldRequest: CreateCheckboxCustomFieldRequest; //

const { status, data } = await apiInstance.createTextCustomField(
    acceptVersion,
    createCheckboxCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **createCheckboxCustomFieldRequest** | **CreateCheckboxCustomFieldRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldText**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **createWorkstream**
> Workstream createWorkstream(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.createWorkstream(
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Workstream**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteActual**
> deleteActual()

Deletes the actual record identified by the provided unique identifier `actualId`. This operation is irreversible and removes the actual record from the system.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let actualId: number; //Unique identifier of the actual to be deleted. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteActual(
    actualId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **actualId** | [**number**] | Unique identifier of the actual to be deleted. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful deletion of the actual record. |  -  |
|**400** | Invalid actualId, or the actual is dated on or before the project\&#39;s timesheet lock date. |  -  |
|**401** | Default Response |  -  |
|**404** | The actual record with the specified ID was not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteAssignment**
> Assignment deleteAssignment()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let assignmentId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteAssignment(
    assignmentId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **assignmentId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Assignment**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteCheckboxCustomField**
> deleteCheckboxCustomField()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let checkboxFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteCheckboxCustomField(
    checkboxFieldId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **checkboxFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteContract**
> deleteContract()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let contractId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteContract(
    contractId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **contractId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteDateCustomField**
> deleteDateCustomField()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let dateFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteDateCustomField(
    dateFieldId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **dateFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteInvitation**
> deleteInvitation()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let invitationId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteInvitation(
    invitationId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **invitationId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteLeaveTimeOff**
> deleteLeaveTimeOff()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let timeOffId: number; //The unique identifier for the time-off. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteLeaveTimeOff(
    timeOffId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **timeOffId** | [**number**] | The unique identifier for the time-off. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**202** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteLeaveTimeOffsBulk**
> deleteLeaveTimeOffsBulk(deleteLeaveTimeOffsBulkRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    DeleteLeaveTimeOffsBulkRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let deleteLeaveTimeOffsBulkRequest: DeleteLeaveTimeOffsBulkRequest; //

const { status, data } = await apiInstance.deleteLeaveTimeOffsBulk(
    acceptVersion,
    deleteLeaveTimeOffsBulkRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **deleteLeaveTimeOffsBulkRequest** | **DeleteLeaveTimeOffsBulkRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**202** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deletePeopleSkill**
> deletePeopleSkill()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deletePeopleSkill(
    personId,
    skillId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deletePeopleTag**
> deletePeopleTag()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let peopleTagId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deletePeopleTag(
    peopleTagId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **peopleTagId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**202** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deletePerson**
> deletePerson()

Delete a person or placeholder by their ID; fails when person has existing assignments or actuals to preserve           historical reports. Override this behaviour by using the force query flag.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let force: boolean; // (default to false)
let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deletePerson(
    force,
    personId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **force** | [**boolean**] |  | defaults to false|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deletePersonContract**
> deletePersonContract()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let contractId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deletePersonContract(
    personId,
    contractId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **contractId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProject**
> deleteProject()

Delete a project by id. You cannot delete a project that has any actuals or assignments.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteProject(
    projectId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful deletion of the project. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProjectBudgetRole**
> deleteProjectBudgetRole()

Delete a project budget role for a project. You cannot delete a              project budget role if it is implicitly created from a project membership.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let roleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteProjectBudgetRole(
    projectId,
    roleId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **roleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProjectMilestone**
> deleteProjectMilestone()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let milestoneId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteProjectMilestone(
    projectId,
    milestoneId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **milestoneId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProjectOtherExpense**
> deleteProjectOtherExpense()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let otherExpenseId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteProjectOtherExpense(
    projectId,
    otherExpenseId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **otherExpenseId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProjectPhase**
> ProjectPhase deleteProjectPhase()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let phaseId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteProjectPhase(
    projectId,
    phaseId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **phaseId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectPhase**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Project phases divide your project into smaller sections so you can group similar tasks and assignments together. |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProjectPhaseBudgetRole**
> deleteProjectPhaseBudgetRole()

Remove the budget for a role on a phase. The role stays on the project. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let phaseBudgetRoleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteProjectPhaseBudgetRole(
    projectId,
    phaseBudgetRoleId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **phaseBudgetRoleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProjectPhaseBudgetRolesBulk**
> deleteProjectPhaseBudgetRolesBulk(deleteProjectPhaseBudgetRolesBulkRequest)

Remove several phase budget roles of a project in one call. Every id must be a phase budget role of the project, or nothing is removed and a 404 lists every id that isn\'t. The roles stay on the project. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    DeleteProjectPhaseBudgetRolesBulkRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let deleteProjectPhaseBudgetRolesBulkRequest: DeleteProjectPhaseBudgetRolesBulkRequest; //

const { status, data } = await apiInstance.deleteProjectPhaseBudgetRolesBulk(
    projectId,
    acceptVersion,
    deleteProjectPhaseBudgetRolesBulkRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **deleteProjectPhaseBudgetRolesBulkRequest** | **DeleteProjectPhaseBudgetRolesBulkRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteProjectRate**
> deleteProjectRate()

The role falls back to the rate card. 409 if people on the project have the role.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let projectRateId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteProjectRate(
    projectId,
    projectRateId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **projectRateId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteRateCard**
> deleteRateCard()

Rate cards that are internal, standard, or have projects cannot be deleted

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let rateCardId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteRateCard(
    rateCardId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **rateCardId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteRosteredTimeOff**
> deleteRosteredTimeOff()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let timeOffId: number; //The unique identifier for the time-off. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteRosteredTimeOff(
    timeOffId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **timeOffId** | [**number**] | The unique identifier for the time-off. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**202** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteSelectCustomField**
> deleteSelectCustomField()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let selectFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteSelectCustomField(
    selectFieldId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **selectFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteSelectCustomFieldOption**
> deleteSelectCustomFieldOption()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let selectFieldId: number; // (default to undefined)
let selectOptionId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteSelectCustomFieldOption(
    selectFieldId,
    selectOptionId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **selectFieldId** | [**number**] |  | defaults to undefined|
| **selectOptionId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteSkill**
> deleteSkill()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteSkill(
    skillId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteTeam**
> deleteTeam()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let teamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteTeam(
    teamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **teamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteTextCustomField**
> deleteTextCustomField()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let textFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteTextCustomField(
    textFieldId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **textFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteUser**
> deleteUser()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let userId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteUser(
    userId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteWorkstream**
> deleteWorkstream()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let workstreamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.deleteWorkstream(
    workstreamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workstreamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getClient**
> Client getClient()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let clientId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getClient(
    clientId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **clientId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Client**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getCurrentUser**
> GetCurrentUser200Response getCurrentUser()

Get information about the currently authenticated token and the account it acts on.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getCurrentUser(
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**GetCurrentUser200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getHolidayGroup**
> HolidayGroup getHolidayGroup()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let holidayGroupId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getHolidayGroup(
    holidayGroupId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **holidayGroupId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**HolidayGroup**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getLeaveTimeOff**
> TimeOff getLeaveTimeOff()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let timeOffId: number; //The unique identifier for the time-off. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getLeaveTimeOff(
    timeOffId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **timeOffId** | [**number**] | The unique identifier for the time-off. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**TimeOff**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getPeopleTag**
> CreatePeopleTag201Response getPeopleTag()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let peopleTagId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getPeopleTag(
    peopleTagId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **peopleTagId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CreatePeopleTag201Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getPerson**
> Person getPerson()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getPerson(
    personId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Person**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getPersonCurrentContract**
> Contract getPersonCurrentContract()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getPersonCurrentContract(
    personId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Contract**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getPersonCurrentTeam**
> GetPersonCurrentTeam200Response getPersonCurrentTeam()

This endpoint is deprecated. You may view the current team for a person using the `GET /people/:personId/` endpoint.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 20)

const { status, data } = await apiInstance.getPersonCurrentTeam(
    personId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 20|


### Return type

**GetPersonCurrentTeam200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getPersonHoursReport**
> GetPersonHoursReport200Response getPersonHoursReport()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let startDate: string; //Only include entries that start on or after this date. Format: YYYY-MM-DD (optional) (default to undefined)
let endDate: string; //Only include entries that end on or before this date. Format: YYYY-MM-DD (optional) (default to undefined)

const { status, data } = await apiInstance.getPersonHoursReport(
    personId,
    acceptVersion,
    cursor,
    limit,
    startDate,
    endDate
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **startDate** | [**string**] | Only include entries that start on or after this date. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **endDate** | [**string**] | Only include entries that end on or before this date. Format: YYYY-MM-DD | (optional) defaults to undefined|


### Return type

**GetPersonHoursReport200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getPersonReport**
> GetPersonReport200Response getPersonReport()

Get a report for a person containing data from the People Overview Report. This endpoint is available only to Advanced Plan users, and the beta is currently closed. Please contact help@runn.io if you\'d like to join the waiting list.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let startDate: string; //The start date for the report. For monthly reports, this must be the first day of the month. For weekly reports, this must be a Monday. For quarterly reports, this must be the first day of the quarter. Format: YYYY-MM-DD (optional) (default to undefined)
let periodType: 'monthly' | 'weekly' | 'quarterly'; //The time interval at which to split the metrics on the report. A monthly report made in June, for instance, will show revenue for June, July, August, and September. (optional) (default to 'monthly')

const { status, data } = await apiInstance.getPersonReport(
    personId,
    acceptVersion,
    startDate,
    periodType
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **startDate** | [**string**] | The start date for the report. For monthly reports, this must be the first day of the month. For weekly reports, this must be a Monday. For quarterly reports, this must be the first day of the quarter. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **periodType** | [**&#39;monthly&#39; | &#39;weekly&#39; | &#39;quarterly&#39;**]**Array<&#39;monthly&#39; &#124; &#39;weekly&#39; &#124; &#39;quarterly&#39;>** | The time interval at which to split the metrics on the report. A monthly report made in June, for instance, will show revenue for June, July, August, and September. | (optional) defaults to 'monthly'|


### Return type

**GetPersonReport200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProject**
> Project getProject()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProject(
    projectId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Project**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectBudgetRole**
> ProjectBudgetRole getProjectBudgetRole()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let roleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectBudgetRole(
    projectId,
    roleId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **roleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectBudgetRole**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Project budget role |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectHoursReport**
> GetProjectHoursReport200Response getProjectHoursReport()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let startDate: string; //Only include entries that start on or after this date. Format: YYYY-MM-DD (optional) (default to undefined)
let endDate: string; //Only include entries that end on or before this date. Format: YYYY-MM-DD (optional) (default to undefined)

const { status, data } = await apiInstance.getProjectHoursReport(
    projectId,
    acceptVersion,
    cursor,
    limit,
    startDate,
    endDate
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **startDate** | [**string**] | Only include entries that start on or after this date. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **endDate** | [**string**] | Only include entries that end on or before this date. Format: YYYY-MM-DD | (optional) defaults to undefined|


### Return type

**GetProjectHoursReport200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectPersonRequest**
> PersonRequest getProjectPersonRequest()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let personRequestId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectPersonRequest(
    projectId,
    personRequestId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **personRequestId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PersonRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectPhase**
> ProjectPhase getProjectPhase()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let phaseId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectPhase(
    projectId,
    phaseId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **phaseId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectPhase**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Project phases divide your project into smaller sections so you can group similar tasks and assignments together. |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectPhaseBudgetRole**
> PhaseBudgetRole getProjectPhaseBudgetRole()

Get the budget for a role on a phase of a project, or on its \'No Phase\' budget when phaseId is null. Stored whatever the budget method; counts toward the project\'s budget only for \'PHASE_AND_ROLE\'. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let phaseBudgetRoleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectPhaseBudgetRole(
    projectId,
    phaseBudgetRoleId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **phaseBudgetRoleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PhaseBudgetRole**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | The budget for a role on a project phase, or on the project\&#39;s \&#39;No Phase\&#39; budget. Rows can exist whatever the project\&#39;s budget method, as in the app, but only count toward the project\&#39;s budget when its budget method is \&#39;PHASE_AND_ROLE\&#39;. For \&#39;ROLE\&#39; and \&#39;PHASE\&#39; projects estimatedBudget is what the row would be worth, and the phase &#x60;budget&#x60; ignores it; switching the project to \&#39;PHASE_AND_ROLE\&#39; brings the rows back into its budget. |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectReport**
> GetProjectReport200Response getProjectReport()

Get a report for a project containing data from the Project Overview Report. Tentative projects are included: as in the in-app report, hours scheduled before today are treated as not having materialised and are excluded from a tentative project\'s metrics, while actuals logged before today still count. This endpoint is available only to Advanced Plan users, and the beta is currently closed. Please contact help@runn.io if you\'d like to join the waiting list.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let startDate: string; //The start date for the report. For monthly reports, this must be the first day of the month. For weekly reports, this must be a Monday. For quarterly reports, this must be the first day of the quarter. Format: YYYY-MM-DD (optional) (default to undefined)
let periodType: 'monthly' | 'weekly' | 'quarterly'; //The time interval at which to split the metrics on the report. A monthly report made in June, for instance, will show revenue for June, July, August, and September. If not provided, the report will be for the Overview report (all inclusive). (optional) (default to undefined)

const { status, data } = await apiInstance.getProjectReport(
    projectId,
    acceptVersion,
    startDate,
    periodType
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **startDate** | [**string**] | The start date for the report. For monthly reports, this must be the first day of the month. For weekly reports, this must be a Monday. For quarterly reports, this must be the first day of the quarter. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **periodType** | [**&#39;monthly&#39; | &#39;weekly&#39; | &#39;quarterly&#39;**]**Array<&#39;monthly&#39; &#124; &#39;weekly&#39; &#124; &#39;quarterly&#39;>** | The time interval at which to split the metrics on the report. A monthly report made in June, for instance, will show revenue for June, July, August, and September. If not provided, the report will be for the Overview report (all inclusive). | (optional) defaults to undefined|


### Return type

**GetProjectReport200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectTag**
> ProjectTag getProjectTag()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectTagId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectTag(
    projectTagId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectTagId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectTag**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectTimesheetLock**
> GetProjectTimesheetLock200Response getProjectTimesheetLock()

This feature currently in beta and only available to selected customers.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectTimesheetLock(
    projectId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**GetProjectTimesheetLock200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectTotalsReport**
> ProjectAggregate getProjectTotalsReport()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; //The unique identifier for the project. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectTotalsReport(
    projectId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] | The unique identifier for the project. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectAggregate**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getProjectWorkstream**
> ProjectWorkstream getProjectWorkstream()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let workstreamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getProjectWorkstream(
    projectId,
    workstreamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **workstreamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectWorkstream**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getRateCard**
> RateCard getRateCard()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let rateCardId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getRateCard(
    rateCardId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **rateCardId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**RateCard**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getRole**
> Role getRole()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let roleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getRole(
    roleId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Role**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getSkill**
> Skill getSkill()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getSkill(
    skillId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Skill**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getTeam**
> Team getTeam()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let teamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getTeam(
    teamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **teamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Team**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getUser**
> User getUser()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let userId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getUser(
    userId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**User**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getWorkstream**
> Workstream getWorkstream()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let workstreamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.getWorkstream(
    workstreamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workstreamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Workstream**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listActuals**
> ListActuals200Response listActuals()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let includeTotal: boolean; //If true, the response includes `total`: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. (optional) (default to false)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let minDate: string; //Start date to filter by. Format: YYYY-MM-DD (optional) (default to undefined)
let maxDate: string; //End date (inclusive). Format: YYYY-MM-DD (optional) (default to undefined)
let projectId: number; // (optional) (default to undefined)
let roleId: number; // (optional) (default to undefined)
let personId: number; // (optional) (default to undefined)
let workstreamId: number; // (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listActuals(
    acceptVersion,
    cursor,
    limit,
    includeTotal,
    sortBy,
    order,
    minDate,
    maxDate,
    projectId,
    roleId,
    personId,
    workstreamId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **includeTotal** | [**boolean**] | If true, the response includes &#x60;total&#x60;: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. | (optional) defaults to false|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **minDate** | [**string**] | Start date to filter by. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **maxDate** | [**string**] | End date (inclusive). Format: YYYY-MM-DD | (optional) defaults to undefined|
| **projectId** | [**number**] |  | (optional) defaults to undefined|
| **roleId** | [**number**] |  | (optional) defaults to undefined|
| **personId** | [**number**] |  | (optional) defaults to undefined|
| **workstreamId** | [**number**] |  | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListActuals200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listAssignments**
> ListAssignments200Response listAssignments()

Get a list of assignments, paginated. [Learn more](https://developer.runn.io/docs/assignments).

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let includeTotal: boolean; //If true, the response includes `total`: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. (optional) (default to false)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let personId: number; // (optional) (default to undefined)
let roleId: number; // (optional) (default to undefined)
let projectId: number; // (optional) (default to undefined)
let startDate: string; //Format: YYYY-MM-DD (optional) (default to undefined)
let endDate: string; //Format: YYYY-MM-DD (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listAssignments(
    acceptVersion,
    cursor,
    limit,
    includeTotal,
    sortBy,
    order,
    personId,
    roleId,
    projectId,
    startDate,
    endDate,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **includeTotal** | [**boolean**] | If true, the response includes &#x60;total&#x60;: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. | (optional) defaults to false|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **personId** | [**number**] |  | (optional) defaults to undefined|
| **roleId** | [**number**] |  | (optional) defaults to undefined|
| **projectId** | [**number**] |  | (optional) defaults to undefined|
| **startDate** | [**string**] | Format: YYYY-MM-DD | (optional) defaults to undefined|
| **endDate** | [**string**] | Format: YYYY-MM-DD | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListAssignments200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listBudgetRoles**
> ListBudgetRoles200Response listBudgetRoles()

List budget roles across all projects, or only those of the projects in `projectId`.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listBudgetRoles(
    acceptVersion,
    cursor,
    limit,
    projectId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListBudgetRoles200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listCheckboxCustomFields**
> ListCheckboxCustomFields200Response listCheckboxCustomFields()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let model: 'PERSON' | 'PROJECT'; //The field type of the custom field (optional) (default to undefined)

const { status, data } = await apiInstance.listCheckboxCustomFields(
    acceptVersion,
    cursor,
    limit,
    model
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **model** | [**&#39;PERSON&#39; | &#39;PROJECT&#39;**]**Array<&#39;PERSON&#39; &#124; &#39;PROJECT&#39;>** | The field type of the custom field | (optional) defaults to undefined|


### Return type

**ListCheckboxCustomFields200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listClientProjects**
> ListClientProjects200Response listClientProjects()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let includeArchived: boolean; // (default to false)
let clientId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listClientProjects(
    includeArchived,
    clientId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **includeArchived** | [**boolean**] |  | defaults to false|
| **clientId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListClientProjects200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listClients**
> ListClients200Response listClients()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let sortBy: 'id' | 'createdAt' | 'updatedAt'; // (default to 'id')
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let name: string; //If provided, will only return clients with a name that is a substring of this value (case-insensitive). (optional) (default to undefined)
let order: SortOrder; // (optional) (default to undefined)
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listClients(
    sortBy,
    acceptVersion,
    name,
    order,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sortBy** | [**&#39;id&#39; | &#39;createdAt&#39; | &#39;updatedAt&#39;**]**Array<&#39;id&#39; &#124; &#39;createdAt&#39; &#124; &#39;updatedAt&#39;>** |  | defaults to 'id'|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **name** | [**string**] | If provided, will only return clients with a name that is a substring of this value (case-insensitive). | (optional) defaults to undefined|
| **order** | **SortOrder** |  | (optional) defaults to undefined|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListClients200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listContracts**
> ListContracts200Response listContracts()

List contracts across all people, or only those of the people in `personId`.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let sortBy: 'id' | 'createdAt' | 'updatedAt'; // (default to 'id')
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let personId: Array<number>; //Only rows for these people. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)
let order: SortOrder; // (optional) (default to undefined)

const { status, data } = await apiInstance.listContracts(
    sortBy,
    acceptVersion,
    cursor,
    limit,
    personId,
    modifiedAfter,
    order
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sortBy** | [**&#39;id&#39; | &#39;createdAt&#39; | &#39;updatedAt&#39;**]**Array<&#39;id&#39; &#124; &#39;createdAt&#39; &#124; &#39;updatedAt&#39;>** |  | defaults to 'id'|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **personId** | **Array&lt;number&gt;** | Only rows for these people. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|
| **order** | **SortOrder** |  | (optional) defaults to undefined|


### Return type

**ListContracts200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listDateCustomFields**
> ListDateCustomFields200Response listDateCustomFields()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let model: 'PERSON' | 'PROJECT'; //The field type of the custom field (optional) (default to undefined)

const { status, data } = await apiInstance.listDateCustomFields(
    acceptVersion,
    cursor,
    limit,
    model
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **model** | [**&#39;PERSON&#39; | &#39;PROJECT&#39;**]**Array<&#39;PERSON&#39; &#124; &#39;PROJECT&#39;>** | The field type of the custom field | (optional) defaults to undefined|


### Return type

**ListDateCustomFields200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listEvents**
> ListEvents200Response listEvents()

Get a list of events that have occurred. Expand the RESPONSES (200) panel below to see supported events. Test accounts are not supported. More events will be added in the future.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let eventType: Array<'project_deleted' | 'person_deleted' | 'contract_deleted' | 'actual_deleted' | 'time_off_deleted' | 'assignment_deleted'>; //Filter by event type, e.g. project_deleted. If not provided, all event types are returned. (optional) (default to undefined)
let occurredAfter: string; //Only return events that occurred after this time. ISO 8601 format. (optional) (default to undefined)
let orderBy: 'asc' | 'desc'; //Order the events by when they occurred. (optional) (default to 'desc')

const { status, data } = await apiInstance.listEvents(
    acceptVersion,
    cursor,
    limit,
    eventType,
    occurredAfter,
    orderBy
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **eventType** | **Array<&#39;project_deleted&#39; &#124; &#39;person_deleted&#39; &#124; &#39;contract_deleted&#39; &#124; &#39;actual_deleted&#39; &#124; &#39;time_off_deleted&#39; &#124; &#39;assignment_deleted&#39;>** | Filter by event type, e.g. project_deleted. If not provided, all event types are returned. | (optional) defaults to undefined|
| **occurredAfter** | [**string**] | Only return events that occurred after this time. ISO 8601 format. | (optional) defaults to undefined|
| **orderBy** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Order the events by when they occurred. | (optional) defaults to 'desc'|


### Return type

**ListEvents200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**422** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listHolidayGroupHolidays**
> ListHolidayGroupHolidays200Response listHolidayGroupHolidays()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let holidayGroupId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listHolidayGroupHolidays(
    holidayGroupId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **holidayGroupId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListHolidayGroupHolidays200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listHolidayGroups**
> ListHolidayGroups200Response listHolidayGroups()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')

const { status, data } = await apiInstance.listHolidayGroups(
    acceptVersion,
    cursor,
    limit,
    sortBy,
    order
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|


### Return type

**ListHolidayGroups200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listHolidayTimeOffs**
> ListPersonHolidays200Response listHolidayTimeOffs()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let sortBy: 'id' | 'createdAt' | 'updatedAt'; // (default to 'id')
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let order: SortOrder; // (optional) (default to undefined)
let personId: number; // (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listHolidayTimeOffs(
    sortBy,
    acceptVersion,
    cursor,
    limit,
    order,
    personId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sortBy** | [**&#39;id&#39; | &#39;createdAt&#39; | &#39;updatedAt&#39;**]**Array<&#39;id&#39; &#124; &#39;createdAt&#39; &#124; &#39;updatedAt&#39;>** |  | defaults to 'id'|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **order** | **SortOrder** |  | (optional) defaults to undefined|
| **personId** | [**number**] |  | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonHolidays200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listInvitations**
> ListInvitations200Response listInvitations()

Get a list of invitations. Does not contain the invitation token for security reasons

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'sentAt' | 'id'; //Field to sort by: createdAt or sentAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')

const { status, data } = await apiInstance.listInvitations(
    acceptVersion,
    cursor,
    limit,
    sortBy,
    order
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;sentAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;sentAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or sentAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|


### Return type

**ListInvitations200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listLeaveTimeOffs**
> ListLeaveTimeOffs200Response listLeaveTimeOffs()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let sortBy: 'id' | 'createdAt' | 'updatedAt'; // (default to 'id')
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let includeTotal: boolean; //If true, the response includes `total`: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. (optional) (default to false)
let order: SortOrder; // (optional) (default to undefined)
let personId: number; // (optional) (default to undefined)
let startDate: string; //Format: YYYY-MM-DD (optional) (default to undefined)
let endDate: string; //Format: YYYY-MM-DD (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listLeaveTimeOffs(
    sortBy,
    acceptVersion,
    cursor,
    limit,
    includeTotal,
    order,
    personId,
    startDate,
    endDate,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sortBy** | [**&#39;id&#39; | &#39;createdAt&#39; | &#39;updatedAt&#39;**]**Array<&#39;id&#39; &#124; &#39;createdAt&#39; &#124; &#39;updatedAt&#39;>** |  | defaults to 'id'|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **includeTotal** | [**boolean**] | If true, the response includes &#x60;total&#x60;: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. | (optional) defaults to false|
| **order** | **SortOrder** |  | (optional) defaults to undefined|
| **personId** | [**number**] |  | (optional) defaults to undefined|
| **startDate** | [**string**] | Format: YYYY-MM-DD | (optional) defaults to undefined|
| **endDate** | [**string**] | Format: YYYY-MM-DD | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListLeaveTimeOffs200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listMilestones**
> ListMilestones200Response listMilestones()

List milestones across all projects, or only those of the projects in `projectId`. Milestones of template projects are left out unless `projectId` names the template.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let startDate: string; //Milestones on this date or later. Format: YYYY-MM-DD. (optional) (default to undefined)
let endDate: string; //Milestones on this date or earlier. Format: YYYY-MM-DD. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listMilestones(
    acceptVersion,
    cursor,
    limit,
    projectId,
    startDate,
    endDate,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **startDate** | [**string**] | Milestones on this date or later. Format: YYYY-MM-DD. | (optional) defaults to undefined|
| **endDate** | [**string**] | Milestones on this date or earlier. Format: YYYY-MM-DD. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListMilestones200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listNotesForProject**
> ListProjectNotes200Response listNotesForProject()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listNotesForProject(
    projectId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListProjectNotes200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listOtherExpenses**
> ListOtherExpenses200Response listOtherExpenses()

List other expenses across all projects, or only those of the projects in `projectId`.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listOtherExpenses(
    acceptVersion,
    cursor,
    limit,
    projectId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListOtherExpenses200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPeople**
> ListPeople200Response listPeople()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let includeArchived: boolean; //Set to false to leave out archived people. (default to true)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let includeTotal: boolean; //If true, the response includes `total`: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. (optional) (default to false)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id. Defaults to id, or to best match first when `query` is sent. (optional) (default to undefined)
let order: 'asc' | 'desc'; //Sort order: asc or desc. Ignored when `query` is sent without `sortBy`. (optional) (default to 'asc')
let query: string; //Find rows by a name as a person would type it, matched on first and last name together, and on email. Tolerates typos, a different word order, missing accents and part of a name, but not nicknames (\"Bill\" for \"William\"). One literal term of 2 to 100 characters, with no wildcards or operators; very short terms match unreliably. Combines with every other filter. Results come back best match first, all in one response of up to `limit` rows with no `nextCursor`; send `sortBy` to order and page them like any other list. The response has no score: when more than one result is a plausible match, ask the user which they meant rather than picking one. (optional) (default to undefined)
let includePlaceholders: boolean; //Include placeholders. Set this with `projectId` or `skillId` to see the placeholders on a project or with a skill. (optional) (default to false)
let projectId: Array<number>; //Only people who are members of these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let teamId: Array<number>; //Only people in these teams. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let skillId: Array<number>; //Only people who have these skills. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let email: string; //If provided, will only return people with an email that are a substring of this value (case-insensitive). (optional) (default to undefined)
let firstName: string; //If provided, will only return people with a first name that is a substring of this value (case-insensitive). (optional) (default to undefined)
let lastName: string; //If provided, will only return people with a last name that is a substring of this value (case-insensitive). (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)
let externalId: string; //External ID value (optional) (default to undefined)

const { status, data } = await apiInstance.listPeople(
    includeArchived,
    acceptVersion,
    cursor,
    limit,
    includeTotal,
    sortBy,
    order,
    query,
    includePlaceholders,
    projectId,
    teamId,
    skillId,
    email,
    firstName,
    lastName,
    modifiedAfter,
    externalId
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **includeArchived** | [**boolean**] | Set to false to leave out archived people. | defaults to true|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **includeTotal** | [**boolean**] | If true, the response includes &#x60;total&#x60;: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. | (optional) defaults to false|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id. Defaults to id, or to best match first when &#x60;query&#x60; is sent. | (optional) defaults to undefined|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc. Ignored when &#x60;query&#x60; is sent without &#x60;sortBy&#x60;. | (optional) defaults to 'asc'|
| **query** | [**string**] | Find rows by a name as a person would type it, matched on first and last name together, and on email. Tolerates typos, a different word order, missing accents and part of a name, but not nicknames (\&quot;Bill\&quot; for \&quot;William\&quot;). One literal term of 2 to 100 characters, with no wildcards or operators; very short terms match unreliably. Combines with every other filter. Results come back best match first, all in one response of up to &#x60;limit&#x60; rows with no &#x60;nextCursor&#x60;; send &#x60;sortBy&#x60; to order and page them like any other list. The response has no score: when more than one result is a plausible match, ask the user which they meant rather than picking one. | (optional) defaults to undefined|
| **includePlaceholders** | [**boolean**] | Include placeholders. Set this with &#x60;projectId&#x60; or &#x60;skillId&#x60; to see the placeholders on a project or with a skill. | (optional) defaults to false|
| **projectId** | **Array&lt;number&gt;** | Only people who are members of these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **teamId** | **Array&lt;number&gt;** | Only people in these teams. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **skillId** | **Array&lt;number&gt;** | Only people who have these skills. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **email** | [**string**] | If provided, will only return people with an email that are a substring of this value (case-insensitive). | (optional) defaults to undefined|
| **firstName** | [**string**] | If provided, will only return people with a first name that is a substring of this value (case-insensitive). | (optional) defaults to undefined|
| **lastName** | [**string**] | If provided, will only return people with a last name that is a substring of this value (case-insensitive). | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|
| **externalId** | [**string**] | External ID value | (optional) defaults to undefined|


### Return type

**ListPeople200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPeopleCurrentContracts**
> ListContracts200Response listPeopleCurrentContracts()

List current contracts across all people, or only those of the people in `personId`. A person with no contract covering today has no row.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let personId: Array<number>; //Only rows for these people. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPeopleCurrentContracts(
    acceptVersion,
    cursor,
    limit,
    personId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **personId** | **Array&lt;number&gt;** | Only rows for these people. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListContracts200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPeopleCustomFields**
> ListPeopleCustomFields200Response listPeopleCustomFields()

List all custom fields across all people

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPeopleCustomFields(
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPeopleCustomFields200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPeopleNotes**
> ListPeopleNotes200Response listPeopleNotes()

List all person notes across all people

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPeopleNotes(
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPeopleNotes200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPeopleSkills**
> ListPeopleSkills200Response listPeopleSkills()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let personId: Array<number>; //Only rows for these people. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let skillId: Array<number>; //Only rows for these skills. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let includePlaceholders: boolean; //Include placeholders\' skills. A placeholder named in `personId` is always included. (optional) (default to false)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPeopleSkills(
    acceptVersion,
    cursor,
    limit,
    personId,
    skillId,
    includePlaceholders,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **personId** | **Array&lt;number&gt;** | Only rows for these people. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **skillId** | **Array&lt;number&gt;** | Only rows for these skills. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **includePlaceholders** | [**boolean**] | Include placeholders\&#39; skills. A placeholder named in &#x60;personId&#x60; is always included. | (optional) defaults to false|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPeopleSkills200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPeopleTags**
> ListPeopleTags200Response listPeopleTags()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPeopleTags(
    acceptVersion,
    cursor,
    limit,
    sortBy,
    order,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPeopleTags200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonActuals**
> ListPersonActuals200Response listPersonActuals()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let projectId: number; // (optional) (default to undefined)
let roleId: number; // (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPersonActuals(
    personId,
    acceptVersion,
    cursor,
    limit,
    projectId,
    roleId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **projectId** | [**number**] |  | (optional) defaults to undefined|
| **roleId** | [**number**] |  | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonActuals200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonAssignments**
> ListPersonAssignments200Response listPersonAssignments()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let projectId: number; // (optional) (default to undefined)
let roleId: number; // (optional) (default to undefined)
let startDate: string; //Include assignments that start or overlap with this date. Format: YYYY-MM-DD (optional) (default to undefined)
let endDate: string; //Include assignments that end on or overlap with this date. Format: YYYY-MM-DD (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPersonAssignments(
    personId,
    acceptVersion,
    cursor,
    limit,
    projectId,
    roleId,
    startDate,
    endDate,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **projectId** | [**number**] |  | (optional) defaults to undefined|
| **roleId** | [**number**] |  | (optional) defaults to undefined|
| **startDate** | [**string**] | Include assignments that start or overlap with this date. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **endDate** | [**string**] | Include assignments that end on or overlap with this date. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonAssignments200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonContracts**
> ListContracts200Response listPersonContracts()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 20)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPersonContracts(
    personId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 20|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListContracts200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonHolidays**
> ListPersonHolidays200Response listPersonHolidays()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listPersonHolidays(
    personId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListPersonHolidays200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonLeave**
> ListPersonLeave200Response listPersonLeave()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listPersonLeave(
    personId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListPersonLeave200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonProjects**
> ListClientProjects200Response listPersonProjects()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listPersonProjects(
    personId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListClientProjects200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonReports**
> ListPersonReports200Response listPersonReports()

The People report\'s Overview figures, from the same calculation as the People report (new) in the app. With startDate and endDate, the figures come in one period that is exactly the range, or with periodType, the range widened to whole weeks, months or quarters, one period each. Without startDate and endDate, they come in the periods the app\'s period picker opens on: four months from the month today is in, four quarters from the quarter today is in with periodType quarterly, or five weeks from the week holding the 1st of the month today is in with periodType weekly, so late in a month today can be after the last week. Near the start or end of a month, today in UTC can be in a different month from the caller\'s today, so a caller sending no range should send its own today, and the same one on every page: a walk that crosses midnight at the end of a month would otherwise switch periods part way through. With groupBy=personName,projectName, each person or placeholder also comes with the figures under them, for each project, in children. Lists the account\'s active people, and its active placeholders that have a contract and an assignment on a project that isn\'t a template, starting by the last period\'s end and ending no earlier than today or the first period\'s start, whichever is later, so it lists no placeholders when the last period ends before today. Unless includeArchived=false, it also lists archived people with work from the first period\'s start on, and archived placeholders that have that contract and assignment. includePlaceholders=false leaves out every placeholder, archived or not. includeArchived and includePlaceholders both default to true. On /reports/projects, includeArchived defaults to false. teamId, tagId, managerId, contractRoleId and contractEmploymentType choose which of them are listed: a person or placeholder must match every one of them sent, and one of the values sent for each is enough. When contractRoleId and contractEmploymentType are both sent, the rule for the two together, below, also applies. teamId keeps only those of them in the teams sent, and tagId those that hold one of the tags sent. managerId keeps those whose own managers include one of the users sent, and on an account with people team permissions turned on, also people, not placeholders, in a team whose people one of them manages. contractRoleId keeps those with a contract in one of the roles sent on the days the periods cover, then counts their hours, money, capacity and time off only on those contracts\' days, and lists only those contracts on their rows. contractEmploymentType does the same for people with a contract of the employment types sent. A placeholder matches it on the placeholder value alone, whatever days its contracts cover, and its figures then count only on the days of its contracts, or with contractRoleId, of its contracts in the roles sent. When both are sent, a person with a contract that matches both is listed only when one such contract overlaps the days the periods cover, and then every contract that matches both, at any date, counts. A person with no contract that matches both is listed, as in the app, when a contract in a role sent and another of a type sent overlap those days, but with no contracts and 0 hours, money, capacity and time off. With ids, lists the account\'s people and placeholders asked for, archived ones included, each with a row even when they have no work; ids that aren\'t the account\'s people or placeholders are left out, and includeArchived, includePlaceholders, teamId, tagId, managerId, contractRoleId and contractEmploymentType can\'t be sent with ids, but includeTentativeWork can. Time on tentative projects counts, as it does in the app\'s People report (new) with tentative projects turned on, unless includeTentativeWork=false leaves it out; on a tentative project a day before today counts only its logged hours. With includeTentativeWork=false, a placeholder left with no counted work in the periods can get no row, even when asked for with ids, as in the app\'s People report (new), so a page can have fewer rows than limit, or none, and still have a nextCursor. With includeTentativeWork=false and any of includeArchived=false, teamId, tagId, managerId, contractRoleId and contractEmploymentType sent, a placeholder is also listed only when it\'s a project member of a confirmed project that isn\'t a template, archived or not, as in the app\'s People report (new). Money is in the account\'s currency and not rounded, and hours are to 2 decimal places. A query parameter this endpoint doesn\'t take gets a 400 naming it. The filters take at most 150 values together, and more gets a 400. Each value sent counts, repeats included. includeArchived and includePlaceholders count as one each when sent, and includeTentativeWork doesn\'t count. Reports for one account wait their turn, together with /reports/projects: a request that waits too long gets a 429, and one that runs out of time a 503, both with Retry-After. The figures can differ from /reports/people/{personId}, which uses an older calculation, rounds, and takes startDate as the first day of a periodType period rather than one end of a range. Here totalUtilization and billableUtilization aren\'t rounded, and are null rather than 0 when there\'s no effective capacity. This endpoint is available only to Advanced Plan users, and the beta is currently closed. Please contact help@runn.io if you\'d like to join the waiting list.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let ids: Array<number>; //Only these people, all in one page whatever the limit. Repeat the parameter for each id. Can\'t be used with cursor. (optional) (default to undefined)
let today: string; //The day the figures are for, within a day of today in UTC, so a caller can use its own date as the app does. Defaults to today in UTC. Send the same one on every page, or leave it out on every page: a cursor made with a different today, or with today sent on one page and not the other, gets a 400. (optional) (default to undefined)
let startDate: string; //The first day the figures cover. Send both startDate and endDate, or neither for the report\'s default range, which the report\'s description gives. Both dates must be from 1900-01-01 to 2999-12-31, and a range covers at most 731 days, both ends included. Send the same range on every page: a cursor made with a different range gets a 400. (optional) (default to undefined)
let endDate: string; //The last day the figures cover. See startDate. (optional) (default to undefined)
let periodType: 'weekly' | 'monthly' | 'quarterly'; //Splits the figures into ISO weeks (Monday to Sunday), calendar months or calendar quarters, with an entry in metrics for each period. With startDate and endDate, the range widens to whole periods, from the one startDate is in to the one endDate is in, and covers at most 54 periods and 731 days. Without startDate and endDate, the periods are the ones the app\'s period picker opens on: four months from the month today is in, four quarters from the quarter today is in, or five weeks from the week holding the 1st of the month today is in, so late in a month today can be after the last week. Near the start or end of a month, today in UTC can be in a different month from the caller\'s today, so a caller sending periodType without a range should send its own today. Send the same periodType on every page: a cursor made with a different one gets a 400. (optional) (default to undefined)
let groupBy: 'personName' | 'personName,projectName'; //Each value names a column of the report: projectName is the project, and personName is the person or placeholder. Both group by id, so two projects or people with the same name stay apart. Send personName,projectName with no space after the comma. personName, the default, gives the same response as sending no groupBy. personName,projectName also gives each person children, as the People report (new) in the app shows them: the figures under them for each project, in project name order, after a noProject group, the app\'s (No Project) row, where the app shows one. They come in the same periods as metrics, and with personName,projectName there can be at most 14 of them: a range split into more gets a 400. See children. With personName,projectName, a page holds at most 10 people: a larger limit, the default included, is lowered to 10, and more than 10 different ids get a 400. The page\'s people get their children from one more query, so the page takes longer. (optional) (default to undefined)
let fields: Array<'isArchived' | 'isPlaceholder' | 'contracts' | 'resourcingRequest' | 'revenue' | 'projectCosts' | 'businessCost' | 'totalHours' | 'billableHours' | 'nonBillableHours' | 'totalUtilization' | 'billableUtilization' | 'contractCapacity' | 'effectiveCapacity' | 'remainingAvailability' | 'timeOff' | 'overtime' | 'id' | 'name'>; //The fields to give. Without fields, the response has every field, the columns of the report\'s Overview in the app. Repeat the parameter for each name, as with ids. id and name always come, named or not. kind on each child, and startDate and endDate on each period, always come too, but fields doesn\'t take their names. metrics and children come whenever the request gives them, even when fields names nothing in them. The names apply to the rows, each period in metrics, and each child and its periods, so a name only some of them have is fine. A field the caller can\'t see is left out and named in hiddenFields, as without fields. Asking for fewer fields makes the response smaller, not the report faster. (optional) (default to undefined)
let includeArchived: boolean; //false lists only active people and placeholders, as the Person State filter set to Active does in the app\'s People report (new). Defaults to true, which also lists archived people with work from the first period\'s start on: an assignment ending on or after it, or an actual dated on or after it. It never lists an archived person with no work from then on. An archived placeholder is listed only when it meets the rule for every placeholder, under includePlaceholders. On /reports/projects, includeArchived defaults to false. Send the same value on every page: a cursor made with a different one gets a 400. Can\'t be sent with ids, which lists archived people and placeholders anyway. (optional) (default to undefined)
let includePlaceholders: boolean; //false leaves placeholders out and lists only people, as the Person Type filter set to Person does in the app\'s People report (new). Defaults to true, which lists the placeholders the report lists: those with a contract and an assignment on a project that isn\'t a template, starting by the last period\'s end and ending no earlier than today or the first period\'s start, whichever is later. There is no value for placeholders only. On /people, includePlaceholders defaults to false. Send the same value on every page: a cursor made with a different one gets a 400. Can\'t be sent with ids, which lists placeholders anyway. (optional) (default to undefined)
let teamId: Array<number>; //Only people and placeholders whose team is one of these, the team set on the person, as teamId on each person from GET /people gives it. A person or placeholder with no team never matches, and there is no value for \"no team\". An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let tagId: Array<number>; //Only people and placeholders that hold one of these people tags, as GET /people-tags gives them. A tag matches by its name ignoring case, as in the app, so a person or placeholder holding the same name in another case matches too. An archived tag still matches the people and placeholders that hold it. The id of a project tag, from GET /project-tags, matches nothing. An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let managerId: Array<number>; //Only people and placeholders that one of these users manages, as the Manager filter does in the app. The values are user ids, as GET /users gives them, not people ids. A user who is one of a person\'s or placeholder\'s own managers always matches. On an account with people team permissions turned on, a user who manages the people of a person\'s team matches that person too; this never matches a placeholder, or a person with no team. An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let contractRoleId: Array<number>; //Only people and placeholders with a contract in one of these roles on the days the report covers, as the Default Role filter does in the app\'s People report (new). The days covered are the range sent, with periodType the range widened to whole periods, or without a range the default periods. It changes the figures too, not only who is listed: hours, money, capacity and time off count only on the days of the person\'s contracts in these roles, and contracts on each row lists only those contracts. With contractEmploymentType too, see that parameter for which contracts count. The values are role ids, as GET /roles gives them. An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let contractEmploymentType: Array<'employee' | 'contractor' | 'placeholder'>; //Only people and placeholders of these employment types, as the Employment Type filter does in the app\'s People report (new). A person matches with a contract of one of the types on the days the report covers, the same days as for contractRoleId. placeholder is the app\'s \"N/A (Placeholders)\" option and the only value a placeholder matches, whatever its contract says and whatever days its contracts cover, so employee and contractor never match a placeholder. Like contractRoleId, it changes the figures too: hours, money, capacity and time off count only on the days of the contracts it keeps, and contracts on each row lists only those contracts. A placeholder keeps all its contracts, or with contractRoleId those in the roles sent, so its work on days none of them covers counts as 0. Sent with contractRoleId, a person with a contract that matches both is listed only when one such contract overlaps the days covered, and then every contract that matches both, at any date, is kept. A person with no contract that matches both is listed, as in the app, when a contract in one of the roles and another of one of the types overlap the days covered, but with no contracts and 0 hours, money, capacity and time off. Repeat the parameter to match any of several, at most 3 times. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. (optional) (default to undefined)
let includeTentativeWork: boolean; //false leaves work on tentative projects out of every figure, as turning off tentative projects does in the app\'s People report (new): hours, revenue, costs and utilization, and with groupBy=personName,projectName the child for a tentative project is left out of children. With false, a contract whose only work is on tentative projects can stop counting towards capacity, as in the app\'s People report (new). Defaults to true, which counts that work. It changes the figures, not who is listed, with two exceptions, both as in the app\'s People report (new). With false, a placeholder left with no counted work in the periods can get no row, even when asked for with ids. And with false and any of includeArchived=false, teamId, tagId, managerId, contractRoleId and contractEmploymentType sent, a placeholder is listed only when it\'s a project member of a confirmed project that isn\'t a template, archived or not. Real people always keep a row. So a page can hold fewer rows than limit, or none, and still have a nextCursor. Can be sent with ids. Send the same value on every page: a cursor made with a different one gets a 400. (optional) (default to undefined)

const { status, data } = await apiInstance.listPersonReports(
    acceptVersion,
    cursor,
    limit,
    ids,
    today,
    startDate,
    endDate,
    periodType,
    groupBy,
    fields,
    includeArchived,
    includePlaceholders,
    teamId,
    tagId,
    managerId,
    contractRoleId,
    contractEmploymentType,
    includeTentativeWork
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **ids** | **Array&lt;number&gt;** | Only these people, all in one page whatever the limit. Repeat the parameter for each id. Can\&#39;t be used with cursor. | (optional) defaults to undefined|
| **today** | [**string**] | The day the figures are for, within a day of today in UTC, so a caller can use its own date as the app does. Defaults to today in UTC. Send the same one on every page, or leave it out on every page: a cursor made with a different today, or with today sent on one page and not the other, gets a 400. | (optional) defaults to undefined|
| **startDate** | [**string**] | The first day the figures cover. Send both startDate and endDate, or neither for the report\&#39;s default range, which the report\&#39;s description gives. Both dates must be from 1900-01-01 to 2999-12-31, and a range covers at most 731 days, both ends included. Send the same range on every page: a cursor made with a different range gets a 400. | (optional) defaults to undefined|
| **endDate** | [**string**] | The last day the figures cover. See startDate. | (optional) defaults to undefined|
| **periodType** | [**&#39;weekly&#39; | &#39;monthly&#39; | &#39;quarterly&#39;**]**Array<&#39;weekly&#39; &#124; &#39;monthly&#39; &#124; &#39;quarterly&#39;>** | Splits the figures into ISO weeks (Monday to Sunday), calendar months or calendar quarters, with an entry in metrics for each period. With startDate and endDate, the range widens to whole periods, from the one startDate is in to the one endDate is in, and covers at most 54 periods and 731 days. Without startDate and endDate, the periods are the ones the app\&#39;s period picker opens on: four months from the month today is in, four quarters from the quarter today is in, or five weeks from the week holding the 1st of the month today is in, so late in a month today can be after the last week. Near the start or end of a month, today in UTC can be in a different month from the caller\&#39;s today, so a caller sending periodType without a range should send its own today. Send the same periodType on every page: a cursor made with a different one gets a 400. | (optional) defaults to undefined|
| **groupBy** | [**&#39;personName&#39; | &#39;personName,projectName&#39;**]**Array<&#39;personName&#39; &#124; &#39;personName,projectName&#39;>** | Each value names a column of the report: projectName is the project, and personName is the person or placeholder. Both group by id, so two projects or people with the same name stay apart. Send personName,projectName with no space after the comma. personName, the default, gives the same response as sending no groupBy. personName,projectName also gives each person children, as the People report (new) in the app shows them: the figures under them for each project, in project name order, after a noProject group, the app\&#39;s (No Project) row, where the app shows one. They come in the same periods as metrics, and with personName,projectName there can be at most 14 of them: a range split into more gets a 400. See children. With personName,projectName, a page holds at most 10 people: a larger limit, the default included, is lowered to 10, and more than 10 different ids get a 400. The page\&#39;s people get their children from one more query, so the page takes longer. | (optional) defaults to undefined|
| **fields** | **Array<&#39;isArchived&#39; &#124; &#39;isPlaceholder&#39; &#124; &#39;contracts&#39; &#124; &#39;resourcingRequest&#39; &#124; &#39;revenue&#39; &#124; &#39;projectCosts&#39; &#124; &#39;businessCost&#39; &#124; &#39;totalHours&#39; &#124; &#39;billableHours&#39; &#124; &#39;nonBillableHours&#39; &#124; &#39;totalUtilization&#39; &#124; &#39;billableUtilization&#39; &#124; &#39;contractCapacity&#39; &#124; &#39;effectiveCapacity&#39; &#124; &#39;remainingAvailability&#39; &#124; &#39;timeOff&#39; &#124; &#39;overtime&#39; &#124; &#39;id&#39; &#124; &#39;name&#39;>** | The fields to give. Without fields, the response has every field, the columns of the report\&#39;s Overview in the app. Repeat the parameter for each name, as with ids. id and name always come, named or not. kind on each child, and startDate and endDate on each period, always come too, but fields doesn\&#39;t take their names. metrics and children come whenever the request gives them, even when fields names nothing in them. The names apply to the rows, each period in metrics, and each child and its periods, so a name only some of them have is fine. A field the caller can\&#39;t see is left out and named in hiddenFields, as without fields. Asking for fewer fields makes the response smaller, not the report faster. | (optional) defaults to undefined|
| **includeArchived** | [**boolean**] | false lists only active people and placeholders, as the Person State filter set to Active does in the app\&#39;s People report (new). Defaults to true, which also lists archived people with work from the first period\&#39;s start on: an assignment ending on or after it, or an actual dated on or after it. It never lists an archived person with no work from then on. An archived placeholder is listed only when it meets the rule for every placeholder, under includePlaceholders. On /reports/projects, includeArchived defaults to false. Send the same value on every page: a cursor made with a different one gets a 400. Can\&#39;t be sent with ids, which lists archived people and placeholders anyway. | (optional) defaults to undefined|
| **includePlaceholders** | [**boolean**] | false leaves placeholders out and lists only people, as the Person Type filter set to Person does in the app\&#39;s People report (new). Defaults to true, which lists the placeholders the report lists: those with a contract and an assignment on a project that isn\&#39;t a template, starting by the last period\&#39;s end and ending no earlier than today or the first period\&#39;s start, whichever is later. There is no value for placeholders only. On /people, includePlaceholders defaults to false. Send the same value on every page: a cursor made with a different one gets a 400. Can\&#39;t be sent with ids, which lists placeholders anyway. | (optional) defaults to undefined|
| **teamId** | **Array&lt;number&gt;** | Only people and placeholders whose team is one of these, the team set on the person, as teamId on each person from GET /people gives it. A person or placeholder with no team never matches, and there is no value for \&quot;no team\&quot;. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **tagId** | **Array&lt;number&gt;** | Only people and placeholders that hold one of these people tags, as GET /people-tags gives them. A tag matches by its name ignoring case, as in the app, so a person or placeholder holding the same name in another case matches too. An archived tag still matches the people and placeholders that hold it. The id of a project tag, from GET /project-tags, matches nothing. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **managerId** | **Array&lt;number&gt;** | Only people and placeholders that one of these users manages, as the Manager filter does in the app. The values are user ids, as GET /users gives them, not people ids. A user who is one of a person\&#39;s or placeholder\&#39;s own managers always matches. On an account with people team permissions turned on, a user who manages the people of a person\&#39;s team matches that person too; this never matches a placeholder, or a person with no team. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **contractRoleId** | **Array&lt;number&gt;** | Only people and placeholders with a contract in one of these roles on the days the report covers, as the Default Role filter does in the app\&#39;s People report (new). The days covered are the range sent, with periodType the range widened to whole periods, or without a range the default periods. It changes the figures too, not only who is listed: hours, money, capacity and time off count only on the days of the person\&#39;s contracts in these roles, and contracts on each row lists only those contracts. With contractEmploymentType too, see that parameter for which contracts count. The values are role ids, as GET /roles gives them. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **contractEmploymentType** | **Array<&#39;employee&#39; &#124; &#39;contractor&#39; &#124; &#39;placeholder&#39;>** | Only people and placeholders of these employment types, as the Employment Type filter does in the app\&#39;s People report (new). A person matches with a contract of one of the types on the days the report covers, the same days as for contractRoleId. placeholder is the app\&#39;s \&quot;N/A (Placeholders)\&quot; option and the only value a placeholder matches, whatever its contract says and whatever days its contracts cover, so employee and contractor never match a placeholder. Like contractRoleId, it changes the figures too: hours, money, capacity and time off count only on the days of the contracts it keeps, and contracts on each row lists only those contracts. A placeholder keeps all its contracts, or with contractRoleId those in the roles sent, so its work on days none of them covers counts as 0. Sent with contractRoleId, a person with a contract that matches both is listed only when one such contract overlaps the days covered, and then every contract that matches both, at any date, is kept. A person with no contract that matches both is listed, as in the app, when a contract in one of the roles and another of one of the types overlap the days covered, but with no contracts and 0 hours, money, capacity and time off. Repeat the parameter to match any of several, at most 3 times. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. | (optional) defaults to undefined|
| **includeTentativeWork** | [**boolean**] | false leaves work on tentative projects out of every figure, as turning off tentative projects does in the app\&#39;s People report (new): hours, revenue, costs and utilization, and with groupBy&#x3D;personName,projectName the child for a tentative project is left out of children. With false, a contract whose only work is on tentative projects can stop counting towards capacity, as in the app\&#39;s People report (new). Defaults to true, which counts that work. It changes the figures, not who is listed, with two exceptions, both as in the app\&#39;s People report (new). With false, a placeholder left with no counted work in the periods can get no row, even when asked for with ids. And with false and any of includeArchived&#x3D;false, teamId, tagId, managerId, contractRoleId and contractEmploymentType sent, a placeholder is listed only when it\&#39;s a project member of a confirmed project that isn\&#39;t a template, archived or not. Real people always keep a row. So a page can hold fewer rows than limit, or none, and still have a nextCursor. Can be sent with ids. Send the same value on every page: a cursor made with a different one gets a 400. | (optional) defaults to undefined|


### Return type

**ListPersonReports200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonRequests**
> ListPersonRequests200Response listPersonRequests()

List person requests across all projects, or only those of the projects in `projectId`.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPersonRequests(
    acceptVersion,
    cursor,
    limit,
    projectId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonRequests200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonRosteredTimeOffs**
> ListPersonLeave200Response listPersonRosteredTimeOffs()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listPersonRosteredTimeOffs(
    personId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListPersonLeave200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPersonSkills**
> ListPersonSkills200Response listPersonSkills()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPersonSkills(
    personId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonSkills200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPhaseBudgetRoles**
> ListPhaseBudgetRoles200Response listPhaseBudgetRoles()

List the budget for each role on each phase, across all projects or only those in `projectId`. Template projects are left out. A null phaseId is the project\'s \'No Phase\' budget. Rows are listed whatever the budget method, but only count toward the project\'s budget for \'PHASE_AND_ROLE\'. `modifiedAfter` matches a change to estimatedMinutes, but a rate change moves estimatedBudget without moving `updatedAt`. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let phaseId: number; //Only return budgets for this phase. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPhaseBudgetRoles(
    acceptVersion,
    cursor,
    limit,
    projectId,
    phaseId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **phaseId** | [**number**] | Only return budgets for this phase. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPhaseBudgetRoles200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPhases**
> ListPhases200Response listPhases()

List phases across all projects, or only those of the projects in `projectId`. Phases of template projects are left out.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPhases(
    acceptVersion,
    cursor,
    limit,
    projectId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPhases200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listPlaceholders**
> ListPlaceholders200Response listPlaceholders()

Note: The /people/_* endpoints also allows getting information on placeholders when using the `includePlaceholders` query parameter.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listPlaceholders(
    acceptVersion,
    cursor,
    limit,
    sortBy,
    order,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPlaceholders200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectActuals**
> ListPersonActuals200Response listProjectActuals()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let personId: number; // (optional) (default to undefined)
let roleId: number; // (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectActuals(
    projectId,
    acceptVersion,
    cursor,
    limit,
    personId,
    roleId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **personId** | [**number**] |  | (optional) defaults to undefined|
| **roleId** | [**number**] |  | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonActuals200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectAssignments**
> ListPersonAssignments200Response listProjectAssignments()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let personId: number; // (optional) (default to undefined)
let roleId: number; // (optional) (default to undefined)
let startDate: string; //Include assignments that start or overlap with this date. Format: YYYY-MM-DD (optional) (default to undefined)
let endDate: string; //Include assignments that end on or overlap with this date. Format: YYYY-MM-DD (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectAssignments(
    projectId,
    acceptVersion,
    cursor,
    limit,
    personId,
    roleId,
    startDate,
    endDate,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **personId** | [**number**] |  | (optional) defaults to undefined|
| **roleId** | [**number**] |  | (optional) defaults to undefined|
| **startDate** | [**string**] | Include assignments that start or overlap with this date. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **endDate** | [**string**] | Include assignments that end on or overlap with this date. Format: YYYY-MM-DD | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonAssignments200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectBudgetRoles**
> ListBudgetRoles200Response listProjectBudgetRoles()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectBudgetRoles(
    projectId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListBudgetRoles200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectCustomFields**
> ListProjectCustomFields200Response listProjectCustomFields()

List all custom fields across all projects

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectCustomFields(
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListProjectCustomFields200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectMembers**
> ListProjectMembers200Response listProjectMembers()

This endpoint excludes changes for when people are removed from a project. A person has one row for each role and workstream they hold on a project. Filter by `projectId` to get the roles of the people on one project.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)
let projectId: number; //Only return members of this project (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectMembers(
    acceptVersion,
    cursor,
    limit,
    modifiedAfter,
    projectId
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|
| **projectId** | [**number**] | Only return members of this project | (optional) defaults to undefined|


### Return type

**ListProjectMembers200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectMilestones**
> ListMilestones200Response listProjectMilestones()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let startDate: string; //Milestones on this date or newer. Defaults to Monday of the current week. Format: YYYY-MM-DD. (optional) (default to undefined)
let endDate: string; //Milestones on this date or older. Format: YYYY-MM-DD. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectMilestones(
    projectId,
    acceptVersion,
    cursor,
    limit,
    startDate,
    endDate,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **startDate** | [**string**] | Milestones on this date or newer. Defaults to Monday of the current week. Format: YYYY-MM-DD. | (optional) defaults to undefined|
| **endDate** | [**string**] | Milestones on this date or older. Format: YYYY-MM-DD. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListMilestones200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectNotes**
> ListProjectNotes200Response listProjectNotes()

List project notes across all projects, or only those of the projects in `projectId`.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectNotes(
    acceptVersion,
    cursor,
    limit,
    projectId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListProjectNotes200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectOtherExpenses**
> ListOtherExpenses200Response listProjectOtherExpenses()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; //Unique identifier for the project the expenses are for. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 20)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectOtherExpenses(
    projectId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] | Unique identifier for the project the expenses are for. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 20|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListOtherExpenses200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectPeople**
> ListProjectPeople200Response listProjectPeople()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let includeArchived: boolean; // (default to true)
let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listProjectPeople(
    includeArchived,
    projectId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **includeArchived** | [**boolean**] |  | defaults to true|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListProjectPeople200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectPersonRequests**
> ListPersonRequests200Response listProjectPersonRequests()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectPersonRequests(
    projectId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonRequests200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectPhaseBudgetRoles**
> ListPhaseBudgetRoles200Response listProjectPhaseBudgetRoles()

List the budget for each role on each phase of a project. Budgets with a null phaseId belong to the project\'s \'No Phase\' budget. Rows are listed whatever the budget method, but only count toward the project\'s budget for \'PHASE_AND_ROLE\'. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let phaseId: number; //Only return budgets for this phase. (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectPhaseBudgetRoles(
    projectId,
    acceptVersion,
    cursor,
    limit,
    phaseId
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **phaseId** | [**number**] | Only return budgets for this phase. | (optional) defaults to undefined|


### Return type

**ListPhaseBudgetRoles200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectPhases**
> ListPhases200Response listProjectPhases()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 20)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectPhases(
    projectId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 20|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPhases200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectRates**
> ListProjectRates200Response listProjectRates()

List role rates across all projects, or only those of the projects in `projectId`.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 100)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectRates(
    acceptVersion,
    cursor,
    limit,
    projectId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 100|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListProjectRates200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectReports**
> ListProjectReports200Response listProjectReports()

The Project report\'s Overview figures, from the same calculation as the Project report (new) in the app. Without ids, archived projects are left out unless includeArchived=true, and tentative projects are left out unless isConfirmed=false is sent. On /reports/people, includeArchived defaults to true. isConfirmed, clientId, teamId, pricingModel, tagId and managerId choose the projects listed: a project must match every one of them sent, and one of the values sent for each is enough. Without startDate and endDate, the figures cover each project\'s whole life, taken as 1950-01-01 to the end of the year ten years after today, and the list holds every project the filters choose. With them, the figures cover only the days in the range, and the list holds only the projects the filters choose that have work in it: an assignment running into the range, or an actual or other expense dated in it. A listed project can still show 0 hours, as when the range holds none of its assignments\' working days, or its only work there is an other expense, a placeholder\'s assignment before today, or, on a tentative project, work before today. With periodType, the figures also come split into weeks, months or quarters in metrics, and the range sent widens to whole periods, which the figures, the list and range then cover. With periodType and no startDate and endDate, the figures cover the default periods described under periodType, not each project\'s whole life, and the list holds only the projects the filters choose that have work in them, not every project the filters choose. With groupBy=projectName,personName, each project also comes with the figures under it, for each person and for its other expenses, in children. The budgets remaining always read the project\'s whole life, so they leave out the work in a range or period after the end of the year ten years after today, which the other figures count. With ids, the list holds the projects asked for, archived and tentative ones included, each with a row even when it has no work in the range; ids that aren\'t the account\'s projects, or are project templates, are left out, and includeArchived, isConfirmed, clientId, teamId, pricingModel, tagId and managerId can\'t be sent with ids. Either way a day up to and including today counts its logged hours, a later day its scheduled hours, and a day with only one of them that one; a tentative project\'s days before today count nothing. Money is in the account\'s currency and not rounded, and hours are to 2 decimal places. A query parameter this endpoint doesn\'t take gets a 400 naming it. The filters take at most 150 values together, and more gets a 400. Each value sent counts, repeats included. includeArchived counts as one when sent. Reports for one account wait their turn, together with /reports/people: a request that waits too long gets a 429, and one that runs out of time a 503, both with Retry-After. The figures can differ from /reports/projects/{projectId}, which uses an older calculation and rounds. This endpoint is available only to Advanced Plan users, and the beta is currently closed. Please contact help@runn.io if you\'d like to join the waiting list.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let ids: Array<number>; //Only these projects, all in one page whatever the limit. Repeat the parameter for each id. Can\'t be used with cursor. (optional) (default to undefined)
let today: string; //The day the figures are for, within a day of today in UTC, so a caller can use its own date as the app does. Defaults to today in UTC. Send the same one on every page, or leave it out on every page: a cursor made with a different today, or with today sent on one page and not the other, gets a 400. (optional) (default to undefined)
let startDate: string; //The first day the figures cover. Send both startDate and endDate, or neither for the report\'s default range, which the report\'s description gives. Both dates must be from 1900-01-01 to 2999-12-31. Send the same range on every page: a cursor made with a different range gets a 400. (optional) (default to undefined)
let endDate: string; //The last day the figures cover. See startDate. (optional) (default to undefined)
let periodType: 'weekly' | 'monthly' | 'quarterly'; //Splits the figures into ISO weeks (Monday to Sunday), calendar months or calendar quarters, with an entry in metrics for each period. With startDate and endDate, the range widens to whole periods, from the one startDate is in to the one endDate is in, and covers at most 54 periods, however many days that is. Without startDate and endDate, the periods are the ones the app\'s period picker opens on: four months from the month today is in, four quarters from the quarter today is in, or five weeks from the week holding the 1st of the month today is in, so late in a month today can be after the last week. Near the start or end of a month, today in UTC can be in a different month from the caller\'s today, so a caller sending periodType without a range should send its own today. Send the same periodType on every page: a cursor made with a different one gets a 400. (optional) (default to undefined)
let groupBy: 'projectName' | 'projectName,personName'; //Each value names a column of the report: projectName is the project, and personName is the person or placeholder. Both group by id, so two projects or people with the same name stay apart. Send projectName,personName with no space after the comma. projectName, the default, gives the same response as sending no groupBy. projectName,personName also gives each project children: the figures under it for each person or placeholder, and for its other expenses, as the Project report (new) in the app shows them. See children. It can\'t be sent with periodType, as the children aren\'t split into periods. With projectName,personName, a page holds at most 10 projects: a larger limit, the default included, is lowered to 10, and more than 10 different ids get a 400. The page\'s projects get their children from one more query, so the page takes longer. (optional) (default to undefined)
let fields: Array<'clientName' | 'isArchived' | 'isConfirmed' | 'pricingModel' | 'budgetMethod' | 'projectBudget' | 'projectBudgetRemaining' | 'phaseRoleBudget' | 'phaseRoleBudgetRemaining' | 'phaseRoleBudgetHours' | 'phaseRoleBudgetRemainingHours' | 'tmBenchmark' | 'revenue' | 'costs' | 'profit' | 'margin' | 'totalHours' | 'billableHours' | 'nonBillableHours' | 'isPlaceholder' | 'otherExpensesBudget' | 'otherExpensesBudgetRemaining' | 'id' | 'name'>; //The fields to give. Without fields, the response has every field, the columns of the report\'s Overview in the app. Repeat the parameter for each name, as with ids. id and name always come, named or not. kind on each child, and startDate and endDate on each period, always come too, but fields doesn\'t take their names. metrics and children come whenever the request gives them, even when fields names nothing in them. The names apply to the rows, each period in metrics, and each child and its periods, so a name only some of them have is fine. A field the caller can\'t see is left out and named in hiddenFields, as without fields. Asking for fewer fields makes the response smaller, not the report faster. (optional) (default to undefined)
let includeArchived: boolean; //true lists archived projects as well as active ones. Defaults to false, active projects only, unlike GET /projects and /reports/people, where it defaults to true. Send the same value on every page: a cursor made with a different one gets a 400. Can\'t be sent with ids, which lists archived projects anyway. (optional) (default to undefined)
let isConfirmed: Array<boolean>; //true lists confirmed projects, false lists tentative projects, and isConfirmed=true&isConfirmed=false lists both. Send it at most 2 times. Defaults to true, confirmed projects only, unlike GET /projects, which lists both. On a tentative project, a day before today counts nothing. Can\'t be sent with ids, which lists tentative projects anyway. Send the same values on every page: a cursor made with different ones gets a 400. (optional) (default to undefined)
let clientId: Array<number>; //Only projects of these clients. An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let teamId: Array<number>; //Only projects whose team is one of these, the team set on the project itself. A project with no team never matches, and there is no value for \"no team\". An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let pricingModel: Array<'fp' | 'tm' | 'nb'>; //Only projects with this pricing model: tm for Time and Materials, fp for Fixed Price, nb for Non-Billable, as pricingModel on each project gives it. Repeat the parameter to match any of several, at most 3 times. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. (optional) (default to undefined)
let tagId: Array<number>; //Only projects that hold one of these project tags, as GET /project-tags gives them. A tag matches by its name ignoring case, as in the app, so a project holding another tag whose name differs only in case matches too. An archived tag still matches the projects that hold it. The id of a people tag, from GET /people-tags, matches nothing. An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let managerId: Array<number>; //Only projects that one of these users manages, as in the app: a user who is one of the project\'s own managers, or a project manager of its team, the team set on the project itself. The values are user ids, as GET /users gives them, not people ids. A project with no team matches only through its own managers. An id that isn\'t one of the account\'s matches nothing, so a mistyped id gives a smaller report, not an error. Can\'t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectReports(
    acceptVersion,
    cursor,
    limit,
    ids,
    today,
    startDate,
    endDate,
    periodType,
    groupBy,
    fields,
    includeArchived,
    isConfirmed,
    clientId,
    teamId,
    pricingModel,
    tagId,
    managerId
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **ids** | **Array&lt;number&gt;** | Only these projects, all in one page whatever the limit. Repeat the parameter for each id. Can\&#39;t be used with cursor. | (optional) defaults to undefined|
| **today** | [**string**] | The day the figures are for, within a day of today in UTC, so a caller can use its own date as the app does. Defaults to today in UTC. Send the same one on every page, or leave it out on every page: a cursor made with a different today, or with today sent on one page and not the other, gets a 400. | (optional) defaults to undefined|
| **startDate** | [**string**] | The first day the figures cover. Send both startDate and endDate, or neither for the report\&#39;s default range, which the report\&#39;s description gives. Both dates must be from 1900-01-01 to 2999-12-31. Send the same range on every page: a cursor made with a different range gets a 400. | (optional) defaults to undefined|
| **endDate** | [**string**] | The last day the figures cover. See startDate. | (optional) defaults to undefined|
| **periodType** | [**&#39;weekly&#39; | &#39;monthly&#39; | &#39;quarterly&#39;**]**Array<&#39;weekly&#39; &#124; &#39;monthly&#39; &#124; &#39;quarterly&#39;>** | Splits the figures into ISO weeks (Monday to Sunday), calendar months or calendar quarters, with an entry in metrics for each period. With startDate and endDate, the range widens to whole periods, from the one startDate is in to the one endDate is in, and covers at most 54 periods, however many days that is. Without startDate and endDate, the periods are the ones the app\&#39;s period picker opens on: four months from the month today is in, four quarters from the quarter today is in, or five weeks from the week holding the 1st of the month today is in, so late in a month today can be after the last week. Near the start or end of a month, today in UTC can be in a different month from the caller\&#39;s today, so a caller sending periodType without a range should send its own today. Send the same periodType on every page: a cursor made with a different one gets a 400. | (optional) defaults to undefined|
| **groupBy** | [**&#39;projectName&#39; | &#39;projectName,personName&#39;**]**Array<&#39;projectName&#39; &#124; &#39;projectName,personName&#39;>** | Each value names a column of the report: projectName is the project, and personName is the person or placeholder. Both group by id, so two projects or people with the same name stay apart. Send projectName,personName with no space after the comma. projectName, the default, gives the same response as sending no groupBy. projectName,personName also gives each project children: the figures under it for each person or placeholder, and for its other expenses, as the Project report (new) in the app shows them. See children. It can\&#39;t be sent with periodType, as the children aren\&#39;t split into periods. With projectName,personName, a page holds at most 10 projects: a larger limit, the default included, is lowered to 10, and more than 10 different ids get a 400. The page\&#39;s projects get their children from one more query, so the page takes longer. | (optional) defaults to undefined|
| **fields** | **Array<&#39;clientName&#39; &#124; &#39;isArchived&#39; &#124; &#39;isConfirmed&#39; &#124; &#39;pricingModel&#39; &#124; &#39;budgetMethod&#39; &#124; &#39;projectBudget&#39; &#124; &#39;projectBudgetRemaining&#39; &#124; &#39;phaseRoleBudget&#39; &#124; &#39;phaseRoleBudgetRemaining&#39; &#124; &#39;phaseRoleBudgetHours&#39; &#124; &#39;phaseRoleBudgetRemainingHours&#39; &#124; &#39;tmBenchmark&#39; &#124; &#39;revenue&#39; &#124; &#39;costs&#39; &#124; &#39;profit&#39; &#124; &#39;margin&#39; &#124; &#39;totalHours&#39; &#124; &#39;billableHours&#39; &#124; &#39;nonBillableHours&#39; &#124; &#39;isPlaceholder&#39; &#124; &#39;otherExpensesBudget&#39; &#124; &#39;otherExpensesBudgetRemaining&#39; &#124; &#39;id&#39; &#124; &#39;name&#39;>** | The fields to give. Without fields, the response has every field, the columns of the report\&#39;s Overview in the app. Repeat the parameter for each name, as with ids. id and name always come, named or not. kind on each child, and startDate and endDate on each period, always come too, but fields doesn\&#39;t take their names. metrics and children come whenever the request gives them, even when fields names nothing in them. The names apply to the rows, each period in metrics, and each child and its periods, so a name only some of them have is fine. A field the caller can\&#39;t see is left out and named in hiddenFields, as without fields. Asking for fewer fields makes the response smaller, not the report faster. | (optional) defaults to undefined|
| **includeArchived** | [**boolean**] | true lists archived projects as well as active ones. Defaults to false, active projects only, unlike GET /projects and /reports/people, where it defaults to true. Send the same value on every page: a cursor made with a different one gets a 400. Can\&#39;t be sent with ids, which lists archived projects anyway. | (optional) defaults to undefined|
| **isConfirmed** | **Array&lt;boolean&gt;** | true lists confirmed projects, false lists tentative projects, and isConfirmed&#x3D;true&amp;isConfirmed&#x3D;false lists both. Send it at most 2 times. Defaults to true, confirmed projects only, unlike GET /projects, which lists both. On a tentative project, a day before today counts nothing. Can\&#39;t be sent with ids, which lists tentative projects anyway. Send the same values on every page: a cursor made with different ones gets a 400. | (optional) defaults to undefined|
| **clientId** | **Array&lt;number&gt;** | Only projects of these clients. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **teamId** | **Array&lt;number&gt;** | Only projects whose team is one of these, the team set on the project itself. A project with no team never matches, and there is no value for \&quot;no team\&quot;. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **pricingModel** | **Array<&#39;fp&#39; &#124; &#39;tm&#39; &#124; &#39;nb&#39;>** | Only projects with this pricing model: tm for Time and Materials, fp for Fixed Price, nb for Non-Billable, as pricingModel on each project gives it. Repeat the parameter to match any of several, at most 3 times. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. | (optional) defaults to undefined|
| **tagId** | **Array&lt;number&gt;** | Only projects that hold one of these project tags, as GET /project-tags gives them. A tag matches by its name ignoring case, as in the app, so a project holding another tag whose name differs only in case matches too. An archived tag still matches the projects that hold it. The id of a people tag, from GET /people-tags, matches nothing. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **managerId** | **Array&lt;number&gt;** | Only projects that one of these users manages, as in the app: a user who is one of the project\&#39;s own managers, or a project manager of its team, the team set on the project itself. The values are user ids, as GET /users gives them, not people ids. A project with no team matches only through its own managers. An id that isn\&#39;t one of the account\&#39;s matches nothing, so a mistyped id gives a smaller report, not an error. Can\&#39;t be sent with ids. Send the same values on every page: a cursor made with different ones gets a 400. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|


### Return type

**ListProjectReports200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectRoleRates**
> ListProjectRates200Response listProjectRoleRates()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectRoleRates(
    projectId,
    acceptVersion,
    cursor,
    limit,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListProjectRates200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectTags**
> ListProjectTags200Response listProjectTags()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let includeArchived: boolean; // (optional) (default to false)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectTags(
    acceptVersion,
    cursor,
    limit,
    sortBy,
    order,
    includeArchived,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **includeArchived** | [**boolean**] |  | (optional) defaults to false|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListProjectTags200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectTotalsReport**
> ListProjectTotalsReport200Response listProjectTotalsReport()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let includeArchived: boolean; // (default to false)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 10)

const { status, data } = await apiInstance.listProjectTotalsReport(
    includeArchived,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **includeArchived** | [**boolean**] |  | defaults to false|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 10|


### Return type

**ListProjectTotalsReport200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectWorkstreams**
> ListProjectWorkstreams200Response listProjectWorkstreams()

List which workstreams are on which projects, across all projects or only those in `projectId`. Each row is a project and workstream id; read the workstream itself with its id.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let includeArchived: boolean; //Set to false to leave out workstreams of archived projects. (default to true)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let projectId: Array<number>; //Only rows for these projects. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listProjectWorkstreams(
    includeArchived,
    acceptVersion,
    cursor,
    limit,
    projectId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **includeArchived** | [**boolean**] | Set to false to leave out workstreams of archived projects. | defaults to true|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **projectId** | **Array&lt;number&gt;** | Only rows for these projects. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListProjectWorkstreams200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjectWorkstreamsForProject**
> ListProjectWorkstreamsForProject200Response listProjectWorkstreamsForProject()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let includeArchived: boolean; // (default to true)
let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listProjectWorkstreamsForProject(
    includeArchived,
    projectId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **includeArchived** | [**boolean**] |  | defaults to true|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListProjectWorkstreamsForProject200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listProjects**
> ListProjects200Response listProjects()

List projects, optionally only those of the clients in `clientId` or with the people in `personId` as members. Template projects are left out.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let includeArchived: boolean; // (default to true)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let includeTotal: boolean; //If true, the response includes `total`: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. (optional) (default to false)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id. Defaults to id, or to best match first when `query` is sent. (optional) (default to undefined)
let order: 'asc' | 'desc'; //Sort order: asc or desc. Ignored when `query` is sent without `sortBy`. (optional) (default to 'asc')
let query: string; //Find rows by a name as a person would type it, matched on project name. Tolerates typos, a different word order, missing accents and part of a name, but not nicknames (\"Bill\" for \"William\"). One literal term of 2 to 100 characters, with no wildcards or operators; very short terms match unreliably. Combines with every other filter. Results come back best match first, all in one response of up to `limit` rows with no `nextCursor`; send `sortBy` to order and page them like any other list. The response has no score: when more than one result is a plausible match, ask the user which they meant rather than picking one. (optional) (default to undefined)
let clientId: Array<number>; //Only rows for these clients. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let personId: Array<number>; //Only projects that have these people or placeholders as members. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)
let externalId: string; //External ID value (optional) (default to undefined)
let name: string; //Case-insensitive substring match on project name (e.g. `Acme`). (optional) (default to undefined)

const { status, data } = await apiInstance.listProjects(
    includeArchived,
    acceptVersion,
    cursor,
    limit,
    includeTotal,
    sortBy,
    order,
    query,
    clientId,
    personId,
    modifiedAfter,
    externalId,
    name
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **includeArchived** | [**boolean**] |  | defaults to true|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **includeTotal** | [**boolean**] | If true, the response includes &#x60;total&#x60;: how many results match the filters across all pages, counted up to 10000. Costs an extra query, so only ask for it when you need it. | (optional) defaults to false|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id. Defaults to id, or to best match first when &#x60;query&#x60; is sent. | (optional) defaults to undefined|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc. Ignored when &#x60;query&#x60; is sent without &#x60;sortBy&#x60;. | (optional) defaults to 'asc'|
| **query** | [**string**] | Find rows by a name as a person would type it, matched on project name. Tolerates typos, a different word order, missing accents and part of a name, but not nicknames (\&quot;Bill\&quot; for \&quot;William\&quot;). One literal term of 2 to 100 characters, with no wildcards or operators; very short terms match unreliably. Combines with every other filter. Results come back best match first, all in one response of up to &#x60;limit&#x60; rows with no &#x60;nextCursor&#x60;; send &#x60;sortBy&#x60; to order and page them like any other list. The response has no score: when more than one result is a plausible match, ask the user which they meant rather than picking one. | (optional) defaults to undefined|
| **clientId** | **Array&lt;number&gt;** | Only rows for these clients. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **personId** | **Array&lt;number&gt;** | Only projects that have these people or placeholders as members. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|
| **externalId** | [**string**] | External ID value | (optional) defaults to undefined|
| **name** | [**string**] | Case-insensitive substring match on project name (e.g. &#x60;Acme&#x60;). | (optional) defaults to undefined|


### Return type

**ListProjects200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listRateCards**
> ListRateCards200Response listRateCards()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listRateCards(
    acceptVersion,
    cursor,
    limit,
    sortBy,
    order,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListRateCards200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listRoles**
> ListRoles200Response listRoles()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let name: string; //If provided, will only return roles with a name that is a substring of this value (case-insensitive). (optional) (default to undefined)
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listRoles(
    acceptVersion,
    name,
    cursor,
    limit,
    sortBy,
    order,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **name** | [**string**] | If provided, will only return roles with a name that is a substring of this value (case-insensitive). | (optional) defaults to undefined|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListRoles200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listRosteredTimeOffs**
> ListPersonLeave200Response listRosteredTimeOffs()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let sortBy: 'id' | 'createdAt' | 'updatedAt'; // (default to 'id')
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let order: SortOrder; // (optional) (default to undefined)
let personId: number; // (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listRosteredTimeOffs(
    sortBy,
    acceptVersion,
    cursor,
    limit,
    order,
    personId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sortBy** | [**&#39;id&#39; | &#39;createdAt&#39; | &#39;updatedAt&#39;**]**Array<&#39;id&#39; &#124; &#39;createdAt&#39; &#124; &#39;updatedAt&#39;>** |  | defaults to 'id'|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **order** | **SortOrder** |  | (optional) defaults to undefined|
| **personId** | [**number**] |  | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListPersonLeave200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listSelectCustomFields**
> ListSelectCustomFields200Response listSelectCustomFields()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let model: 'PERSON' | 'PROJECT'; //The field type of the custom field (optional) (default to undefined)

const { status, data } = await apiInstance.listSelectCustomFields(
    acceptVersion,
    cursor,
    limit,
    model
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **model** | [**&#39;PERSON&#39; | &#39;PROJECT&#39;**]**Array<&#39;PERSON&#39; &#124; &#39;PROJECT&#39;>** | The field type of the custom field | (optional) defaults to undefined|


### Return type

**ListSelectCustomFields200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listSkillPeople**
> ListProjectPeople200Response listSkillPeople()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listSkillPeople(
    skillId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListProjectPeople200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listSkills**
> ListSkills200Response listSkills()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let sortBy: 'id' | 'createdAt' | 'updatedAt'; // (default to 'id')
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let order: SortOrder; // (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listSkills(
    sortBy,
    acceptVersion,
    cursor,
    limit,
    order,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sortBy** | [**&#39;id&#39; | &#39;createdAt&#39; | &#39;updatedAt&#39;**]**Array<&#39;id&#39; &#124; &#39;createdAt&#39; &#124; &#39;updatedAt&#39;>** |  | defaults to 'id'|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **order** | **SortOrder** |  | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListSkills200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listTeamPeople**
> ListProjectPeople200Response listTeamPeople()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let teamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listTeamPeople(
    teamId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **teamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListProjectPeople200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listTeams**
> ListTeams200Response listTeams()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')

const { status, data } = await apiInstance.listTeams(
    acceptVersion,
    cursor,
    limit,
    modifiedAfter,
    sortBy,
    order
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|


### Return type

**ListTeams200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listTextCustomFields**
> ListTextCustomFields200Response listTextCustomFields()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let model: 'PERSON' | 'PROJECT'; //The field type of the custom field (optional) (default to undefined)

const { status, data } = await apiInstance.listTextCustomFields(
    acceptVersion,
    cursor,
    limit,
    model
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **model** | [**&#39;PERSON&#39; | &#39;PROJECT&#39;**]**Array<&#39;PERSON&#39; &#124; &#39;PROJECT&#39;>** | The field type of the custom field | (optional) defaults to undefined|


### Return type

**ListTextCustomFields200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listUserViews**
> ListUserViews200Response listUserViews()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let userId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)

const { status, data } = await apiInstance.listUserViews(
    userId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|


### Return type

**ListUserViews200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listUsers**
> ListUsers200Response listUsers()

See `POST /invitations` for creating users. `order` is ignored: users are always listed by id, ascending.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)
let order: 'asc' | 'desc'; //Ignored. Accepted for compatibility: users are always listed by id, ascending. (optional) (default to undefined)

const { status, data } = await apiInstance.listUsers(
    acceptVersion,
    cursor,
    limit,
    modifiedAfter,
    order
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Ignored. Accepted for compatibility: users are always listed by id, ascending. | (optional) defaults to undefined|


### Return type

**ListUsers200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listViews**
> ListUserViews200Response listViews()

List the account\'s views, or only the views allocated to the users in `userId`. `userId` needs Allocated Views to be enabled for the account.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let userId: Array<number>; //Only views allocated to these users. Repeat the parameter to match any of several ids. (optional) (default to undefined)
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listViews(
    acceptVersion,
    cursor,
    limit,
    userId,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **userId** | **Array&lt;number&gt;** | Only views allocated to these users. Repeat the parameter to match any of several ids. | (optional) defaults to undefined|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListUserViews200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **listWorkstreams**
> ListWorkstreams200Response listWorkstreams()


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ModifiedAfter
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 50)
let sortBy: 'createdAt' | 'updatedAt' | 'id'; //Field to sort by: createdAt or updatedAt or id (optional) (default to 'id')
let order: 'asc' | 'desc'; //Sort order: asc or desc (optional) (default to 'asc')
let modifiedAfter: ModifiedAfter; // (optional) (default to undefined)

const { status, data } = await apiInstance.listWorkstreams(
    acceptVersion,
    cursor,
    limit,
    sortBy,
    order,
    modifiedAfter
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 50|
| **sortBy** | [**&#39;createdAt&#39; | &#39;updatedAt&#39; | &#39;id&#39;**]**Array<&#39;createdAt&#39; &#124; &#39;updatedAt&#39; &#124; &#39;id&#39;>** | Field to sort by: createdAt or updatedAt or id | (optional) defaults to 'id'|
| **order** | [**&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>** | Sort order: asc or desc | (optional) defaults to 'asc'|
| **modifiedAfter** | **ModifiedAfter** |  | (optional) defaults to undefined|


### Return type

**ListWorkstreams200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removePersonFromTeam**
> removePersonFromTeam()

This endpoint is deprecated. You may remove the person from a team using the `PATCH /people/:personId/` endpoint.

### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let teamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let cursor: string; //Cursor for paginated requests (optional) (default to undefined)
let limit: number; //The number of results per page (optional) (default to 20)

const { status, data } = await apiInstance.removePersonFromTeam(
    personId,
    teamId,
    acceptVersion,
    cursor,
    limit
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **teamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|
| **cursor** | [**string**] | Cursor for paginated requests | (optional) defaults to undefined|
| **limit** | [**number**] | The number of results per page | (optional) defaults to 20|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**202** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removePersonSkill**
> removePersonSkill()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.removePersonSkill(
    personId,
    skillId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **personId** | [**number**] |  | defaults to undefined|
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removePlaceholderFromTeam**
> removePlaceholderFromTeam()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let placeholderId: number; // (default to undefined)
let teamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.removePlaceholderFromTeam(
    placeholderId,
    teamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **placeholderId** | [**number**] |  | defaults to undefined|
| **teamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**202** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removePlaceholderSkill**
> removePlaceholderSkill()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let placeholderId: number; // (default to undefined)
let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.removePlaceholderSkill(
    placeholderId,
    skillId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **placeholderId** | [**number**] |  | defaults to undefined|
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removeProjectTagFromProject**
> removeProjectTagFromProject()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectTagId: number; // (default to undefined)
let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.removeProjectTagFromProject(
    projectTagId,
    projectId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectTagId** | [**number**] |  | defaults to undefined|
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removeViewFromUser**
> removeViewFromUser()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let userId: number; // (default to undefined)
let viewId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.removeViewFromUser(
    userId,
    viewId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**number**] |  | defaults to undefined|
| **viewId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removeWorkstreamFromProject**
> ProjectWorkstream removeWorkstreamFromProject()


### Example

```typescript
import {
    DefaultApi,
    Configuration
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let workstreamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')

const { status, data } = await apiInstance.removeWorkstreamFromProject(
    projectId,
    workstreamId,
    acceptVersion
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**number**] |  | defaults to undefined|
| **workstreamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectWorkstream**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rescheduleProjectPhase**
> PhaseRescheduleResult rescheduleProjectPhase(rescheduleProjectPhaseRequest)

Moves a phase to a new start date and moves its assignments by the same number of weekdays, keeping each assignment\'s own weekday length. Assignments marked as non-working days stay where they are, and actuals are never moved. The whole move is applied in one transaction, so either every date changes or none does. To change a phase\'s dates without touching its assignments, use `PATCH /projects/{projectId}/phases/{phaseId}` instead. This endpoint is in limited release and returns 403 for accounts without access. Please contact help@runn.io if you\'d like to use it.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    RescheduleProjectPhaseRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let phaseId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let rescheduleProjectPhaseRequest: RescheduleProjectPhaseRequest; //

const { status, data } = await apiInstance.rescheduleProjectPhase(
    projectId,
    phaseId,
    acceptVersion,
    rescheduleProjectPhaseRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **rescheduleProjectPhaseRequest** | **RescheduleProjectPhaseRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **phaseId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PhaseRescheduleResult**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | The phase at its new dates, plus how many of its assignments moved with it. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateActualTimeEntry**
> Actual updateActualTimeEntry(actualTimeEntry)

Adds minutes to an existing actual. If no actual matches the date, project, person, role, and workstream, a new one is created. To overwrite the existing minutes instead of adding to them, use [Create or overwrite an actual](https://developer.runn.io/reference/post_actuals). When phase rescheduling is on for the account, a person can have an actual on each phase of a project on the same day, so actuals are also matched on `phaseId`. Include `phaseId`, or `null` for no phase, so the minutes go to that phase\'s actual. Sending the same day again with a different `phaseId` writes to that phase\'s actual instead of moving the minutes. [Learn more](https://developer.runn.io/docs/actuals-notes).

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ActualTimeEntry
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let actualTimeEntry: ActualTimeEntry; //

const { status, data } = await apiInstance.updateActualTimeEntry(
    acceptVersion,
    actualTimeEntry
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **actualTimeEntry** | **ActualTimeEntry**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Actual**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateCheckboxCustomField**
> CustomFieldCheckbox updateCheckboxCustomField(updateCheckboxCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateCheckboxCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let checkboxFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateCheckboxCustomFieldRequest: UpdateCheckboxCustomFieldRequest; //

const { status, data } = await apiInstance.updateCheckboxCustomField(
    checkboxFieldId,
    acceptVersion,
    updateCheckboxCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateCheckboxCustomFieldRequest** | **UpdateCheckboxCustomFieldRequest**|  | |
| **checkboxFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldCheckbox**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateClient**
> Client updateClient(updateClientRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateClientRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let clientId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateClientRequest: UpdateClientRequest; //

const { status, data } = await apiInstance.updateClient(
    clientId,
    acceptVersion,
    updateClientRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateClientRequest** | **UpdateClientRequest**|  | |
| **clientId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Client**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateContract**
> Contract updateContract(updateContractRequest)

Update a contract

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateContractRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let contractId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateContractRequest: UpdateContractRequest; //

const { status, data } = await apiInstance.updateContract(
    contractId,
    acceptVersion,
    updateContractRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateContractRequest** | **UpdateContractRequest**|  | |
| **contractId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Contract**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateDateCustomField**
> CustomFieldDate updateDateCustomField(updateDateCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateDateCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let dateFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateDateCustomFieldRequest: UpdateDateCustomFieldRequest; //

const { status, data } = await apiInstance.updateDateCustomField(
    dateFieldId,
    acceptVersion,
    updateDateCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateDateCustomFieldRequest** | **UpdateDateCustomFieldRequest**|  | |
| **dateFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldDate**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePeopleSkill**
> PersonCompetency updatePeopleSkill(updatePeopleSkillRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePeopleSkillRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePeopleSkillRequest: UpdatePeopleSkillRequest; //

const { status, data } = await apiInstance.updatePeopleSkill(
    acceptVersion,
    updatePeopleSkillRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePeopleSkillRequest** | **UpdatePeopleSkillRequest**|  | |
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PersonCompetency**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePeopleTag**
> CreatePeopleTag201Response updatePeopleTag(updatePeopleTagRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePeopleTagRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let peopleTagId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePeopleTagRequest: UpdatePeopleTagRequest; //

const { status, data } = await apiInstance.updatePeopleTag(
    peopleTagId,
    acceptVersion,
    updatePeopleTagRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePeopleTagRequest** | **UpdatePeopleTagRequest**|  | |
| **peopleTagId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CreatePeopleTag201Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePerson**
> Person updatePerson(updatePersonRequest)

To add a new role or job title to a person, see POST /people/{personId}/contracts. Archiving a person (isArchived: true) fails while they have ongoing or future contracts. Add an end date to each ongoing contract via PATCH /people/{personId}/contracts/{contractId}, and delete any contract that starts in the future via DELETE /people/{personId}/contracts/{contractId}, before archiving. Setting holidaysGroupId moves the person to that holidays group, and null removes them from their group; either way the person\'s holiday time offs from today onwards are replaced to match, single-day leave on a new holiday date is removed, work scheduled on a date that stops being a holiday becomes normal work (or is removed when other work in the same project, role and workstream already covers it, and also in the same phase when phase rescheduling is on for the account), and past time offs are kept.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonRequest: UpdatePersonRequest; //

const { status, data } = await apiInstance.updatePerson(
    personId,
    acceptVersion,
    updatePersonRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonRequest** | **UpdatePersonRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Person**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePersonCheckboxCustomField**
> UpdatePersonCheckboxCustomFieldRequest updatePersonCheckboxCustomField(updatePersonCheckboxCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonCheckboxCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonCheckboxCustomFieldRequest: UpdatePersonCheckboxCustomFieldRequest; //

const { status, data } = await apiInstance.updatePersonCheckboxCustomField(
    personId,
    acceptVersion,
    updatePersonCheckboxCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonCheckboxCustomFieldRequest** | **UpdatePersonCheckboxCustomFieldRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonCheckboxCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePersonContract**
> Contract updatePersonContract(updatePersonContractRequest)

Update one of a person\'s contracts. Adding an end date to an ongoing contract here lets the person be archived (see PATCH /people/{personId}).

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonContractRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let contractId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonContractRequest: UpdatePersonContractRequest; //

const { status, data } = await apiInstance.updatePersonContract(
    personId,
    contractId,
    acceptVersion,
    updatePersonContractRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonContractRequest** | **UpdatePersonContractRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **contractId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Contract**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePersonDateCustomField**
> UpdatePersonDateCustomFieldRequest updatePersonDateCustomField(updatePersonDateCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonDateCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonDateCustomFieldRequest: UpdatePersonDateCustomFieldRequest; //

const { status, data } = await apiInstance.updatePersonDateCustomField(
    personId,
    acceptVersion,
    updatePersonDateCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonDateCustomFieldRequest** | **UpdatePersonDateCustomFieldRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonDateCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePersonSelectCustomField**
> UpdatePersonSelectCustomFieldRequest updatePersonSelectCustomField(updatePersonSelectCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonSelectCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonSelectCustomFieldRequest: UpdatePersonSelectCustomFieldRequest; //

const { status, data } = await apiInstance.updatePersonSelectCustomField(
    personId,
    acceptVersion,
    updatePersonSelectCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonSelectCustomFieldRequest** | **UpdatePersonSelectCustomFieldRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonSelectCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePersonSkill**
> Competency updatePersonSkill(updatePersonSkillRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonSkillRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonSkillRequest: UpdatePersonSkillRequest; //

const { status, data } = await apiInstance.updatePersonSkill(
    personId,
    skillId,
    acceptVersion,
    updatePersonSkillRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonSkillRequest** | **UpdatePersonSkillRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Competency**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updatePersonTextCustomField**
> UpdatePersonTextCustomFieldRequest updatePersonTextCustomField(updatePersonTextCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonTextCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let personId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonTextCustomFieldRequest: UpdatePersonTextCustomFieldRequest; //

const { status, data } = await apiInstance.updatePersonTextCustomField(
    personId,
    acceptVersion,
    updatePersonTextCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonTextCustomFieldRequest** | **UpdatePersonTextCustomFieldRequest**|  | |
| **personId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonTextCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProject**
> Project updateProject(updateProjectRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectRequest: UpdateProjectRequest; //

const { status, data } = await apiInstance.updateProject(
    projectId,
    acceptVersion,
    updateProjectRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectRequest** | **UpdateProjectRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Project**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectBudgetRole**
> ProjectBudgetRole updateProjectBudgetRole(updateProjectBudgetRoleRequest)

Update a project budget role for a project. You cannot update a              project budget role using estimated budget if a project rate does              not exist for the role because the project rate is used to set              the estimatedMinutes.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectBudgetRoleRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let roleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectBudgetRoleRequest: UpdateProjectBudgetRoleRequest; //

const { status, data } = await apiInstance.updateProjectBudgetRole(
    projectId,
    roleId,
    acceptVersion,
    updateProjectBudgetRoleRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectBudgetRoleRequest** | **UpdateProjectBudgetRoleRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **roleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectBudgetRole**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Project budget role |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectCheckboxCustomField**
> UpdatePersonCheckboxCustomFieldRequest updateProjectCheckboxCustomField(updatePersonCheckboxCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonCheckboxCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonCheckboxCustomFieldRequest: UpdatePersonCheckboxCustomFieldRequest; //

const { status, data } = await apiInstance.updateProjectCheckboxCustomField(
    projectId,
    acceptVersion,
    updatePersonCheckboxCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonCheckboxCustomFieldRequest** | **UpdatePersonCheckboxCustomFieldRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonCheckboxCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectDateCustomField**
> UpdatePersonDateCustomFieldRequest updateProjectDateCustomField(updatePersonDateCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonDateCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonDateCustomFieldRequest: UpdatePersonDateCustomFieldRequest; //

const { status, data } = await apiInstance.updateProjectDateCustomField(
    projectId,
    acceptVersion,
    updatePersonDateCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonDateCustomFieldRequest** | **UpdatePersonDateCustomFieldRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonDateCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectMilestone**
> Milestone updateProjectMilestone(updateProjectMilestoneRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectMilestoneRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let milestoneId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectMilestoneRequest: UpdateProjectMilestoneRequest; //

const { status, data } = await apiInstance.updateProjectMilestone(
    projectId,
    milestoneId,
    acceptVersion,
    updateProjectMilestoneRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectMilestoneRequest** | **UpdateProjectMilestoneRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **milestoneId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Milestone**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectOtherExpense**
> ProjectOtherExpense updateProjectOtherExpense(projectOtherExpense1)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    ProjectOtherExpense1
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; //Unique identifier for the project the expense is for. (default to undefined)
let otherExpenseId: number; //Unique identifier for the other expense to update. (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let projectOtherExpense1: ProjectOtherExpense1; //A non-labour expense for a project.

const { status, data } = await apiInstance.updateProjectOtherExpense(
    projectId,
    otherExpenseId,
    acceptVersion,
    projectOtherExpense1
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectOtherExpense1** | **ProjectOtherExpense1**| A non-labour expense for a project. | |
| **projectId** | [**number**] | Unique identifier for the project the expense is for. | defaults to undefined|
| **otherExpenseId** | [**number**] | Unique identifier for the other expense to update. | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectOtherExpense**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | A non-labour expense for a project. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectPersonRequest**
> UpdateProjectPersonRequest200Response updateProjectPersonRequest(updateProjectPersonRequestRequest)

Person requests are used to request a placeholder role be filled with another person in the account or to request a new person be hired. This endpoint can be used to update the status of a request to \'REQUESTED\' or \'NEED_TO_HIRE\', respectively.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectPersonRequestRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let personRequestId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectPersonRequestRequest: UpdateProjectPersonRequestRequest; //

const { status, data } = await apiInstance.updateProjectPersonRequest(
    projectId,
    personRequestId,
    acceptVersion,
    updateProjectPersonRequestRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectPersonRequestRequest** | **UpdateProjectPersonRequestRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **personRequestId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdateProjectPersonRequest200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectPhase**
> ProjectPhase updateProjectPhase(updateProjectPhaseRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectPhaseRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let phaseId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectPhaseRequest: UpdateProjectPhaseRequest; //

const { status, data } = await apiInstance.updateProjectPhase(
    projectId,
    phaseId,
    acceptVersion,
    updateProjectPhaseRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectPhaseRequest** | **UpdateProjectPhaseRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **phaseId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectPhase**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Project phases divide your project into smaller sections so you can group similar tasks and assignments together. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectPhaseBudgetRole**
> PhaseBudgetRole updateProjectPhaseBudgetRole(updateProjectPhaseBudgetRoleRequest)

Change the minutes, or the amount, budgeted for a role on a phase. To remove the budget, delete the phase budget role. Stored whatever the budget method; counts toward the project\'s budget only for \'PHASE_AND_ROLE\'. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectPhaseBudgetRoleRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let phaseBudgetRoleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectPhaseBudgetRoleRequest: UpdateProjectPhaseBudgetRoleRequest; //

const { status, data } = await apiInstance.updateProjectPhaseBudgetRole(
    projectId,
    phaseBudgetRoleId,
    acceptVersion,
    updateProjectPhaseBudgetRoleRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectPhaseBudgetRoleRequest** | **UpdateProjectPhaseBudgetRoleRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **phaseBudgetRoleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**PhaseBudgetRole**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | The budget for a role on a project phase, or on the project\&#39;s \&#39;No Phase\&#39; budget. Rows can exist whatever the project\&#39;s budget method, as in the app, but only count toward the project\&#39;s budget when its budget method is \&#39;PHASE_AND_ROLE\&#39;. For \&#39;ROLE\&#39; and \&#39;PHASE\&#39; projects estimatedBudget is what the row would be worth, and the phase &#x60;budget&#x60; ignores it; switching the project to \&#39;PHASE_AND_ROLE\&#39; brings the rows back into its budget. |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectRoleRate**
> ProjectRate updateProjectRoleRate(updateProjectRoleRateRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectRoleRateRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let projectRateId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectRoleRateRequest: UpdateProjectRoleRateRequest; //

const { status, data } = await apiInstance.updateProjectRoleRate(
    projectId,
    projectRateId,
    acceptVersion,
    updateProjectRoleRateRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectRoleRateRequest** | **UpdateProjectRoleRateRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **projectRateId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectRate**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectSelectCustomField**
> UpdatePersonSelectCustomFieldRequest updateProjectSelectCustomField(updatePersonSelectCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonSelectCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonSelectCustomFieldRequest: UpdatePersonSelectCustomFieldRequest; //

const { status, data } = await apiInstance.updateProjectSelectCustomField(
    projectId,
    acceptVersion,
    updatePersonSelectCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonSelectCustomFieldRequest** | **UpdatePersonSelectCustomFieldRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonSelectCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectTag**
> ProjectTag updateProjectTag(updatePeopleTagRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePeopleTagRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectTagId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePeopleTagRequest: UpdatePeopleTagRequest; //

const { status, data } = await apiInstance.updateProjectTag(
    projectTagId,
    acceptVersion,
    updatePeopleTagRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePeopleTagRequest** | **UpdatePeopleTagRequest**|  | |
| **projectTagId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**ProjectTag**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectTextCustomField**
> UpdatePersonTextCustomFieldRequest updateProjectTextCustomField(updatePersonTextCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdatePersonTextCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updatePersonTextCustomFieldRequest: UpdatePersonTextCustomFieldRequest; //

const { status, data } = await apiInstance.updateProjectTextCustomField(
    projectId,
    acceptVersion,
    updatePersonTextCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updatePersonTextCustomFieldRequest** | **UpdatePersonTextCustomFieldRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdatePersonTextCustomFieldRequest**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateProjectTimesheetLock**
> GetProjectTimesheetLock200Response updateProjectTimesheetLock(updateProjectTimesheetLockRequest)

This feature currently in beta and only available to selected customers.This will return an error and message if all timesheets haven\'t been filled out to selected date.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateProjectTimesheetLockRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateProjectTimesheetLockRequest: UpdateProjectTimesheetLockRequest; //

const { status, data } = await apiInstance.updateProjectTimesheetLock(
    projectId,
    acceptVersion,
    updateProjectTimesheetLockRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateProjectTimesheetLockRequest** | **UpdateProjectTimesheetLockRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**GetProjectTimesheetLock200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateRateCard**
> RateCard updateRateCard(updateRateCardRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateRateCardRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let rateCardId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateRateCardRequest: UpdateRateCardRequest; //

const { status, data } = await apiInstance.updateRateCard(
    rateCardId,
    acceptVersion,
    updateRateCardRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateRateCardRequest** | **UpdateRateCardRequest**|  | |
| **rateCardId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**RateCard**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateRole**
> Role updateRole(updateRoleRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateRoleRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let roleId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateRoleRequest: UpdateRoleRequest; //

const { status, data } = await apiInstance.updateRole(
    roleId,
    acceptVersion,
    updateRoleRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateRoleRequest** | **UpdateRoleRequest**|  | |
| **roleId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Role**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateSelectCustomField**
> CustomFieldSelect updateSelectCustomField(updateCheckboxCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateCheckboxCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let selectFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateCheckboxCustomFieldRequest: UpdateCheckboxCustomFieldRequest; //

const { status, data } = await apiInstance.updateSelectCustomField(
    selectFieldId,
    acceptVersion,
    updateCheckboxCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateCheckboxCustomFieldRequest** | **UpdateCheckboxCustomFieldRequest**|  | |
| **selectFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldSelect**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateSelectCustomFieldOption**
> UpdateSelectCustomFieldOption200Response updateSelectCustomFieldOption(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let selectFieldId: number; // (default to undefined)
let selectOptionId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.updateSelectCustomFieldOption(
    selectFieldId,
    selectOptionId,
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **selectFieldId** | [**number**] |  | defaults to undefined|
| **selectOptionId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**UpdateSelectCustomFieldOption200Response**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateSkill**
> Skill updateSkill(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let skillId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.updateSkill(
    skillId,
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **skillId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Skill**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateTeam**
> Team updateTeam(updateSelectCustomFieldOptionRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateSelectCustomFieldOptionRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let teamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateSelectCustomFieldOptionRequest: UpdateSelectCustomFieldOptionRequest; //

const { status, data } = await apiInstance.updateTeam(
    teamId,
    acceptVersion,
    updateSelectCustomFieldOptionRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateSelectCustomFieldOptionRequest** | **UpdateSelectCustomFieldOptionRequest**|  | |
| **teamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Team**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateTextCustomField**
> CustomFieldText updateTextCustomField(updateCheckboxCustomFieldRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateCheckboxCustomFieldRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let textFieldId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateCheckboxCustomFieldRequest: UpdateCheckboxCustomFieldRequest; //

const { status, data } = await apiInstance.updateTextCustomField(
    textFieldId,
    acceptVersion,
    updateCheckboxCustomFieldRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateCheckboxCustomFieldRequest** | **UpdateCheckboxCustomFieldRequest**|  | |
| **textFieldId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**CustomFieldText**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateUser**
> User updateUser(updateUserRequest)

Currently supports updating people team access for restricted people managers.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateUserRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let userId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateUserRequest: UpdateUserRequest; //

const { status, data } = await apiInstance.updateUser(
    userId,
    acceptVersion,
    updateUserRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateUserRequest** | **UpdateUserRequest**|  | |
| **userId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**User**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateWorkstream**
> Workstream updateWorkstream(updateWorkstreamRequest)


### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpdateWorkstreamRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let workstreamId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let updateWorkstreamRequest: UpdateWorkstreamRequest; //

const { status, data } = await apiInstance.updateWorkstream(
    workstreamId,
    acceptVersion,
    updateWorkstreamRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **updateWorkstreamRequest** | **UpdateWorkstreamRequest**|  | |
| **workstreamId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Workstream**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upsertProjectPhaseBudgetRolesBulk**
> Array<PhaseBudgetRole> upsertProjectPhaseBudgetRolesBulk(upsertProjectPhaseBudgetRolesBulkRequest)

Budget minutes, or amounts, for several roles on phases of a project in one call: a phase and role with no budget yet gets one, and an existing one is updated. All or nothing: if any value is invalid, nothing is saved and a 400 lists every invalid value by its index in `values`, as the other bulk endpoints do. A body that doesn\'t match the schema (a missing field, a wrong type or a null) is refused before the values are checked, with those problems only. A phase and role may appear once per call. Returns the phase budget roles in the order of `values`. A role not yet on the project is added to it. Stored whatever the budget method; counts toward the project\'s budget only for \'PHASE_AND_ROLE\'. Needs the account\'s plan to include Phase Financials, else 403.

### Example

```typescript
import {
    DefaultApi,
    Configuration,
    UpsertProjectPhaseBudgetRolesBulkRequest
} from 'runn-typescript-sdk';

const configuration = new Configuration();
const apiInstance = new DefaultApi(configuration);

let projectId: number; // (default to undefined)
let acceptVersion: '1.0.0'; // (default to '1.0.0')
let upsertProjectPhaseBudgetRolesBulkRequest: UpsertProjectPhaseBudgetRolesBulkRequest; //

const { status, data } = await apiInstance.upsertProjectPhaseBudgetRolesBulk(
    projectId,
    acceptVersion,
    upsertProjectPhaseBudgetRolesBulkRequest
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **upsertProjectPhaseBudgetRolesBulkRequest** | **UpsertProjectPhaseBudgetRolesBulkRequest**|  | |
| **projectId** | [**number**] |  | defaults to undefined|
| **acceptVersion** | [**&#39;1.0.0&#39;**]**Array<&#39;1.0.0&#39;>** |  | defaults to '1.0.0'|


### Return type

**Array<PhaseBudgetRole>**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Default Response |  -  |
|**400** | Default Response |  -  |
|**401** | Default Response |  -  |
|**404** | Default Response |  -  |
|**409** | Default Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

