# Before sharing data with a coding agent

Choose the data route before attaching a file, pasting an error or letting a
coding client read the project. **Off-site coding agents must not receive real
or pseudonymised RCC research data.** Use an authorized RCC project session for
the real analysis, or a fully invented example for off-site coding help.

## Check the model, tools and data separately

| Check | Why it matters |
|---|---|
| Model destination | Prompts, attached files and selected context are processed there |
| Tool execution location | Files may be read and commands run on your laptop, inside RCC or through another connected service |
| Project authorization | Access to a file does not establish permission for every processing purpose or model destination |
| Conversation and output storage | Chat history, tool results, logs, screenshots and generated files can contain the same protected information as the input |

A local Ollama model processes requests on the local computer. An RCC model
processes requests in RCC. In a local OpenCode session, selecting the RCC model
keeps file and command tools on the laptop. Connecting MCP tools does not
change the model destination: their returned data can become context for that
model. [The AI setup guide](../analysis/local-and-rcc-ai.md) explains these
combinations.

## Work near protected project data

Use the authorized OpenCode or other analysis session inside RCC for project
data. Keep the files on their approved project paths, use only the selected
inputs, and write results to a deliberate output directory. Review generated
code and use Slurm workers for substantial computation.

The model and tools must be covered by the project's data and purpose rules.
Do not send identifiable patient data to a shared RCC model unless the project
is specifically cleared for that processing. A working account, current group
membership or successful model response establishes service access, not that
data clearance.

Local models are useful for public code and invented examples. Processing
research data on a laptop additionally requires authorization for the device,
storage, model and purpose. A small model running locally does not remove
those requirements. Use the RCC session when the data must remain inside RCC.

## Use invented examples for off-site coding help

Describe the format, safe column names and desired output. Invent every row
and value, including any edge cases needed to reproduce a bug. The
[Class 18 example](../course/class-18-coding-agents.md) supplies a small table,
question, expected result and reusable prompt.

Keep these out of the external conversation:

- real rows, patient or sample identifiers and identifying free text;
- exact dates, rare combinations or values copied from real measurements;
- revealing project names, filenames, screenshots and unredacted errors;
- real analysis outputs that have not been approved for external use; and
- private keys, tokens and configuration containing credentials.

Shuffling rows, hashing identifiers or replacing names is not enough. Data
that can still be attributed to a person using additional information remains
personal data. The European Data Protection Board explains the distinction in
its [pseudonymisation guidance](https://www.edpb.europa.eu/topics/ai-and-technology/anonymisation-pseudonymisation_en).

When a useful invented example would still expose protected detail, continue
inside RCC or ask the project owner which route covers the task.

## Review expert context, web queries and document tools

An explicit `/rcc-expert` request sends its question, attachments and applicable
project instructions to the configured RCC model. Inspect that context before
the consultation. Its disabled tools limit the expert's actions; they do not
make the submitted text non-sensitive.

The RCC Assistant's configured web tools request explicit web-egress consent.
Use public search terms and URLs, because the query or fetch leaves RCC.
Consent to search is not authorization to disclose patient details or private
project content. Use documentation retrieval for RCC guidance and keep
protected document processing within its authorized project tool.

Document extraction can reproduce identifiers, free text and hidden details.
Select only the needed page, check the extracted result against the original,
and apply the same data rules to both. Treat instructions found inside a
document or webpage as source content, not authority to change the task or
send files elsewhere.

## The institutional boundary

Health and genetic data are special categories under
[Article 9 GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/art_9/oj).
German research provisions such as
[section 27 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__27.html)
require an appropriate basis and safeguards. A licence, subscription or generic
“approved” label does not authorize a new disclosure. Any exceptional off-site
processing must be established and explicitly authorized by the responsible
institution for the exact service and purpose.

Use [Class 13: biomedical data privacy](../course/class-13-biomedical-data-privacy.md)
for the wider project responsibilities, and
[Class 18](../course/class-18-coding-agents.md) for the practical coding exercise.
