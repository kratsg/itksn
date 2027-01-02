# itksn v0.4.4

Helper utility for parsing ITk Serial Numbers

---

<!-- sync the following div with docs/index.md -->
<div align="center">

<img src="https://raw.githubusercontent.com/kratsg/itksn/main/docs/assets/images/logo.svg" alt="itksn logo" width="500" role="img">

<!-- --8<-- [start:badges] -->

<!-- prettier-ignore-start -->

| | |
| --- | --- |
| CI/CD | [![CI - Test][actions-badge]][actions-link] [![CI - Coverage][coverage-badge]][coverage-link] |
| Docs | [![Docs][actions-badge-docs]][actions-link-docs] [![Zenodo][zenodo-badge]][zenodo-link] |
| Package | [![PyPI - Downloads][pypi-downloads]][pypi-link] [![PyPI - Version][pypi-version]][pypi-link] [![PyPI platforms][pypi-platforms]][pypi-link] [![Conda-Forge][conda-badge]][conda-link] |
| Meta | [![GitHub - Discussion][github-discussions-badge]][github-discussions-link] [![GitHub - Issue][github-issues-badge]][github-issues-link] [![License - BSD 3.0][license-badge]][license-link] |

[actions-badge]:            https://github.com/kratsg/itksn/workflows/CI/badge.svg
[actions-link]:             https://github.com/kratsg/itksn/actions
[actions-badge-docs]:       https://github.com/kratsg/itksn/actions/workflows/docs.yml/badge.svg?branch=main
[actions-link-docs]:        https://github.com/kratsg/itksn/actions/workflows/docs.yml?query=branch:main
[conda-badge]:              https://img.shields.io/conda/vn/conda-forge/itksn
[conda-link]:               https://github.com/conda-forge/itksn-feedstock
[github-discussions-badge]: https://img.shields.io/static/v1?label=Discussions&message=Ask&color=blue&logo=github
[github-discussions-link]:  https://github.com/kratsg/itksn/discussions
[github-issues-badge]:      https://img.shields.io/static/v1?label=Issues&message=File&color=blue&logo=github
[github-issues-link]:       https://github.com/kratsg/itksn/issues
[pypi-link]:                https://pypi.org/project/itksn/
[pypi-downloads]:           https://img.shields.io/pypi/dm/itksn.svg?color=blue&label=Downloads&logo=pypi&logoColor=gold
[pypi-platforms]:           https://img.shields.io/pypi/pyversions/itksn
[pypi-version]:             https://img.shields.io/pypi/v/itksn
[rtd-badge]:                https://readthedocs.org/projects/itksn/badge/?version=latest
[rtd-link]:                 https://itksn.readthedocs.io/en/latest/?badge=latest
[coverage-badge]:           https://codecov.io/gh/kratsg/itksn/graph/badge.svg?branch=main
[coverage-link]:            https://codecov.io/gh/kratsg/itksn?branch=main
[license-badge]:            https://img.shields.io/badge/License-BSD_3.0-blue.svg
[license-link]:             https://spdx.org/licenses/BSD-3-Clause.html
[zenodo-badge]:             https://zenodo.org/badge/290293623.svg
[zenodo-link]:              https://zenodo.org/badge/latestdoi/290293623

<!-- prettier-ignore-end -->

<!-- --8<-- [end:badges] -->

</div>

## Using

Use `itksn parse` to inspect a serial number. If parsing fails, the command
writes the invalid value and the reason to standard error and exits with
status 2. For example, `itksn parse 20UPIM1313602014` reports unexpected
trailing data.

