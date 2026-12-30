<div align="center">

<img src="assets/banner.png" alt="ARIA: Sustained Autonomous Research Agents in Biomedicine" width="100%">

<br/>

# ARIA

**Companion code for our preprint on LLM research agents that run on their own for months. For people reading the paper or building a similar agent.**

The preprint:
*"Sustained Autonomous Research Agents in Biomedicine: ARIA, an 18-Week Multi-Domain Deployment, and a Cross-Platform Retinal Biomarker Result"*
(Johnson & Bedworth, 2026). DOI: [10.5281/zenodo.21383332](https://doi.org/10.5281/zenodo.21383332).

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg?style=flat-square)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21383331.svg)](https://doi.org/10.5281/zenodo.21383331)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/badge/code_style-ruff-000.svg?style=flat-square)](https://github.com/astral-sh/ruff)
[![CITATION.cff](https://img.shields.io/badge/cite_this-CITATION.cff-blueviolet.svg?style=flat-square)](CITATION.cff)
[![Status: reference implementation](https://img.shields.io/badge/status-reference_implementation-orange.svg?style=flat-square)](#scope)

</div>

---

## What is ARIA?

ARIA is a way to run LLM research agents on their own for weeks and months. It has:

- **A six-stage loop** that every agent instance shares: `DESIGN → RUN → ANALYZE → CRITIQUE → DEBUG → PROMOTE`.
- **A queue of ideas** scored by `feasibility × novelty × impact`. People can add their own ideas to it.
- **A critic from a different model family** that reviews the results without supervision and writes what it finds back into the queue.
- **Local compute first, then cloud.** Ideas are screened on a small local GPU, and the ones that pass go to preemptible cloud GPUs.
- **Recovery from failures.** `DEBUG` classifies a failure and writes a recovery entry, and the next iteration picks it up without an operator.

Over 18 weeks, seven instances working in four scientific domains produced 19,364 commits, roughly 17,800 autonomous sessions, and 1,028 inter-agent artifacts. The longest instance ran continuously for 50 days and **recovered from 97.8% of its own operational failures (median recovery 8.3 minutes)** without operator intervention. The full numbers are in the paper, and the main ones are in [`evidence/`](evidence/).

## The question

We wanted to know **what it takes for a research agent to keep running on its own for months**. ARIA does it with a small set of verbs that every instance shares, a critic that another model runs, and a way to recover from failures, at a cost a small lab can afford.

Total cloud compute spend across the 50-day case study was $86.92.

## Scope

This repository is a **reference implementation**. It has enough code to follow the paper, check how the design fits together, and build your own agent on top of it.

The production code that ran the case studies is in private repos. To run real experiments you have to supply your own LLM client and compute. There is no benchmark here.

## Repository layout

```
aria-paper/
├── README.md                    you are here
├── LICENSE                      Apache 2.0
├── CITATION.cff                 cite-this metadata
├── CHANGELOG.md                 versioned release notes
├── CONTRIBUTING.md              issue + PR guidance
├── pyproject.toml               uv-managed Python project
├── assets/
│   └── banner.png               README hero image
├── docs/
│   ├── architecture.md          how the system fits together
│   ├── ipc-protocol.md          share/ directory protocol between agents
│   └── verb-kernel.md           the universal-5 verb kernel + extensions
├── kernel/
│   ├── __init__.py              package entrypoint
│   ├── pool.py                  weighted-pool idea queue
│   ├── score.py                 feasibility × novelty × impact scoring
│   ├── execute.py               local-then-cloud dispatch
│   ├── analyze.py               result ingestion + insight generation
│   ├── critique.py              cross-model adversarial critique
│   ├── self_heal.py             DEBUG verb → recovery pool entry
│   └── verbs.py                 universal-5 + extension verb registry
├── personas/
│   └── aria-template.md         sanitized agent prompt template
├── tools/
│   └── aria-status.py           status report for a running instance
├── tests/
│   └── test_kernel.py           tests for the kernel and the status tool
├── evidence/
│   ├── README.md                index of paper evidence files
│   ├── metrics.json             per-instance summary metrics (sanitized)
│   ├── verb_distribution.json   verb counts per instance
│   ├── replay_ablations.json    counterfactual replay outputs
│   ├── c1m2_age_bootstrap.json  statistics behind §5.4
│   └── debug_recovery.csv       per-DEBUG-event recovery analysis
└── examples/
    └── README.md                quickstart pointers
```

## Quickstart

```bash
# Clone
git clone https://github.com/BioInfo/aria-paper.git
cd aria-paper

# Set up Python environment (uses uv)
uv venv && source .venv/bin/activate
uv pip install -e .

# Inspect the kernel
python -c "from kernel import Pool, run_loop; help(run_loop)"

# Check the evidence index
ls evidence/

# Read the architecture doc
${PAGER:-less} docs/architecture.md
```

The kernel modules follow the six stages, and the verbs are listed in [`kernel/verbs.py`](kernel/verbs.py). Read [`docs/architecture.md`](docs/architecture.md) before reading the code.

## Reproducing paper results

The exact numbers in the paper come from production data in private repositories. [`evidence/README.md`](evidence/README.md) describes what was removed. This release has:

- **Per-instance summary metrics** for the seven deployed agent instances (commit counts, verb distributions, session counts, artifact counts).
- **Replay-based counterfactual ablations**: what the deployment would have looked like without DEBUG, without cross-model critique, or without the local-first compute filter. These are the outputs. The replay scripts are in a private repository.
- **DEBUG recovery analysis**: the per-event paired data behind the 97.8% self-heal-rate claim in §3.5 of the paper.

The single largest scientific result in the paper (the cross-platform age-regression generalization claim in §5.4) uses per-subject prediction data from the partner-team research pipeline and is reproducible from the wave-1 SocialEyes manuscript artifacts; pointers in [`evidence/README.md`](evidence/README.md).

## Citing this work

If you reference ARIA in academic work, please use the BibTeX in [`CITATION.cff`](CITATION.cff). A short form:

```
Johnson, J. H., & Bedworth, N. (2026).
Sustained Autonomous Research Agents in Biomedicine: ARIA, an 18-Week Multi-Domain Deployment, and a Cross-Platform Retinal Biomarker Result.
Zenodo. https://doi.org/10.5281/zenodo.21383332
```

## Contributing

Issues and pull requests are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) first. We can't take contributions that depend on private production data unless they are sanitized the way [`evidence/README.md`](evidence/README.md) describes.

## License

[Apache License 2.0](LICENSE). It allows academic and commercial use.

## Acknowledgments

The authors designed and ran ARIA as a personal research practice. Production deployments of the kernel against medical-imaging and pharmaceutical-research workloads are described in the paper at a system-metrics level.

---

<div align="center">
<sub>Built on Claude Code, Kimi K2, GLM-5, and a handful of preemptible RTX 3090s. Apache 2.0.</sub>
</div>
