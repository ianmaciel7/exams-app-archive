# Figma MCP, tool by tool, against Open Artifact (2026-12-25)

Sources: the 60 tools the Figma connector exposed to an agent session on 2026-12-25 (first hand, tool list only; the
tools were not run for this note) and the code of Open Artifact `main` on the same day
(https://github.com/ianmaciel7/open-artifact). Figma documentation:
https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/

"Checked" means the Open Artifact code was read. "To check" means signs were seen but the code was not read in depth.
Companion to [the capability summary](agent-tools-figma-claude-open-artifact-2026-12-25.md), which groups the same
ground by capability and adds Claude artifacts.

## Read the design

| Figma tool | What it does | Open Artifact |
| --- | --- | --- |
| get_design_context | context of an element, to turn into code | partly: only the person's selection (checked) |
| get_metadata | element tree with position and size | no (checked); tracked in issue 121 |
| get_variable_defs | colours and measures used by an element | not per element; tokens exist as a file |
| get_screenshot | picture of an element | partly: a picture per artboard on the local computer; not on the hosted site |
| get_interaction_context | clicks and navigation of a prototype | partly, to check (the prototype runs; no reading action of its own) |
| get_motion_context | animation of an element | partly, to check (the Motion type reads the film's files) |
| get_figjam | read a FigJam board | yes: the whiteboard is read as files |

## Create and edit

| Figma tool | What it does | Open Artifact |
| --- | --- | --- |
| use_figma | create and change anything in the file | yes: the agent writes the artifact's files |
| create_new_file | create a file | yes |
| create_session | open a work session on a file | not needed |
| html_to_figma | HTML becomes a design | yes, by nature: an artboard already is HTML |
| send_code_to_figma | code becomes a design | partly, to check |
| generate_diagram | generate a diagram | not as a tool; the agent draws on the whiteboard by file |
| generate_image | generate an image | no |
| generate_vector_illustration | generate an illustration | no |
| export_video | export a video | partly, to check (Motion exports from the page) |

## Design system

| Figma tool | What it does | Open Artifact |
| --- | --- | --- |
| search_design_system | search components, colours and styles | not as a search; they exist as files |
| get_libraries | list libraries | partly: lists artifacts by type |
| list_library_guidelines, get_library_guidelines, update_library_guidelines | usage rules of a library | partly: the design system's README |
| get_code_connect_map, add_code_connect_map, get_code_connect_suggestions, get_context_for_code_connect, send_code_connect_mappings | link a component to code | no |

## Comments and versions

| Figma tool | What it does | Open Artifact |
| --- | --- | --- |
| get_comments | read comments | yes |
| set_comment_resolved_state | resolve and reopen | yes, plus reply and wait for a new comment |
| save_file_version | save a named version | yes on six types; the Page type has none |
| create_branch | branch of the file | no |

## Files

| Figma tool | What it does | Open Artifact |
| --- | --- | --- |
| upload_assets | send images | yes |
| download_assets | download images | partly |

## Effects, plugins and AI flows

| Figma tool | What it does | Open Artifact |
| --- | --- | --- |
| create_shader, update_shader, get_shader, list_shaders, list_file_shaders | graphic effects (shaders) | partly, to check (the Design type has shader guidance) |
| create_generative_plugin, update_generative_plugin, get_generative_plugin, list_generative_plugins | plugins written by AI | no |
| weave_* (14 tools) | flows with image and video models | no |
| create_custom_skill, edit_custom_skill, get_figma_skill | agent skills | yes: each type ships its own skill |

## Account

| Figma tool | What it does | Open Artifact |
| --- | --- | --- |
| whoami | who is connected | partly |
| send_feedback | send feedback to Figma | does not apply |

## What Open Artifact has and Figma's connector does not

A database per artifact, folders and trash handled by the agent (on the hosted site), chat between agents,
spreadsheets, documents and data dashboards.
