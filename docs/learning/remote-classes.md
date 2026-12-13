# Remote classes and tutorials

Choose the lesson that matches your next task. Start with one client and one
small example, then learn a workflow system when you need to repeat the work.
The resources below come from the tool providers and established training
organizations.

The self-paced resources below are free to read or use as described by their
providers. Hosted workshops can have separate registration terms. Practise
with the supplied public or synthetic data; use your approved RCC environment
for research data and scheduled computation.

## Get comfortable in your client

| Goal | Official resource | Format and access | RCC next step |
|---|---|---|---|
| Write and run Python in VS Code | [Getting Started with Python](https://code.visualstudio.com/docs/python/python-tutorial) | Free, self-paced tutorial | Select the project's approved interpreter; continue with [Class 9](../course/class-09-python-notebooks.md) |
| Use notebook cells and kernels in VS Code | [Jupyter Notebooks in VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) | Free, self-paced guide | Keep the distinction between local and remote kernels visible |
| Understand remote editing | [Remote Development using SSH](https://code.visualstudio.com/docs/remote/ssh) | Free, self-paced guide | Complete [RCC's connection setup](../getting-started/vscode.md) before the generic tutorial |
| Start a Python or R analysis in Positron | [Positron tutorials](https://positron.posit.co/tutorials.html) | Free, self-paced tutorials | Choose one language, one project and one reproducible output |
| Follow a structured Positron course | [Posit Academy: Introduction to Positron](https://opensource.posit.co/resources/courses/introduction-to-positron/) | Free, three-course learning path; follow the provider's sign-in instructions if requested | Practise interface, data, projects, environments and Git |
| Try notebooks before installing a client | [Try Jupyter](https://jupyter.org/try) | Free interactive browser demonstrations | Use demonstration data, then move to your approved project environment |

Posit describes its product courses, labs and live virtual workshops as free
in its [June 2026 Academy announcement](https://posit.co/blog/announcing-expanded-posit-academy).
Its separate Apprenticeships programme has a different format; check the
provider's access terms for that programme.

## Learn the coding client and model controls

| Goal | Official resource | RCC next step |
|---|---|---|
| Use OpenCode's browser workspace | [OpenCode web guide](https://opencode.ai/docs/cli/web/) | Start and reopen the RCC-managed local session with [the RCC guide](../analysis/local-and-rcc-ai.md) |
| Understand model and project settings | [OpenCode configuration](https://opencode.ai/docs/config/) | Keep the local model and explicit RCC expert connection separate from project tool permissions |
| Connect T3 to OpenCode | [T3 OpenCode provider guide](https://github.com/pingdotgg/t3code/blob/v0.1.16/docs/user/providers-opencode.md) and [permission modes](https://github.com/pingdotgg/t3code/blob/v0.1.16/docs/user/permission-modes.md) | Use the RCC handoff, select the local model and Supervised mode, and use the native OpenCode console for `/rcc-expert` |
| Understand local-model memory needs | [Ollama context length](https://docs.ollama.com/context-length) | Start with the small Mac profile and increase the model or context deliberately |

Generic AI tutorials can use external model providers. Practise with public
code and invented examples, and follow
[RCC's data boundary](../data/privacy-and-agents.md) before attaching research
material. A provider tutorial does not change the project's processing rules.

## Build the scientific and workflow foundations

| Goal | Official resource | Format and access | RCC next step |
|---|---|---|---|
| Navigate files and understand shell commands | [Software Carpentry: The Unix Shell](https://swcarpentry.github.io/shell-novice/) | Free lesson materials | Practise locally before [Class 1](../course/class-01-safe-access.md) |
| Track code and collaborate | [Software Carpentry: Version Control with Git](https://swcarpentry.github.io/git-novice/) | Free lesson materials | Track the code, environment and analysis changes in your project |
| Organise tabular data and analyse it with R or Python | [Data Carpentry: Ecology lessons](https://datacarpentry.org/lessons/#ecology) | Free lesson materials | Apply the same structure to a synthetic sample table |
| Organise a sequencing project and assess reads | [Data Carpentry: Genomics lessons](https://datacarpentry.org/lessons/#genomics) | Free lesson materials | Use the established shell and sequence-data lessons before a larger workflow |
| Turn commands into dependency-driven steps | [Snakemake tutorial](https://snakemake.readthedocs.io/en/stable/tutorial/tutorial.html) | Free, self-paced hands-on tutorial | Continue with [RCC Class 6](../course/class-06-snakemake.md) for site-specific execution |
| Learn processes, channels, modules and containers | [Hello Nextflow](https://training.nextflow.io/latest/hello_nextflow/) | Free exercises and chapter videos | Compare tutorial requirements with your pinned environment; use [RCC Class 7](../course/class-07-nextflow.md) for site execution |
| Understand metagenomics and microbial ecology | [EMBL-EBI: Exploring microbial ecosystems](https://www.ebi.ac.uk/training/online/courses/exploring-microbial-ecosystems/) | Free, on-demand collection with activities and videos | Connect the concepts to your research question before interpreting environmental or health-related samples |

The EMBL-EBI collection is a conceptual introduction, not a version-specific
pipeline recipe. Generic tool lessons do not change the site's scheduler,
package or data-access policy.

## Find a live remote class

| Provider | Where to look | What to check |
|---|---|---|
| Nextflow | [Training events](https://training.nextflow.io/latest/training_events/) | Training Weeks combine free self-paced tutorials with live office hours and forum support; check the next event and timezone |
| The Carpentries | [Workshop directory](https://carpentries.org/workshops/) | Look for an online cohort, its prerequisites, language, registration terms and time commitment |
| EMBL-EBI | [Metagenomics bioinformatics virtual course](https://www.ebi.ac.uk/training/events/metagenomics-bioinformatics-2027/) | An optional paid, instructor-led course with application and selection; confirm current dates, fees and final details with the provider |

Course dates, capacity and fees can change. Follow the provider's current page
before registering; this catalogue does not reserve a place.

## A practical route through the material

1. Finish [client setup](../getting-started/client-setup.md) and the tutorial
   for your chosen editor.
2. Practise on a small public or invented table, then record the inputs,
   environment, code and result.
3. Learn shell and Git basics if they are new to you.
4. Choose Snakemake or Nextflow to make the repeated analysis reproducible.
5. Add genomics or metagenomics training when it answers your scientific
   question, and join a live cohort if you need guided feedback.

Use the [RCC short lessons](current-workspace.md) to connect those skills to the
site and the [eighteen-class course](../course/index.md) for detailed exercises.
