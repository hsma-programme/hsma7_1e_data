# HSMA-7 Module 1E: Working with data in Python

## Information for students

### Link to materials

**You can view the slides for this module at: <https://hsma-programme.github.io/hsma7_1e_data/>**

### GitHub codespaces

If you are having trouble completing the exercises on your own machine, you can work on them via GitHub codespaces in the browser.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&repo=1478138549&skip_quickstart=true&ref=main)

When you open codespaces, it will install Python 3.14 and the packages required for the exercises. You can confirm this has set-up correctly by running `python --version` and `pip list` from terminal and checking the list of installed packages.

**Running the Jupyter notebook:** When you try to run the Jupyter notebook, a "Select Kernel" box should appear. Click "Install/Enable suggested extensions Python + Jupyter". Once that has done, you should get another "Select Kernel" pop-up where you can now choose the option "Python environments". Choose the option that is "Python 3.14" (`/usr/local/bin/python`).

![](slides/template/banner_hq.png)

<br>

## Information for maintainers

### Viewing the slides locally

The slides environment is defined in `slides/requirements.txt`. You can set up the environment using mamba:

```
mamba create --name hsma7_1e_slides python=3.14.10
mamba activate hsma7_1e_slides
pip install -r slides/requirements.txt
```

Then run:

```
quarto preview slides/slides.qmd
```

<br>

### Solutions

Solutions for the exercises are on Dropbox (`Planet_HSMA/HSMA_7/solutions/1E_pandas_solutions`). After the session, these should be uploaded to this GitHub repository.
