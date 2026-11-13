# Week 12

This week's lab is meant to introduce you to the idea of time series: curve fitting, time series data, and forecasting with Prophet. In particular, we'll cover the following:

- Fitting Curves
- Smoothing
- Facebook Prophet

Note: **The *prophet-diagnostics.ipynb* lab is completely optional.** Take a look if you like, but don't worry if you'd rather stick to the basics!

## requirements

This repository requires the following minimum environment setup:

```
python version 3.12

packages:
- ipykernel  # for Jupyter Notebook
- ipywidgets
- streamlit
- prophet
- plotly
- nbformat
- seaborn
- pandas
- numpy
- scipy
- statsmodels
```

## setup

*(As of August 2026)*

1. [Fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo#forking-a-repository) this repository.
2. Clone this repository using [VS Code](https://code.visualstudio.com/docs/sourcecontrol/quickstart) or using [GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository#cloning-a-repository).
3. Create *and activate* an environment using uv.
4. Install the packages used for this week [using the requirements.txt file](https://docs.astral.sh/uv/guides/migration/pip-to-project/#requirements-files) (with `uv pip install -r requirements.txt`). Or, use an existing environment with the above minimum configuration. *Tip: Start with an empty environment and use the requirements.txt option to build the same environment used by the autograder.*
5. Edit your repository, commit as you go, and push your changes to your fork.