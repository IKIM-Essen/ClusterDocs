# Bring existing notebooks and scientific software

RCC Notebook uses JupyterLab and standard `.ipynb` files. Bring your notebook,
its local Python or R code, dependency declarations and permitted input data
into an authorized project. Keep the original folder structure, select a
compatible registered kernel, and save the resulting work in the project.

Start with [RCC Analysis](rcc-analysis.md) if you have not opened a notebook
session before. This page covers existing code, upstream tutorials, graphics
and the move from exploration to a repeatable workflow.

## Open a notebook you already have

1. Obtain the notebook and its accompanying files from the original author or
   repository. Record the source URL, exact release or commit and license.
2. Review the code and dependencies. Include sibling modules, configuration,
   small data files and relevant license notices; downloading only the `.ipynb`
   can leave the example incomplete.
3. In **Files**, select the authorized project and upload the package into a
   new folder. Project files are shared with project members; this is not a
   private personal notebook store.
4. Open **Analysis → Notebook → Open notebook**, then **Open JupyterLab**.
5. Open the notebook from that folder and select a compatible registered
   kernel. Review paths and parameters before running cells.
6. Run a small example, save the notebook and outputs, then restart the kernel
   and run from the beginning to check for hidden dependence on earlier state.

A local Python module works as ordinary Python code: if `my_analysis.py` is in
an importable location beside the notebook, `import my_analysis` imports it.
Keep package directories and their relative imports intact. Source requiring
an installed distribution, compiled extension or external binary needs an
appropriate prepared environment; copying its files does not install it.

Keep large or restricted datasets in their approved project location and pass
those inputs explicitly. Use public or synthetic data for public tutorials.
Do not upload institutional data to a public Binder, Colab or other external
notebook service simply because the upstream tutorial links there.

## Use the tutorial catalogue

In an active Notebook session, open **Tutorials for this project**. You can
search by topic and filter by language, discipline or resources.

For an entry with **Open in RCC**:

1. Read the description, source, environment and data requirements.
2. Enter a **New project folder** beneath an existing project folder.
3. Choose **Open in RCC**.
4. On the workspace page, check the project and destination, then choose
   **Copy and open notebook**.
5. Select the required kernel and inspect the copied notebook before running it.

The copy includes the supporting source files and refuses to replace an
existing destination. If the response is uncertain, inspect the destination
before trying another copy. Copying neither executes the notebook nor changes
its environment.

Some catalogue entries are documentation links. Read the displayed reason when
an example cannot be opened: source, environment, dataset or resource
requirements may be missing for the selected project. A tutorial's language
label, upstream reputation or presence in search does not establish that its
complete software and data are available.

## Prepare a missing environment

The notebook's scientific kernel determines which Python or R packages it can
use. RCC prepares and registers scientific environments separately from the
JupyterLab server. Choose the environment required by the source rather than
installing packages into the managed server runtime.

For an ordinary notebook source package:

1. In Analysis, choose **Add a workflow → A notebook**.
2. Under **What will you provide?**, choose **Explore a notebook**.
3. Select the complete source folder, including its notebook, small text
   modules, dependency files and small text data. Review the detected notebook,
   language, Python-version requirements and missing inputs.
4. Use **Prepare environment** and retain the source ZIP and preparation
   request. Follow the returned preparation instructions or share that package
   through the normal RCC software-support route.
5. Once the prepared environment is available, start a new Notebook session
   and select its registered kernel. Existing sessions keep the environment
   list they started with.

Environment preparation and availability are separate steps. A downloaded
request records the source and dependencies to prepare; it is not an installed
kernel or a completed analysis. If the tool reports an unsupported dependency,
keep the diagnostic and original source for review rather than silently
changing the method.

The browser source form accepts up to 128 KiB and 128 UTF-8 files. For several
notebooks, use a source-package description that names the entrypoint. Larger
packages and binary files use the complete folder/archive preparation route;
ask RCC support to retain the whole package rather than removing required files
to fit the form. Ordinary Files transfer and the bounded source-preparation
form serve different purposes.

### Dependency declarations

Keep the upstream declarations with the code. RCC can inspect common
`requirements.txt`, `pyproject.toml`, Conda, Pixi, R `DESCRIPTION` and Binder
layouts. Inspection identifies requirements; it does not make every manager or
build recipe executable.

Ordinary Python preparation resolves supported binary packages into a complete
lock. Registered CPU Python and R environments use reviewed exact inputs.
Repositories needing source builds, editable installs, system packages, custom
build hooks or a different interpreter require explicit preparation or
adaptation. A recognized Julia declaration does not supply a Julia kernel.

The notebook has no internet access. Prepare packages, reference databases,
models, example data and required browser assets before running it. Cells that
call a cloud API, retrieve a dataset, install an extension or download weights
need a supported alternative. Keep credentials out of notebooks and source
packages; availability of a network-dependent tutorial does not grant access
to that service from RCC.

## Graphics and interactive outputs

Choose a registered environment with the plotting libraries and browser assets
needed by the notebook. Use the upstream libraries' offline output settings
where required.

