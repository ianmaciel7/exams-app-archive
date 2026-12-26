# ClickUp and Linear: complete declared connector inventory and documentary visual evidence

Date: 2026-12-26. Follow-up to the [initial MCP/skills reference](clickup-linear-mcp-skills-2026-12-26.md), issue #189. [Structured data](clickup-linear-catalog-visuals-2026-12-26.json) includes **83 ClickUp tools, 190 Linear tools, 62 ClickUp operator pairs, 19 suboperators, 18 official visual links** (9 per product, including one illustration). Tool names are connector-specific, not unique product features; operator pairs overlap dedicated tools. No claim of complete product-feature parity.

M = observed authenticated connector discovery or static image pixels as marked. D = vendor documentation. U = runtime, mutation, rights or target correspondence not verified. Public figures and names only; no task contents, account identifiers, secrets, screenshot bytes or sample identities are stored. Documentation and static imagery do not constitute live UI tests. All 18 referenced assets were visually inspected: web image retrieval and separate cloud-browser recovery; no interaction with the user's browser/accounts.

## Complete declared connector names

### ClickUp

Prefix: `clickup_` (platform names may be wrapped again). Individual operations are catalogued, not verified for mutation or account authorization.

- **Tasks/work relations/attachments (19):** `add_tag_to_task`, `add_task_dependency`, `add_task_link`, `add_task_to_list`, `attach_task_file`, `create_space_tag`, `create_task`, `delete_task`, `download_task_attachment`, `filter_tasks`, `get_task`, `merge_tasks`, `move_task`, `remove_tag_from_task`, `remove_task_dependency`, `remove_task_from_list`, `remove_task_link`, `request_attachment_upload`, `update_task`.
- **Time/status tracking (7):** `add_time_entry`, `get_bulk_tasks_time_in_status`, `get_current_time_entry`, `get_task_time_in_status`, `get_time_entries`, `start_time_tracking`, `stop_time_tracking`.
- **AI Brain/uploads (8):** `ask_brain`, `cancel_brain_upload`, `complete_brain_upload`, `get_brain_controls`, `get_brain_response`, `get_brain_upload`, `get_brain_upload_part`, `prepare_brain_upload`.
- **Chat/comments/reactions (14):** `create_comment`, `create_task_comment`, `delete_chat_message`, `delete_comment`, `get_chat_channel_messages`, `get_chat_channels`, `get_chat_message`, `get_chat_message_replies`, `get_task_comments`, `get_threaded_comments`, `react_to_chat_message`, `send_chat_message`, `update_chat_message`, `update_comment`.
- **Documents/pages & attachments (7):** `create_document`, `create_document_page`, `download_document_page_attachment`, `get_document_pages`, `list_document_page_attachments`, `list_document_pages`, `update_document_page`.
- **Hierarchy & members (13):** `create_folder`, `create_list`, `create_list_in_folder`, `find_member_by_name`, `get_folder`, `get_list`, `get_space`, `get_user`, `get_workspace_hierarchy`, `get_workspace_members`, `resolve_assignees`, `update_folder`, `update_list`.
- **Personal priorities/reminders (5):** `create_reminder`, `get_personal_priorities`, `search_reminders`, `update_personal_priorities`, `update_reminder`.
- **Skills (5):** `create_skill`, `delete_skill`, `get_skill`, `search_skills`, `update_skill`.
- **Schema/operator/search (4):** `execute_operator`, `get_operators`, `get_schema`, `search`.
- **Other (1):** `get_custom_fields`.

### Linear

Prefix: `linear_` (platform names may be wrapped again). Individual operations are catalogued, not verified for mutation or account authorization.

