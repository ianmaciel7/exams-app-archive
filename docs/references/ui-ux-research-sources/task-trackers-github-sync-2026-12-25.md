# How task trackers stay in tune with GitHub (checked 2026-12-25)

Collected for the Open Artifact tasks design. Discussion: https://github.com/ianmaciel7/open-artifact/issues/578

## Linear (official documentation, read through Context7 library `/websites/linear_app`)

- Two sync modes for GitHub Issues. One way (GitHub to Linear): for teams on open source projects that want private
  internal discussion while tracking external issues. Two way: recommended as a temporary transition tool, not a
  permanent setup, "due to its limitations and potential for confusion". Source: https://linear.app/docs/github-to-linear
- What syncs: creation (and deletion in two-way), title, description, comments, attached images, open/closed. Detailed
  workflow states do not: unstarted or started is "open", completed is "closed". Same source.
- Several repositories can sync into one team; a team's issues sync back to a single repository. Same source.
- Correct attribution of comments needs each person to connect their GitHub account; enabling sync in the import flow
  needs organisation admin permission on GitHub. Same source.
- Pull requests link to an issue by the issue identifier in the branch name or the pull request title, or by a linking
  keyword in the description. Source: https://linear.app/docs/diffs
- Status automations move the issue with the pull request; "merged" can be kept apart from "released".
  Source: https://linear.app/docs/releases
- Private teams: private issues are posted on pull requests as a linkback with the issue id and link only.
  Source: https://linear.app/docs/private-teams

## ClickUp (only the search summary of the help page was read)

- Tasks are referenced from commits, branch names and pull requests by the task id, or linked by hand from the task.
  Linked issues, branches, pull requests and commits are listed in the task; a pull request shows its status and URL.
  Source: https://help.clickup.com/hc/en-us/articles/6305771568791-GitHub-integration

## Reading

The sources describe linking work to code and, for Linear, status automations. The ClickUp summary alone does not establish its full sync contract. For public repositories with private tasks, disclose no private title, description or conversation; even identifiers/links need audience and permission review.
