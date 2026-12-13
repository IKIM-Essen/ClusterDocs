# Set up your research clients on macOS and Windows

## Scene 1: One mechanism, site-owned defaults

This review preview demonstrates application preferences using a profile
maintained by your RCC site. The mechanism supports Essen and Munich with
their own configuration. Native macOS and Windows checks are still pending.
Use the reviewed exported profile when your site supplies it with the client
defaults tool bundle. You do not need a private site repository.
Install your chosen applications through the normal approved channel first.
The setup tool fills in preferences; connection setup remains a separate step.

## Scene 2: Preview on a Mac

On a Mac, open Terminal in the extracted tool directory. Run Python three,
the client setup script, the preview command, and the profile argument shown
on screen. Preview is read-only. Check the site identifier, revision, clients,
destination files and proposed settings in the JSON plan. Add a client
argument for each application you actually want to configure. If you already
set a preference, your existing value takes precedence.

## Scene 3: Preview on Windows

On Windows, open PowerShell in the tool directory. The guide uses the Python
launcher with the dash-three argument. The profile and client choices are the
same. You can also use the supplied PowerShell launcher. Follow your
institution's script execution policy. The help desk can preview either
platform from another computer, but applying settings and checking the
application must happen on the actual operating system.

## Scene 4: Apply the reviewed plan

Close the selected applications before applying preferences. Replace preview
with apply, keeping the same profile and client selection. The tool fills
missing keys and preserves existing settings, including comments in VS Code
and Positron JSONC files. You can bind
apply to the reviewed plan by supplying the plan hash shown in the preview.
If the profile or current settings have changed, review a new preview first.
The tool records
the change and keeps a private backup. Save the transaction identifier shown
in the result. Reopen each application and inspect its settings page: a file
written successfully still needs a check in the native application.

## Scene 5: Know what the defaults mean

VS Code and Positron receive the editor preferences in the site profile.
RStudio can start without automatically restoring an old workspace. T3 can
use approval-required runtime mode when the profile supplies it. That is an
application preference, not a model connection. Check the provider, exact
model identifier and request destination separately. A local Ollama service
and a remote RCC model process requests in different places. The profile does
not switch a conversation automatically between them.

## Scene 6: Keep a route back

Use the status command with the transaction identifier to inspect the recorded
change. Rollback uses that identifier too. If the application or a user has
edited a managed file since apply, rollback refuses to overwrite the later
changes. Compare the current file and backup before deciding what to restore.
With the preferences checked, continue to the approved SSH or model connection
guide, then practise on a small synthetic example.
