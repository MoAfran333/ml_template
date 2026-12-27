# test-ccds

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>

A short description of the project.

## Project Organization

```
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── Dockerfile         <- Dockerfile to package the project
├── README.md          <- The top-level README for developers using this project.
├── .env               <- Store env variables
├── tests              <- Tests file to run using pytest
├── data
│   ├── external       <- Data from third party sources.
│   ├── interim        <- Intermediate data that has been transformed.
│   ├── processed      <- The final, canonical data sets for modeling.
│   └── raw            <- The original, immutable data dump.
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
│
├── configs            <- A folder to store configs file in toml or other desired format
│
├── models             <- Trained and serialized models, model predictions, or model summaries
│
├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
│                         the creator's initials, and a short `-` delimited description, e.g.
│                         `1.0-jqp-initial-data-exploration`.
│
├── pyproject.toml     <- Project configuration file with package metadata for
│                         {{ cookiecutter.module_name }} and configuration for tools like black
│
└── src                         <- Source code for use in this project.
    │
    ├── __init__.py             <- Makes test_ccds a Python module
    │
    ├── data
    │   ├── make_dataset.py     <- Make dataset locally
    │   └── preprocess.py       <- Preprocessing the data into interim/processed format
    │
    ├── features
    │   └── build_features.py   <- Feature engineering to create/alter features
    │
    ├── models
    │   ├── evaluate_model.py   <- Evaluates the models using the test set
    │   └── predict_model.py    <- predict for unseen data
    │
    ├── visualization
    │   └── visualize.py        <- Visualize the data
    │
    └── config.py               <- Load all the configs so it can be used elsewhere
```

---
