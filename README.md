# Thailand Geography JSON Filter

This Python project allows you to filter geographic data from Thailand by **province, district, subdistrict, or postal code**. By default, it extracts **Bangkok**, but it supports both English and Thai names.

## Data Source

The geographic data used in this project is sourced from the [Thailand Geography JSON](https://github.com/thailand-geography-data/thailand-geography-json) repository.

* Current `geography.json` in this repo is based on **commit [`c76e019`](https://github.com/thailand-geography-data/thailand-geography-json/commit/c76e019)** of the original repo.
* The file was **minified** by me for convenience and smaller file size.

## Features

* Filter data by **province**, **district**, **subdistrict**, or **postal code**.
* Supports **English and Thai names** for textual filters.
* Outputs **minified JSON** with readable Thai characters (`ensure_ascii=False`).
* Single versatile script (`filter_geography.py`) for all filter types.

## Requirements

* Python 3.x

## Usage

1. Clone the repository:

```bash
git clone https://github.com/ttwrpz/thailand-geography-filter.git
cd thailand-geography-filter
```

2. The repo already includes `geography.json` (from commit `c76e019` of the original repo).
   If you want the full version or a newer dataset, get it from [Thailand Geography JSON](https://github.com/thailand-geography-data/thailand-geography-json).

3. Run the Python script to filter data:

```bash
python filter_geography.py
```

### Examples

#### 1. Filter by Province (Default Bangkok)

```python
from filter_geography import filter_geography

# English
filter_geography("geography.json", "bangkok.json", "province", "Bangkok")

# Thai
filter_geography("geography.json", "bangkok_th.json", "province", "กรุงเทพมหานคร")
```

#### 2. Filter by District

```python
from filter_geography import filter_geography

# English
filter_geography("geography.json", "phra_nakhon.json", "district", "Phra Nakhon")

# Thai
filter_geography("geography.json", "phra_nakhon_th.json", "district", "พระนคร")
```

#### 3. Filter by Subdistrict

```python
from filter_geography import filter_geography

# English
filter_geography("geography.json", "phra_borom_maha_ratchawang.json", "subdistrict", "Phra Borom Maha Ratchawang")

# Thai
filter_geography("geography.json", "phra_borom_maha_ratchawang_th.json", "subdistrict", "พระบรมมหาราชวัง")
```

#### 4. Filter by Postal Code

```python
from filter_geography import filter_geography

filter_geography("geography.json", "postal_10200.json", "postalCode", 10200)
```

All outputs are **minified JSON files** with readable Thai characters, ready to use in applications or APIs.

## Project Structure

```
thailand-geography-filter/
├── filter_geography.py       # Versatile filter script
├── geography.json            # Minified input JSON file (commit c76e019 of original repo)
├── examples/                 # Example filtered outputs
├── README.md                 # Documentation
├── LICENSE                   # MIT License
└── .gitignore                # Ignore temp files, venv, generated JSON, etc.
```

## License

The data is sourced from the [Thailand Geography JSON](https://github.com/thailand-geography-data/thailand-geography-json) repository (commit `c76e019`), which is publicly available.
The code in this repository is licensed under the MIT License.