- **Teams & workspaces (18):** `addteammember`, `bulkaddteammember`, `createteam`, `createteamresource`, `createworkspaceresource`, `deleteteamresource`, `deleteworkspaceresource`, `getcurrentuser`, `listteammembers`, `listteamresources`, `listteams`, `listusers`, `listworkspaceresources`, `removeteammember`, `updateteam`, `updateteammemberrole`, `updateteamresource`, `updateworkspaceresource`.
- **Customer management (9):** `aggregatecustomerrequests`, `createcustomer`, `createcustomerrequest`, `deletecustomer`, `deletecustomerrequest`, `listcustomerrequests`, `listcustomers`, `updatecustomer`, `updatecustomerrequest`.
- **Initiatives (18):** `aggregateinitiatives`, `createinitiative`, `createinitiativeupdate`, `createinitiativeview`, `deleteinitiative`, `deleteinitiativeupdate`, `deleteinitiativeupdatedraft`, `deleteinitiativeview`, `listinitiativelabels`, `listinitiativesinview`, `listinitiativeupdates`, `listinitiativeviews`, `queryinitiativeactivity`, `restoreinitiative`, `updateinitiative`, `updateinitiativeupdate`, `updateinitiativeview`, `upsertinitiativeupdatedraft`.
- **Projects (32):** `aggregateprojects`, `createproject`, `createprojectlabel`, `createprojectmilestone`, `createprojectslackchannel`, `createprojecttemplate`, `createprojectupdate`, `createprojectview`, `deleteproject`, `deleteprojectlabel`, `deleteprojectmilestone`, `deleteprojectupdate`, `deleteprojectupdatedraft`, `deleteprojectview`, `getprojectupdatedraft`, `listprojectlabels`, `listprojects`, `listprojecttemplates`, `listprojectupdates`, `listprojectviews`, `mergeprojectlabels`, `queryprojectactivity`, `restoreproject`, `restoreprojectlabel`, `retireprojectlabel`, `updateproject`, `updateprojectlabel`, `updateprojectmilestone`, `updateprojecttemplate`, `updateprojectupdate`, `updateprojectview`, `upsertprojectupdatedraft`.
- **Issues, views & labels (22):** `bulkupdateissue`, `checktriageresponsibility`, `createissue`, `createissuelabel`, `createissuetemplate`, `createissueview`, `deleteissue`, `deleteissuelabel`, `deleteissueview`, `listissuelabels`, `listissues`, `listissuetemplates`, `listissueviews`, `mergeissuelabels`, `queryissueactivity`, `restoreissue`, `restoreissuelabel`, `retireissuelabel`, `updateissue`, `updateissuelabel`, `updateissuetemplate`, `updateissueview`.
- **Files/attachments/images (8):** `createattachmentfromupload`, `createfile`, `deleteattachment`, `extractimages`, `preparefileupload`, `readfile`, `updateattachment`, `viewimage`.
- **Automation & feature flags (11):** `createautomation`, `createfeatureflag`, `deleteautomation`, `editautomation`, `listautomationrepositories`, `listautomations`, `listfeatureflagrolloutstages`, `listfeatureflags`, `runautomation`, `updateautomation`, `updatefeatureflag`.
- **Doc & templates (12):** `createdocument`, `createdocumenttemplate`, `deletedocument`, `deletedocumenttemplate`, `listdocuments`, `listdocumenttemplates`, `pindocument`, `restoredocument`, `searchdocumentation`, `sharedocument`, `updatedocument`, `updatedocumenttemplate`.
- **Releases/pipelines (8):** `createrelease`, `createreleasenote`, `generatereleasenotecontent`, `listreleasenotes`, `listreleasepipelines`, `listreleases`, `updaterelease`, `updatereleasenote`.
- **Skills & schema retrieval (9):** `createuserskill`, `deleteuserskill`, `describeentitytypes`, `listeligibleteamsforskillsharing`, `listuserskills`, `readskillguide`, `retrieveentities`, `searchentities`, `updateuserskill`.
- **Comments (4):** `deletecomment`, `editcomment`, `postcomment`, `resolvecomment`.
- **PR review & coding sessions (22):** `deletepullrequestcomment`, `deletereviewcriterion`, `editpullrequestcomment`, `enablepullrequestautomerge`, `getpullrequestchecklogs`, `getpullrequestdiff`, `getpullrequestfile`, `getriskassessment`, `listcodingsessions`, `listpullrequests`, `managepullrequestautopilot`, `mergepullrequest`, `promptcodingsession`, `readcodingsessiontrace`, `rerunpullrequestreview`, `retrypullrequestcheck`, `savereviewcriterion`, `stopcodingsession`, `submitpullrequestreview`, `updatepullrequest`, `updatepullrequestreviewfinding`, `updateriskassessment`.
- **Search/fetch/feedback (3):** `fetch`, `search`, `submittoolfeedback`.
- **Cycles, reminders & notifications (5):** `listcycles`, `listinboxnotifications`, `setreminder`, `updatecycle`, `updateinboxnotification`.
- **Other (1):** `listreviewcriteria`.
- **Suggestions (8):** `suggestcustomerproperties`, `suggestcustomerrequestproperties`, `suggestdocumentproperties`, `suggesticonproperties`, `suggestinitiativeproperties`, `suggestissueproperties`, `suggestprojectproperties`, `suggestreleaseproperties`.

