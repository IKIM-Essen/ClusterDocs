# Video updates and transcripts

The new short lessons cover the research workspace, macOS and Windows client
setup, reproducible analysis, and coding clients. The complete scripts are
available below while recordings are reviewed. The review bundle contains
illustrated narration previews using the documentation's Research Workspace
palette. They are teaching diagrams and command examples, not application
screenshots or evidence of deployed RCC interfaces.

## Recording and publication status

| Material | Current status | What you can use now |
|---|---|---|
| Four new short lessons | Review candidates; voice, captions and content require listening and viewing approval | Written lessons and complete transcripts below |
| Existing Classes 1–17 | Seventeen baseline recordings prepared; the previous media destination needs replacement and verification | Written class pages, exercises and captions |
| Class 15 storage video | Narration changed after the earlier recording; rerender required | Current written storage lesson |
| Class 18 coding agents | Written and illustrated lesson available; no released class recording | The complete written lesson and exercise |

The published site keeps video players disabled until the media location is
verified. A silent visual preview, if provided, is labelled as silent. A
candidate with a new synthetic narrator is labelled for voice review. Neither
label represents acceptance against the established narration baseline.

The existing baseline uses the British English Daniel voice, pronunciation
editing, noise-band cleanup, de-essing, compression and loudness processing.
New recordings must retain clear speech, readable commands, accurate captions
and the same scientific teaching outcomes. Technical measurements support a
listening review; they do not replace one.

Start with the [short written lessons](current-workspace.md), the
[client setup guide](../getting-started/client-setup.md), or the
[remote classes and tutorials](remote-classes.md). The
[eighteen-class course](../course/index.md) remains the detailed reference.

## Complete transcripts

### Your RCC research workspace

**1. Start with the research question**

Welcome to your RCC research workspace. This short introduction shows how your computer, your project and the cluster fit together. Start with one research question and a small example you can inspect. You might compare a synthetic table of read counts, explore a plot, or test a short analysis script. The first goal is a result that you can understand and reproduce.

**2. Put each part in the right place**

Your computer runs the editor and connection clients. Approved project storage holds the shared research material. Compute workers run bounded jobs through Slurm. The project is the collaboration boundary: membership and project rules determine who can work with the data. A local editor can control a remote job, so always check where the code runs and where the files are stored.

**3. Choose the path that is available**

The current documented access path uses SSH, VS Code and Slurm. Files and Analysis describe the planned browser journey, and their pages show their release status. Use those browser services only when your site confirms they are available. The refreshed documentation follows the Research Workspace design. Its appearance is a source preview, and does not by itself establish that an application has been deployed.

**4. Set up your tools once**

The new client setup mechanism uses an exported profile maintained by your site. The common tool previews preferences for macOS or Windows, and lets you choose VS Code, Positron, T3 or RStudio. Existing personal settings take precedence. Read the plan before applying it, then keep the transaction identifier and reopen the selected applications to verify their behaviour.

**5. Learn, practise, and leave a reproducible result**

Follow the short workspace lessons, then choose an official remote tutorial for your next task. The catalogue links to editor, notebook, workflow and genomics material, and distinguishes self-paced resources from scheduled classes. Keep the question, input version, code, environment and result together. Start small, review the output, and scale up only after the example works. Your next step is the client setup guide or Expedition Light.

### Set up your research clients on macOS and Windows

**1. One mechanism, site-owned defaults**

This review preview demonstrates application preferences using a profile maintained by your RCC site. The mechanism supports Essen and Munich with their own configuration. Native macOS and Windows checks are still pending. Use the reviewed exported profile when your site supplies it with the client defaults tool bundle. You do not need a private site repository. Install your chosen applications through the normal approved channel first. The setup tool fills in preferences; connection setup remains a separate step.

**2. Preview on a Mac**

On a Mac, open Terminal in the extracted tool directory. Run Python three, the client setup script, the preview command, and the profile argument shown on screen. Preview is read-only. Check the site identifier, revision, clients, destination files and proposed settings in the JSON plan. Add a client argument for each application you actually want to configure. If you already set a preference, your existing value takes precedence.

**3. Preview on Windows**

On Windows, open PowerShell in the tool directory. The guide uses the Python launcher with the dash-three argument. The profile and client choices are the same. You can also use the supplied PowerShell launcher. Follow your institution's script execution policy. The help desk can preview either platform from another computer, but applying settings and checking the application must happen on the actual operating system.

**4. Apply the reviewed plan**

