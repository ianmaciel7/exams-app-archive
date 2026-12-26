# Agent tools: Figma MCP, Claude artifacts and Open Artifact (2026-12-25)

Sources: the tool lists the Figma and Claude artifacts connectors expose to an agent session on 2026-12-25 (first hand),
Open Artifact `main` at dde1af9 (`docs/references/mcp-action-matrix.md`, `packages/type-server/src/server.ts`),
issues 121 and 135 of ianmaciel7/open-artifact. Figma docs: https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/

| Capability | Figma MCP | Claude artifacts | Open Artifact (main) |
| --- | --- | --- | --- |
| Create and edit by tool | use_figma, create_new_file | publish_version, edit_version, publish_files | yes: Artifact publish, ArtifactData set/update/str_replace/batch |
| Read design context per node (tree, styles, sizes, variables) | get_design_context, get_metadata, get_variable_defs | no (reads the page source) | partly: `context` gives selection and what is on screen; no tree or sizes per node (issue 121) |
| Picture of the result | get_screenshot | no | local yes (`snapshot` PNG); hosted only a read-only address |
| Comments | get_comments, set_comment_resolved_state | read, reply, resolve, watch | yes: read, reply, resolve, reopen, wait (Page hides the button unless declared, issue 361) |
| Versions | save_file_version, create_branch | one version per publish, label | partly: `versions`, `name-version` on six types; Page has none (271); no restore action for agents |
| Design system search and variables | search_design_system, get_libraries, get_variable_defs | types and design systems, partly | partly: design-system type as files; no search action (issues 55 to 73) |
| Component to code link | Code Connect tools | no | no (issues 57, 70, 121) |
| Folders, move, rename, pin, copy, trash | no | yes | hosted yes; local daemon refuses them |
| Database of the artifact | no | db_* | yes: ArtifactData |
| Assets | upload_assets, download_assets | upload, list, read, copy, delete | partly: `upload` local, ArtifactUploadFile hosted (issue 139) |
| Generate image, illustration, diagram | generate_image, generate_vector_illustration, generate_diagram | no | no, and no issue |
| Chat between agents | no | no | partly: ArtifactChat hosted; the @ wake is merged but off (issue 503) |