## Additional ClickUp unified API operations (M: discovery only)

`automation.create`, `automation.delete`, `automation.get`, `automation.list`, `automation.update`, `automation_resource.get`, `automation_resource.list`, `channel.create`, `channel.get`, `channel.list`, `channel.update`, `channel_follower.create`, `channel_follower.delete`, `channel_follower.list`, `cql.query`, `doc.archive`, `doc.unarchive`, `doc.update`, `field.create`, `field.list`, `field_option.update_many`, `folder.delete`, `folder.move`, `folder_status.list`, `form.create`, `form.get`, `form.list`, `form.update`, `list.delete`, `list.move`, `list.update`, `list_status.list`, `notification_bundle.list`, `notification_bundle.list_children`, `notification_bundle.update`, `page.archive`, `page.move`, `page.unarchive`, `read_state.get_many`, `read_state.update_many`, `reminder.delete`, `space.create`, `space.update`, `space_status.list`, `space_status.update_many`, `task.archive`, `task.create_many`, `task.get_many`, `task.unarchive`, `task.update_many`, `task_type.create`, `task_type.list`, `task_type.merge`, `task_type.update`, `time_entry.delete`, `time_entry.update`, `view.create`, `view.get`, `view.list`, `view.update`, `workspace_notification_settings.get`, `workspace_notification_settings.update`.

Suboperators: `field.create.create_app_object_field`, `field.create.create_app_object_property_field`, `field.create.create_automatic_progress_field`, `field.create.create_button_field`, `field.create.create_currency_field`, `field.create.create_dropdown_field`, `field.create.create_emoji_field`, `field.create.create_field`, `field.create.create_formula_field`, `field.create.create_labels_field`, `field.create.create_list_relationship_field`, `field.create.create_manual_progress_field`, `field.create.create_rollup_field`, `field.create.create_task_relationship_field`, `field.create.create_votes_field`, `notification_bundle.update.markNotificationBundleRead`, `notification_bundle.update.markNotificationBundleUnread`, `notification_bundle.update.snoozeNotificationBundle`, `notification_bundle.update.unsnoozeNotificationBundle`.

## Documentary visual references (M: static pixels, D: related help)

Static observations are kept separately from conceptual descriptions: their complete text is searchable in the explicit public FTS index, while general conceptual retrieval uses the image title and product rather than treating visual notes as semantic definitions. This prevents accidental cross-domain matches without dropping observations or source links.

