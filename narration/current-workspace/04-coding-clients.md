# Choose a coding client and an approved model

## Scene 1: Separate preferences from the connection

A coding client helps you edit or review code, but its preferences do not
tell you where a model request will be processed. VS Code, Positron, T3 and
OpenCode have different provider and runtime controls. First configure the
client preferences from your site profile. Then follow the separate,
client-specific connection guide. Keep the provider, model identifier and
endpoint visible while you test.

## Scene 2: Check where the request goes

A local Ollama service runs on your computer. An RCC-hosted model runs at the
destination supplied by the site. Other providers may process a request
elsewhere. Check the exact destination and the project's data rules before
including research material. Use the model identifier supplied by the service;
a model name mentioned in a planning document is not evidence that the model
is currently available at your endpoint.

## Scene 3: Start with a synthetic task

For the first test, ask the client to calculate the mean of an invented
three-row table. Inspect the result yourself. A successful response proves
that this small request completed, but it does not establish approval for
every dataset or task. Keep credentials, private keys and real sample sheets
out of the exercise. If the connection fails, use the relevant client and
service guide rather than repeatedly changing unrelated editor preferences.

## Scene 4: Review the code and control execution

Review generated code before running it. Use a small synthetic test and
inspect its inputs, outputs and side effects. Keep approval-required execution
where the client supports it and the site recommends it. T3's runtime
preference does not select GLM, Qwen or another server model. Choose a
different provider deliberately and confirm the new destination; a settings
change does not move a running conversation between servers.

## Scene 5: Continue with the research workflow

When the synthetic example works, prepare the bounded RCC run through the
project's approved execution path. Preserve the code, test, environment and
review notes so a colleague can assess the result. Class eighteen explains
how to use coding assistance without sharing real research data. The internal
coding-agent guide explains the RCC context. Use both with the current site
connection instructions before moving beyond the practice task.
