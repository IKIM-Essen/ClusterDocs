# Class 18: use a coding agent without sharing your real data

You have data in RCC and want a **coding agent**—an AI tool that writes, tests,
and revises code—to build the analysis. This class shows how to give an
**off-site coding agent** an invented example, review its code and run the real
analysis inside RCC.

> **RCC rule:** never make real or pseudonymised RCC research data available to
> an off-site coding agent. Health and genetic data are specially protected
> under German and EU law. A service subscription, institutional licence, or
> generic claim that a tool is “approved” is not authorization to disclose RCC
> data. This class uses fully invented data only.

<figure>
  <img src="../assets/course/class18-coding-agent-flow.png" alt="A protected RCC environment sends an invented example to an external coding workspace; only code returns, and the real analysis remains inside RCC">
  <figcaption>The coding agent sees invented example data. The returned code is reviewed and runs against the real data only inside RCC.</figcaption>
</figure>

## Choose your coding route

For real project data, use an authorized coding session inside
[RCC Analysis](../analysis/rcc-analysis.md). Its model, tools and processing
purpose must be covered by the project's rules.

For public code or a fully invented example, you can use the
[local OpenCode and T3 setup](../analysis/local-and-rcc-ai.md) or an off-site
coding service. Check the selected model destination before attaching the
example. Keep the real data in RCC throughout this exercise.

The coding agent needs enough structure to write general code: column types,
the intended calculation and edge cases. It does not need the real people,
measurements or filenames.

## 1. Make a small coding example

Start with the [example files](../classes/examples/coding-agent-sample/README.md)
and adapt the question to your task. Save the files in a separate
`CODING_AGENT_REQUEST` folder:

| File | Contents |
|---|---|
| `QUESTION.md` | The table, plot or report you want |
| `example.csv` | A few fully invented rows with safe column names and data types |
| `EXPECTED_OUTPUT.md` | What a correct result should contain |
| `PROMPT.txt` | The bounded request used for the coding agent |

Create the example without copying any real row. If free text, genomic
records, images or another complex format cannot be represented without
revealing protected detail, continue inside RCC instead.

### QUESTION.md

Describe the result in ordinary language:

```text
Compare measurement_a between group_a and group_b.
Make one summary table and one clear plot.
The real input is a CSV file with the same columns as example.csv.
```

Do not include project names, patient details, filenames copied from the real
dataset, or a real error message that contains values.

### example.csv

Use the same column names and broad data types only when those names are safe to
share. Invent every value from scratch:

```csv
sample_id,group,age_band,measurement_a,passed_qc
SYN-001,group_a,40-49,12.4,true
SYN-002,group_a,50-59,11.8,true
SYN-003,group_b,40-49,18.1,false
SYN-004,group_b,50-59,17.6,true
```

`SYN-001` is not a replacement for a real patient ID. The entire row is made
up. The numbers are illustrative, not noisy versions of real measurements.

## 2. Do not “scramble” real rows

These shortcuts are not a safe export:

- shuffling the rows;
- hashing or numbering patient IDs;
- swapping values between patients;
- changing names but retaining dates, locations, diagnoses, or free text;
- copying rare categories or unusual combinations; or
- pasting the first ten real rows and asking the coding agent to ignore them.

Such data may still describe identifiable people. Pseudonymised data that can
be linked back to a person remains personal data. Build the fixture from
invented values, or continue in the authorized RCC session when a safe example
does not fit the task.

## 3. Give the off-site coding agent a bounded request

Copy this prompt and attach only the invented files:

```text
The attached CSV is entirely synthetic. Write a small, reproducible analysis
for a real CSV with the same columns.

Requirements:
- accept --input and --output command-line arguments;
- never contact a network service;
- never modify the input file;
- validate required columns and explain errors without printing row data;
- save the analysis code, a summary CSV, one plot, and a short run log;
- list required Python packages with versions;
- do not hard-code values from the synthetic rows;
- include a command that tests the code on example.csv.

Explain the plan first. Then provide the files and exact test command.
```

If the coding agent asks for real values, provide another invented edge case
instead. For example, add a synthetic missing value or a deliberately empty
group.

## 4. Bring the code back to RCC

Create a new folder in the project for the proposed code. Keep the downloaded
files separate from the real data while you inspect them.

Check that the code:

- reads the input path you provide;
- writes only to the output path you provide;
- does not contain network calls, credentials, or hidden upload code;
- does not delete or overwrite input data;
- has bounded CPU, memory, and time requirements; and
- records package versions and the command used.

Run it on `example.csv` first. Compare the output with `EXPECTED_OUTPUT.md`.

## 5. Run the real analysis inside RCC

After review, point the same code at the real project input **inside RCC**. Use
an RCC worker for substantial computation. Store code, logs, plots, tables, and
the final report in the project.

Do not send real outputs back to the off-site coding agent unless those outputs
have separately been approved for external use. An error message can also leak
filenames, values, or sample identifiers; make a short synthetic reproduction
instead.

## Three-point completion check

You have completed the course when:

- you shared only the question, prompt and fully invented example files;
- the returned code passed on that example inside RCC; and
- the real data and real analysis outputs stayed inside RCC.

This workflow helps with writing code. It is not a claim that a dataset has
been legally anonymised, and it does not replace project-specific approval.

For the legal and operational boundary, read
[Before sharing data with a coding agent](../data/privacy-and-agents.md).
For explicit RCC expert advice and the difference between model and tool
locations, continue with [Coding agents and MCP](../concepts/agents-and-mcp.md).