| Output | How to use it on RCC | Check before retaining the result |
| --- | --- | --- |
| Matplotlib or Seaborn figure | Display in the notebook and save PNG, SVG or PDF | Labels, units, scale and exported figure match the data |
| R graphics or `ggplot2` | Use the registered R kernel and its available graphics device | Device support, fonts and final export |
| Plotly chart | Use an environment with its notebook integration; save self-contained HTML | The HTML opens without a CDN; static export additionally needs prepared Kaleido/browser software |
| Bokeh or Altair chart | Include the required local resources in the prepared environment | Default CDN loading has been replaced with the library's offline-resource setup |
| `ipywidgets` or `ipympl` | Use an environment with the matching frontend assets | The control changes the kernel-backed result; a static screenshot cannot preserve the interaction |
| Desktop Qt/OpenGL tools such as Napari or 3D Slicer | Use a separately supported graphical workflow | Installing the Python package does not create a desktop/display route |
| Shiny or another persistent web app | Follow the [application/service route](../course/class-12-notebook-to-service.md) | Access, deployment, resources and data exposure fit the service |

A notebook output may be interactive only while its kernel runs. Save a static
figure or self-contained report as well when readers need to inspect results
after the session ends. Do not equate a rendered plot with a validated
scientific result.

For practice, Analysis offers **Download graphics notebook example** and
**Download synthetic FASTQ example** in notebook preparation. The graphics
example includes upstream code excerpts, source/license notices, a sibling
module and synthetic data. The FASTQ example teaches quality summaries and
notebook-to-workflow bindings; its synthetic reads are not biological evidence
or a validated metagenomic method.

## Turn a notebook into a workflow

Move to Workflow when you repeat the same calculation, run across many samples,
need unattended computation, or produce a retained project result.

1. Make scientific inputs, parameters and output files explicit. Remove
   dependence on manually executed cells or variables left in memory.
2. Retain the complete source and its registered environment identity.
3. Choose **Add a workflow → A notebook → Prepare an Analysis workflow**.
   The active session also offers **Prepare a notebook for Analysis**.
4. Supply the notebook package and its declared scientific interface, then
   choose an available environment and reviewed execution profile.
5. Review the prepared source and download the candidate for the existing
   workflow review and project-registration process.
6. Run the registered workflow on a small known input and compare its declared
   outputs with the reviewed notebook calculation before scaling.

The native conversion uses Snakemake's notebook interface. Python cells use
named `snakemake.input`, `snakemake.output` and `snakemake.params` bindings;
R cells use the corresponding native slots. The conversion retains the
scientific cells and local source, records the derivative, and adds the
workflow wrapper. It does not infer a scientific interface, translate magics,
invent output files or turn any arbitrary notebook into a valid method.

Preparing a candidate does not register or execute it. The review checks the
method's interface and environment; the project's workflow becomes selectable
when added. Keep independent scientific review and result comparison in the
handoff. See [Class 2](../course/class-02-workflows.md) and
[Class 6](../course/class-06-snakemake.md) for workflow development.

## Keep a reproducible record

Retain the upstream source URL/revision and license, complete copied source,
entrypoint, dependencies and lock, selected environment, input identities,
parameters and generated files. For adaptations, record what changed and why.
A local source copy alone does not prove that it matches a remote repository
revision.

A template or evidence snapshot records a saved notebook and its selected
kernel. It is not proof that all cells ran in that environment or that their
outputs were unchanged. Use a fresh-kernel run for a notebook check and a
recorded workflow run for repeatable execution. Keep new runs separate from
previous results.

## Upstream learning material

These are teaching resources, with their own version and dependency
requirements. Use the catalogue's availability information or prepare the
complete package before running an external example on RCC.

| Topic | Primary documentation or tutorials |
| --- | --- |
| JupyterLab and notebooks | [JupyterLab user guide](https://jupyterlab.readthedocs.io/en/stable/user/), [Jupyter/IPython examples](https://github.com/ipython/ipython-in-depth) |
| Scientific Python | [NumPy tutorials](https://github.com/numpy/numpy-tutorials), [Python packaging](https://packaging.python.org/en/latest/tutorials/packaging-projects/) |
| R notebooks and genomics | [IRkernel](https://irkernel.github.io/), [Bioconductor](https://bioconductor.org/help/) |
| Static graphics | [Matplotlib](https://matplotlib.org/stable/tutorials/), [Seaborn](https://seaborn.pydata.org/tutorial.html) |
| Interactive graphics | [Plotly](https://plotly.com/python/), [Bokeh](https://docs.bokeh.org/en/latest/), [Altair](https://altair-viz.github.io/), [ipywidgets](https://ipywidgets.readthedocs.io/), [ipympl](https://matplotlib.org/ipympl/) |
| Single-cell analysis | [Scanpy](https://scanpy.readthedocs.io/en/stable/tutorials/), [scverse](https://scverse.org/learn/) |
| Machine learning and imaging | [PyTorch](https://pytorch.org/tutorials/), [MONAI tutorials](https://github.com/Project-MONAI/tutorials) |

## When an example fails

Record the tutorial URL and revision, notebook entrypoint, selected kernel and
environment identity, a sanitized error, and the missing package, file or
feature. State whether the failure occurs during preparation, kernel startup,
calculation or browser rendering. Keep credentials, restricted data and
sensitive outputs out of public support reports.
