# Testing

> If wanting to rebuild from scratch:
>
> ```bash
> rm -r ~/venv/
> ```
>
> ```bash
> /usr/bin/python3 -m venv ~/venv
> ```
>
> ```bash
> pip install .[dev]
> ```

## Stating code analysis

We leverage a variety of static code analysis tools as a means of checking and
enforcing some consistency in our code base.

### Markdown linter

We use `pymarkdown` to lint our markdown files.

```bash
pymarkdown scan *.md
```

> We enforce a maximum line width of 79 characters using the
> [`.pymarkdown.yml`][LOC_CFG_MD]
> configuration file.

### Yaml linter

We use `yamllint` to lint our yaml files.

```bash
yamllint .*.yml .github/*/*.yml
```

> We enforce a maximum line width of 79 characters using the
> [`.yamllint.yml`][LOC_CFG_YM]
> configuration file.

### Dockerfile linter

We use `hadolint` to lint our Dockerfiles.

```bash
hadolint --ignore DL3008 --ignore SC2046 Dockerfile
```

> We also enforce a maximum line width of 79 characters using `awk` because
> `hadolint` does not allow to enforce a maximum line width.

```bash
awk 'length>79 {print FILENAME ":"FNR">79"; exit 1}' Dockerfile
```

### Bash linter

We use `shellcheck` to lint our bash scripts.

```bash
shellcheck *.sh
```

> We also enforce a maximum line width of 79 characters.

```bash
awk 'length>79 {print FILENAME ":"FNR">79"; exit 1}' *.sh
```

### Python linter and formatter

We use `ruff` to lint our python files.

```bash
ruff check .
```

We also use `ruff` to check the formatting of our python files.

```bash
ruff format . --check
```

> We enforce a maximum line width of 79 characters, version 3.11 of python,
> as well as standard options for linting and formatting using the
> [`pyproject.toml`][LOC_CFG_PY]
> configuration file.

### Python type checker

We use `mypy` to check dynamic and static typing.

```bash
mypy .
```

> We enforce strict typing and python version 3.11 using the
> [`pyproject.toml`][LOC_CFG_PY]
> configuration file.

## Runtime testing

RAPID comes along with a set of test files based on a synthetic experiment
described in
[`SANDBOX.md`][LOC_SNDBOX].
on which our runtime testing efforts rely.

### Python docstrings check

We use the `doctest` module to check examples in docstrings.

```bash
python3 -m doctest src/rapid2/*/*.py
```

### Replication of past results

```bash
for XP in TR OL BC DA HY; do
  rapid2 core run -nml input/Sandbox/nml_Sandbox_${XP}.yml

  rapid2 eval cmpncf \
         -prv output/Sandbox/Qou_Sandbox_19700101_19700110_${XP}.nc4 \
         -now output/Sandbox/Qou_Sandbox_19700101_19700110_${XP}_tst.nc4 \
         -rtl 1e-10 -atl 1e-10

  rapid2 eval cmpncf \
         -prv output/Sandbox/Qfi_Sandbox_19700101_19700110_${XP}.nc4 \
         -now output/Sandbox/Qfi_Sandbox_19700101_19700110_${XP}_tst.nc4 \
         -rtl 1e-10 -atl 1e-10
done
```

```bash
rapid2 prep sample \
  -Qou output/Sandbox/Qou_Sandbox_19700101_19700110_TR.nc4 \
  -obs input/Sandbox/obs_Sandbox.parquet \
  -dtO 86400 \
  -Qme input/Sandbox/Qob_Sandbox_19700101_19700110_TR_tst.nc4
```

```bash
rapid2 eval cmpncf \
  -prv input/Sandbox/Qob_Sandbox_19700101_19700110_TR.nc4 \
  -now input/Sandbox/Qob_Sandbox_19700101_19700110_TR_tst.nc4 \
  -rtl 1e-10 \
  -atl 1e-10
```

### Cleanup of temporary test files

Because rapid2 skips execution if output files already exist, remove the
temporary test files before re-running the suite:

```bash
rm -f */*/*tst*
```

[LOC_SNDBOX]: SANDBOX.md
[LOC_CFG_MD]: .pymarkdown.yml
[LOC_CFG_YM]: .yamllint.yml
[LOC_CFG_PY]: pyproject.toml
