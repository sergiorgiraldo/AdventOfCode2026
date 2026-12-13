# Advent of Code 2026 Python

My solutions to [Advent of Code 2026](https://adventofcode.com/2026) done in Python

[Viewer](https://sergiorgiraldo.github.io/AdventOfCode2026/viewer/)

## Performance

![](https://img.shields.io/badge/day%20📅-13-blue)

![](https://img.shields.io/badge/stars%20⭐-24-yellow)

---

- Based on @xavdid's Python Advent of Code Project Template

## Puzzles

The puzzels are copyrighted and they cannot be distributed outside of AOC. I keep them in my repo **encrypted**. It is important to setup git-crypt correctly, see section below.

## setup

- When advent begins, get the session cookie from the page and update these:

  - `./.env`
  - aoc_session in gh action secret
  - aocd token in `~/.config/aocd/token`

- Make sure to have main and develop branches

- Protect main branch on github

## virtual env

setup a virtual env and install components (`curl -LsSf https://astral.sh/uv/install.sh | sh`, if needed)

`uv venv`

`uv pip install -r requirements.txt`

### gh actions

- copy .github folder from prev year and change the year

### gh pages

- go to repo settings and enable gh pages pointing to main branch

### git crypt

- `git-crypt init` (`brew install git-crypt`, if needed)
- `git-crypt add-gpg-user sergio@giraldo.com.br`
- Make sure the .gitattributes are copied from prev year
- `git-crypt unlock` if cloning

### version

set to 0.0.0 on VERSION file and on pyproject.toml file

### iteration

get rid of git hook, not nice for AOC

### changelog.md

clean up the file

### viewer

remove links from `viewer/index.html`

## running a day

`cd` to root folder

use the `run.sh` command (see below)

```bash
cd ~/AdventOfCode
./start       #create the day folder
./run.sh 3 t  #tests day 3 
./run.sh 3 s  #solution day 3
./deploy.sh 3 #deploy day 3 
```

## Commands

### start

Scaffold files to start a new Advent of Code solution and download the puzzle input and puzzle test input.

Default current year and current day

#### Usage

> `./start [-h] [--year YEAR] [day]`

### run.sh

Run tests or solution for a given day, default current day and tests

It always runs in the venv

#### Usage

> `./run.sh [day] [t|tests|s|solution]`

### markdownlint-cli2

Lint and format markdown files

### ruff.sh

Lint, options in `pyproject.toml`

### black.sh

Format, options in `pyproject.toml`

### deploy.sh

Lint (using Ruff), format (using Black), create viewer, commit to Github and make PR

Default current day

It should be run in **develop** branch

#### Usage

> `./deploy.sh [day]`

### finish.sh

Run once advent is finished and all solutions done.

It will rerun all tests, download all puzzles, rebuild all viewers, format and lint all files. Then generate a final version.

### build-viewer

Generate HTML for viewing the day's solution

#### Usage

> `./build-viewer [day]`