```
$ itksn parse 20UPGMC2291234
Container:
    atlas_project = uEnumByteString.new(b'20', 'atlas_detector') (total 14)
    system_code = uEnumByteString.new(b'U', 'phaseII_upgrade') (total 15)
    project_code = uEnumByteString.new(b'P', 'pixel') (total 5)
    subproject_code = uEnumByteString.new(b'G', 'pixel_general') (total 13)
    component_code = uEnumByteString.new(b'MC', 'Module_carrier') (total 14)
    identifier = Container:
        module_type = uEnumByteString.new(b'2', 'Linear_triplet_module_carrier') (total 29)
        module_version = uEnumByteString.new(b'2', 'Quad_v2p1') (total 9)
        manufacturer = b'9' (total 1)
        number = b'1234' (total 4)


$ itksn parse 20UPGR90012345
Container:
    atlas_project = uEnumByteString.new(b'20', 'atlas_detector') (total 14)
    system_code = uEnumByteString.new(b'U', 'phaseII_upgrade') (total 15)
    project_code = uEnumByteString.new(b'P', 'pixel') (total 5)
    subproject_code = uEnumByteString.new(b'G', 'pixel_general') (total 13)
    component_code = uEnumByteString.new(b'R9', 'Digital_quad_module') (total 19)
    identifier = Container:
        FE_chip_version = uEnumByteString.new(b'0', 'RD53A') (total 5)
        PCB_manufacturer = uEnumByteString.new(b'0', 'Dummy') (total 5)
        number = b'12345' (total 5)


$ itksn parse 20UPGPD0012345
Container:
    atlas_project = uEnumByteString.new(b'20', 'atlas_detector') (total 14)
    system_code = uEnumByteString.new(b'U', 'phaseII_upgrade') (total 15)
    project_code = uEnumByteString.new(b'P', 'pixel') (total 5)
    subproject_code = uEnumByteString.new(b'G', 'pixel_general') (total 13)
    component_code = uEnumByteString.new(b'PD', 'Dual_PCB') (total 8)
    identifier = Container:
        FE_chip_version = uEnumByteString.new(b'0', 'RD53A') (total 5)
        PCB_manufacturer = uEnumByteString.new(b'0', 'Dummy') (total 5)
        number = b'12345' (total 5)


$ itksn parse 20UPGFW2123456
Container:
    atlas_project = uEnumByteString.new(b'20', 'atlas_detector') (total 14)
    system_code = uEnumByteString.new(b'U', 'phaseII_upgrade') (total 15)
    project_code = uEnumByteString.new(b'P', 'pixel') (total 5)
    subproject_code = uEnumByteString.new(b'G', 'pixel_general') (total 13)
    component_code = uEnumByteString.new(b'FW', 'FE_chip_wafer') (total 13)
    identifier = Container:
        number = b'2123456' (total 7)
        batch_number = 0
        batch = u'RD53A' (total 5)
        wafer = 102
        row = 12
        column = 0
```

If you want to, for example, build the serial number for a front-end chip hex,
you can do:

```python
import itksn

number = str(0x20098).zfill(7).encode()
obj = {
    "atlas_project": "atlas_detector",
    "system_code": "phaseII_upgrade",
    "project_code": "pixel",
    "subproject_code": "pixel_general",
    "component_code": "FE_chip",
    "identifier": {"number": number},
}

itksn.build(obj)  # b'20UPGFC0131224'
```

or even from python, one can parse

```python
import itksn

results = itksn.parse(b"20UPGR90012345")
assert results.atlas_project == "atlas_detector"
assert results.project_code == "pixel"
assert results.identifier.PCB_manufacturer == "Dummy"
```

or build

```python
import itksn

sn = itksn.build(
    {
        "atlas_project": "atlas_detector",
        "system_code": "phaseII_upgrade",
        "project_code": "pixel",
        "subproject_code": "pixel_general",
        "component_code": "Digital_quad_module",
        "identifier": {
            "FE_chip_version": "RD53A",
            "PCB_manufacturer": "Dummy",
            "number": b"12345",
        },
    }
)
assert sn == b"20UPGR90012345"
```

## Installation

In a fresh virtual environment, you can install from `PyPI`:

```
$ python -m pip install itksn
```

or from the main branch of the GitHub repository:

```
$ python -m pip install "git+https://github.com/kratsg/itksn.git"
```

The above is actually cloning and installing directly from the Git repository.

However, if you want to, you can of course also install it directly from the Git
repository "locally" by first cloning the repo and then from the top level of it
running

```
$ python -m pip install .
```

## Contributing

As this library is experimental contributions of all forms are welcome.

If you have ideas on how to improve the API or fix a bug please open an Issue.

You are of course also most welcome and encouraged to open PRs.

### Developing

To develop, install [pixi](https://pixi.sh) and clone the repo from GitHub

```
git clone git@github.com:kratsg/itksn.git
```

and you can use pixi for running tests/development, e.g.

```
pixi run test
pixi run -e py310 test
pixi run -e docs docs-serve
```

(Optional) Then setup the Git pre-commit hooks by running

```
pixi run pre-commit-install
```

## Acknowledgements

- [@matthefeickert](https://github.com/matthewfeickert)'s
  [heputilities](https://github.com/matthewfeickert/heputils) repository for a
  quick start

## References

- [Serial Number Specification for ITk pixels](https://edms.cern.ch/ui/#!master/navigator/document?D:100968451:100968451:subDocs)
- [Proposal for numbering scheme in the ITk, ATU-SYS-AM-0001](https://edms.cern.ch/document/1773411/1)