Close the selected applications before applying preferences. Replace preview with apply, keeping the same profile and client selection. The tool fills missing keys and preserves existing settings, including comments in VS Code and Positron JSONC files. You can bind apply to the reviewed plan by supplying the plan hash shown in the preview. If the profile or current settings have changed, review a new preview first. The tool records the change and keeps a private backup. Save the transaction identifier shown in the result. Reopen each application and inspect its settings page: a file written successfully still needs a check in the native application.

**5. Know what the defaults mean**

VS Code and Positron receive the editor preferences in the site profile. RStudio can start without automatically restoring an old workspace. T3 can use approval-required runtime mode when the profile supplies it. That is an application preference, not a model connection. Check the provider, exact model identifier and request destination separately. A local Ollama service and a remote RCC model process requests in different places. The profile does not switch a conversation automatically between them.

**6. Keep a route back**

Use the status command with the transaction identifier to inspect the recorded change. Rollback uses that identifier too. If the application or a user has edited a managed file since apply, rollback refuses to overwrite the later changes. Compare the current file and backup before deciding what to restore. With the preferences checked, continue to the approved SSH or model connection guide, then practise on a small synthetic example.

### From an exploratory analysis to a reproducible result

**1. Choose a small practice dataset**

Begin with a question and a small invented or openly licensed dataset. For this lesson, imagine a table of read counts across water samples. Keep it small enough to inspect every row. Record the source, the meaning of each column, the units and the input version. The exercise should help you reason about the analysis before a larger dataset or a cluster job makes mistakes harder to see.

**2. Explore in a notebook or script**

Check labels, missing values and units before making a plot. Choose the project's Python or R environment deliberately, and keep it consistent with your code. A notebook is useful for exploration, but hidden state can make a result difficult to repeat. Restart the session and rerun the analysis from the beginning. Save the code and environment information with the result.

**3. Turn repeated steps into a workflow**

Once you understand the analysis, move repeated steps into a script or workflow. Describe the inputs, dependencies and outputs. Snakemake and Nextflow each provide a way to make those relationships explicit. Choose the one your project supports, run a small test, and inspect its logs and result. The official remote classes teach the general tools; the RCC classes explain the site-specific execution path and its current release status.

**4. Use the right compute and storage**

On RCC, submit computation through Slurm and keep durable outputs in approved project storage. Use the documented resource and temporary-storage practices for your workload. The planned browser journey connects Files, Analysis and Files again. Until your site releases it, use the SSH and Slurm path described in the course. A diagram of a future service is not an invitation to rely on it before it is available.

**5. Make the result reviewable**

Give a colleague the exact input version, code, environment, command or workflow and expected output. Ask whether they can reproduce the small practice result from a clean session. Then decide how the workflow should scale, and what scientific checks the larger analysis needs. Use the genomics and metagenomics resources for the concepts behind your question, and keep project data within its approved environment.

### Choose a coding client and an approved model

**1. Separate preferences from the connection**

A coding client helps you edit or review code, but its preferences do not tell you where a model request will be processed. VS Code, Positron, T3 and OpenCode have different provider and runtime controls. First configure the client preferences from your site profile. Then follow the separate, client-specific connection guide. Keep the provider, model identifier and endpoint visible while you test.

**2. Check where the request goes**

A local Ollama service runs on your computer. An RCC-hosted model runs at the destination supplied by the site. Other providers may process a request elsewhere. Check the exact destination and the project's data rules before including research material. Use the model identifier supplied by the service; a model name mentioned in a planning document is not evidence that the model is currently available at your endpoint.

**3. Start with a synthetic task**

For the first test, ask the client to calculate the mean of an invented three-row table. Inspect the result yourself. A successful response proves that this small request completed, but it does not establish approval for every dataset or task. Keep credentials, private keys and real sample sheets out of the exercise. If the connection fails, use the relevant client and service guide rather than repeatedly changing unrelated editor preferences.

**4. Review the code and control execution**

Review generated code before running it. Use a small synthetic test and inspect its inputs, outputs and side effects. Keep approval-required execution where the client supports it and the site recommends it. T3's runtime preference does not select GLM, Qwen or another server model. Choose a different provider deliberately and confirm the new destination; a settings change does not move a running conversation between servers.

**5. Continue with the research workflow**

When the synthetic example works, prepare the bounded RCC run through the project's approved execution path. Preserve the code, test, environment and review notes so a colleague can assess the result. Class eighteen explains how to use coding assistance without sharing real research data. The internal coding-agent guide explains the RCC context. Use both with the current site connection instructions before moving beyond the practice task.