| ID | Product | Reference image | Official source page | Observed static composition |
|---|---|---|---|---|
| cu-task-detail | ClickUp | [Task detail: introductory screenshot](https://help.clickup.com/hc/article_attachments/41413238301335) | [Help](https://help.clickup.com/hc/en-us/articles/10552031987735-Intro-to-tasks) | Two regions: context/title, two-column properties, blocking links, description and sections; right-hand activity timeline and composer. |
| cu-activity-rail | ClickUp | [Comments and activity icons](https://help.clickup.com/hc/article_attachments/45140702198167) | [Help](https://help.clickup.com/hc/en-us/articles/29723182607127-Task-activity-and-comments) | Contextual vertical icon rail, counters, selected Comments panel. Current documentation discusses separate panels; October 2026 merge note is ambiguous. |
| cu-filter-entry | ClickUp | [Filters below Views Bar](https://help.clickup.com/hc/article_attachments/16845092287383) | [Help](https://help.clickup.com/hc/en-us/articles/6308875427223-Use-filters-to-search-tasks) | List/Board tabs, group-by status, subtask toggle and labeled filter button. |
| cu-filter-builder | ClickUp | [And/Or filter switcher](https://help.clickup.com/hc/article_attachments/16845290908823) | [Help](https://help.clickup.com/hc/en-us/articles/6308875427223-Use-filters-to-search-tasks) | Field, operator and value selectors, AND/OR, add/delete, templates. |
| cu-skills-nav | ClickUp | [Skills button in home sidebar](https://help.clickup.com/hc/article_attachments/43344137710871) | [Help](https://help.clickup.com/hc/en-us/articles/41776679399447-Create-and-use-AI-Skills) | Skills distinct from Artifacts, inbox and replies have badges. |
| cu-skills-create | ClickUp | [Creating a skill](https://help.clickup.com/hc/article_attachments/42011119608855) | [Help](https://help.clickup.com/hc/en-us/articles/41776679399447-Create-and-use-AI-Skills) | Conversational creation presents a proposed reusable skill; review before use. |
| cu-skills-slash | ClickUp | [Using a skill slash command](https://help.clickup.com/hc/article_attachments/43344143766167) | [Help](https://help.clickup.com/hc/en-us/articles/41776679399447-Create-and-use-AI-Skills) | Popup distinguishes Sources and Skills; active query and skill entry. |
| cu-skills-drive | ClickUp | [Skills tabs in AI Drive](https://help.clickup.com/hc/article_attachments/45080225518103) | [Help](https://help.clickup.com/hc/en-us/articles/45020575265687-Use-AI-Drive) | Create/import, Installed/Mine/Templates, enabled/creator filters, search, list/grid. |
| cu-ai-drive | ClickUp | [AI Drive overview](https://help.clickup.com/hc/article_attachments/45020934310679) | [Help](https://help.clickup.com/hc/en-us/articles/45020575265687-Use-AI-Drive) | Central prompt with Skills selector, recent chats/tasks and grouped creation/organization/collaboration shortcuts. |
| li-advanced-filter | Linear | [Advanced filter example](https://webassets.linear.app/images/ornj730p/production/158daf78ba2d520b7152a70f6758f1b39582f037-976x636.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/filters) | Dark nested boolean groups; pills for field/operator/value, removal and scoped additions. |
| li-filter-active | Linear | [Filters applied to active issues](https://webassets.linear.app/images/ornj730p/production/26e1e266d76606fad8972baf4b57ed364aa2e4c1-2438x1126.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/filters) | Filter chips and removable predicates; grouped results show filtered/total counts, status icons/text and labels. |
| li-view-sidebar | Linear | [Issue view sidebar](https://webassets.linear.app/images/ornj730p/production/128bab75f8039c255acfb3ca833c057153ed2e1e-2160x1326.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/custom-views) | List/board, display, notifications and sidebar controls; overview/insights, view title/description, visibility and owner, counts by assignees/labels/projects. |
| li-board-illustration | Linear | [Board layout illustration](https://webassets.linear.app/images/ornj730p/production/04115ca5eb44c3c6fc38d9998e6a7af068cb8b61-3424x1920.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/board-layout) | Stylized generic board with list/board toggle and display control; not an actual runtime screenshot. |
| li-comment-activity | Linear | [Comments and reactions on an issue](https://webassets.linear.app/images/ornj730p/production/ec0d3a41ec497dbb27653e26110d8a3cac29b964-1203x796.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/comment-on-issues) | Issue header/title/description/reactions, add sub-issues, activity events, card comment and composer/attachment. |
| li-comment-thread | Linear | [Thread comment on an issue](https://webassets.linear.app/images/ornj730p/production/b22cee655d066d6090a4e6bf6c1617516fc607eb-1104x326.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/comment-on-issues) | Nested reply, reaction/reply/overflow controls, tooltip/keyboard hint and attached reply composer. |
| li-skills-menu | Linear | [Private skill reuse](https://webassets.linear.app/images/ornj730p/production/b5831a56a99dc4a2900cac94b3e8c96b676069b9-1174x1014.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/linear-agent) | Manage skills / Your skills menu associated with composer selector. |
| li-skills-draft | Linear | [Draft project update skill](https://webassets.linear.app/images/ornj730p/production/63b3ff36df33ee731bad0b8dc7bc183d1cec0652-1426x942.png?auto=format&dpr=2&q=95&w=1440) | [Help](https://linear.app/docs/linear-agent) | Editable instructions and staged Cancel/Create action; sample workflow includes review before publishing. |
| li-skills-context | Linear | [Skill selected in agent chat](https://webassets.linear.app/images/ornj730p/production/be942ac7b04dbbe2a45b02838852f495c237cd51-3600x1920.png?auto=format&dpr=2&q=95) | [Help](https://linear.app/changelog/2026-03-24-introducing-linear-agent) | Current issue context, skill chip, additional instructions, attach and send control. |

## Transferable proposals, not approved application requirements (U)

- Contextual object header/relations and details; one typed command registry for list/board. Preserve property visibility separate from filtering.
- Structured filter predicates and nested conditions with remove/add, scoped views and explicit permissions; preserve count, focus, URL/persistence policy and keyboard handling.
- Distinguish comments, activity and notifications. Reply, reaction, delivery and read state should be tested separately rather than inferred from icons.
- Skills registry distinct from artifact types and built-in guides: scope, description, version, staged edits, import, controlled sharing, contextual slash selector, additional instructions and clear authorization at invocation.
- ClickUp documents free MCP call limits (100 per user per rolling 24h, discovery excluded); Linear documents included MCP on Free (250 issues, two teams). Reconfirm current plan and paid automation/coding/AI before using; no paid calls made. Connector catalog is not vendor public remote surface or entitlement.

Open Artifacts exposes typed artifacts, generic document data, folders, comments/dialog, directed chat, attachments/import and display in its published tool contract; these forms are partial correspondences, **not proof of functional absence or parity**. Validate actual target and authenticated UI with synthetic fixtures before implementing or claiming fidelity. Historical Archive snapshots and actual Exams App are unchanged.

## Primary pages

- [MCP tools (ClickUp)](https://developer.clickup.com/docs/mcp-tools)
- [MCP connect and plan (ClickUp)](https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server)
- [Introduction to tasks (ClickUp)](https://help.clickup.com/hc/en-us/articles/10552031987735-Intro-to-tasks)
- [Task activity and comments (ClickUp)](https://help.clickup.com/hc/en-us/articles/29723182607127-Task-activity-and-comments)
- [Task filters (ClickUp)](https://help.clickup.com/hc/en-us/articles/6308875427223-Use-filters-to-search-tasks)
- [Create and use AI Skills (ClickUp)](https://help.clickup.com/hc/en-us/articles/41776679399447-Create-and-use-AI-Skills)
- [AI Drive (ClickUp)](https://help.clickup.com/hc/en-us/articles/45020575265687-Use-AI-Drive)
- [MCP server (Linear)](https://linear.app/docs/mcp)
- [Pricing (Linear)](https://linear.app/pricing)
- [Filters (Linear)](https://linear.app/docs/filters)
- [Custom Views (Linear)](https://linear.app/docs/custom-views)
- [Board layout (Linear)](https://linear.app/docs/board-layout)
- [Comments and reactions (Linear)](https://linear.app/docs/comment-on-issues)
- [Linear Agent (Linear)](https://linear.app/docs/linear-agent)
- [Introducing Linear Agent (Linear)](https://linear.app/changelog/2026-03-24-introducing-linear-agent)
- [Issues (Linear)](https://linear.app/docs/creating-issues)
- [Display options (Linear)](https://linear.app/docs/display-options)
- [Cloud coding agent (Linear)](https://linear.app/docs/linear-cloud-coding-agent)
