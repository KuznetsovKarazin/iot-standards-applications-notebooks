# Internet of Things Standards and Applications

### Practical notebooks for students, instructors, and independent learners

**Oleksandr Kuznetsov · eCampus University, Italy**

The Python companion to *Internet of Things Standards and Applications*, a textbook in preparation for Morgan Kaufmann / Elsevier and the third volume of a series. **26 chapter notebooks with 104 exercises** lead from the standards of interoperability through the design, testing, and maintenance of a connected product to homes, buildings, factories, cities, transport, agriculture, and the environment.

The recommended route is **open → run → compare → modify → rerun → interpret**. The exercises run on an ordinary CPU and need no physical board. Read the assumptions in each notebook: most data are synthetic, and a simulated result is not a measurement in a real installation.

[Start with Chapter 1](notebooks/ch01-interoperability-practice.ipynb) · [List of chapters with checksums](Chapters.csv) · [Notebooks of Volume 1](https://github.com/KuznetsovKarazin/fundamentals-of-iot-notebooks)

## Start in Google Colab

1. Choose **Run** for a chapter in the table below. The same link is behind the QR code printed in the chapter.
2. Save a copy to your own Drive before editing. A standard CPU runtime is sufficient.
3. Choose **Runtime → Run all**. The first code cell downloads the input archive of the chapter from this repository, verifies its SHA-256, and installs missing packages.
4. Look at the last cell. It compares your results with the stored results of the book and prints how many fields differ. The complete list, with the expected and the obtained values, is in `runs/comparison.json`.
5. Save the folder `runs` before you close the session, because Colab deletes temporary files.

Colab chooses its own versions of Python and of the packages. The notebook reports versions that differ from the tested ones.

## Choose a learning track

The tracks are explained in Chapter 1 of the book. They are suggestions, and an instructor may assign selected sections when time is limited. Chapter 26 with topics for theses and projects can be combined with every track.

| Track | Weeks | Chapters | Prerequisites |
|:--|:--|:--|:--|
| Standards | 10 | 1–8 | Volume 1 |
| System Design | 12 | 1, 9–17 | Volume 1; Volume 2 useful |
| Applications | 10–12 | 1, 18–25 | Volume 1; statistics |
| Full Course | 24 | 1–25 | Volume 1 |
| One semester, three volumes | 15 | Vol. 1: sensors, networks, MQTT; Vol. 2: 1, 5, 9, 17, 20; Vol. 3: 1, 4, 5, 9, 10, 16 and one domain | Programming in Python |

## Explore the chapters

**Interoperability and standards:** 1–8 · **System design and implementation:** 9–17 · **Case studies and applications:** 18–25 · **Theses and projects:** 26

| Chapter | Topic | Notebook | Colab |
|:--|:--|:--:|:--:|
| 01 | Importance of Interoperability | [View](notebooks/ch01-interoperability-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch01-interoperability-practice.ipynb) |
| 02 | OneM2M Standard | [View](notebooks/ch02-onem2m-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch02-onem2m-practice.ipynb) |
| 03 | Open Connectivity Foundation (OCF) | [View](notebooks/ch03-ocf-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch03-ocf-practice.ipynb) |
| 04 | W3C Web of Things (WoT) | [View](notebooks/ch04-web-of-things-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch04-web-of-things-practice.ipynb) |
| 05 | Data Representation Formats | [View](notebooks/ch05-data-formats-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch05-data-formats-practice.ipynb) |
| 06 | Semantic Interoperability | [View](notebooks/ch06-semantics-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch06-semantics-practice.ipynb) |
| 07 | IoT Information Models | [View](notebooks/ch07-information-models-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch07-information-models-practice.ipynb) |
| 08 | Standards Integration | [View](notebooks/ch08-integration-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch08-integration-practice.ipynb) |
| 09 | Design Methodologies | [View](notebooks/ch09-design-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch09-design-practice.ipynb) |
| 10 | Requirements Engineering | [View](notebooks/ch10-requirements-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch10-requirements-practice.ipynb) |
| 11 | Software Architectures | [View](notebooks/ch11-architectures-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch11-architectures-practice.ipynb) |
| 12 | IoT Development Frameworks | [View](notebooks/ch12-frameworks-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch12-frameworks-practice.ipynb) |
| 13 | Embedded Device Programming | [View](notebooks/ch13-embedded-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch13-embedded-practice.ipynb) |
| 14 | Backend and Frontend Development | [View](notebooks/ch14-full-stack-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch14-full-stack-practice.ipynb) |
| 15 | Testing and Quality Assurance | [View](notebooks/ch15-testing-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch15-testing-practice.ipynb) |
| 16 | Device Lifecycle Management | [View](notebooks/ch16-lifecycle-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch16-lifecycle-practice.ipynb) |
| 17 | Sustainability and Energy Efficiency in IoT | [View](notebooks/ch17-sustainability-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch17-sustainability-practice.ipynb) |
| 18 | Smart Home Systems | [View](notebooks/ch18-smart-home-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch18-smart-home-practice.ipynb) |
| 19 | Building Automation | [View](notebooks/ch19-building-automation-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch19-building-automation-practice.ipynb) |
| 20 | Industry 4.0 Foundations | [View](notebooks/ch20-industry40-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch20-industry40-practice.ipynb) |
| 21 | Industrial IoT (IIoT) | [View](notebooks/ch21-iiot-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch21-iiot-practice.ipynb) |
| 22 | Smart Cities | [View](notebooks/ch22-smart-cities-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch22-smart-cities-practice.ipynb) |
| 23 | Intelligent Transportation | [View](notebooks/ch23-transportation-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch23-transportation-practice.ipynb) |
| 24 | IoT for Agriculture | [View](notebooks/ch24-agriculture-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch24-agriculture-practice.ipynb) |
| 25 | Environmental IoT | [View](notebooks/ch25-environmental-iot-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch25-environmental-iot-practice.ipynb) |
| 26 | Thesis and Capstone Project Topics | [View](notebooks/ch26-thesis-practice.ipynb) | [Run](https://colab.research.google.com/github/KuznetsovKarazin/iot-standards-applications-notebooks/blob/main/notebooks/ch26-thesis-practice.ipynb) |

## Run locally

The reference results were computed with Python 3.13 on Linux. For the complete Exercise 13.1 a C compiler (`gcc`) should be available; without it one comparison is skipped.

```bash
git clone https://github.com/KuznetsovKarazin/iot-standards-applications-notebooks.git
cd iot-standards-applications-notebooks
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook notebooks
```

In Windows PowerShell the environment is activated with `.venv\Scripts\Activate.ps1`.

Each notebook and its archive in `notebooks/assets/` form a pair; keep both and leave the archive zipped. The first code cell unpacks it into `notebooks/work/chNN_XXXXXXXX/`, where the last eight characters identify the edition of the archive. Your results are written to the folder `runs` in the same place.

## Check the results

The last cell of every notebook runs the program `check_run.py`, which compares all numbers with the reference results of the book (`reference/chNN_results.json`) at a relative tolerance of 10⁻⁹. The group `env` with the package versions is not compared. Measured run times in Chapters 4, 6, and 14 depend on the computer and are reported separately. The search statistics of the property tests in Exercise 15.1 may also vary. The boosting model of Exercise 23.4 depends slightly on the version of scikit-learn (book: 1.10.0); with another version its results are accepted only if they stay close to the reference and the order of the three models is unchanged. Values that follow from a measured time or from a random search are accepted only if they agree with the other values of the same run.

The notebooks were tested in December 2026 with the versions of `requirements.txt` on Linux and Windows, and with the package versions that Google Colab had installed at that time.

All notebooks can be executed and compared with one command:

```bash
python scripts/run_notebooks.py
```

A [workflow](.github/workflows/notebook-check.yml) does the same on Linux and Windows after a change of the notebooks.

## Repository contents

| Location | Purpose |
|:--|:--|
| [`notebooks/`](notebooks/) | One executed notebook per chapter |
| [`notebooks/assets/`](notebooks/assets/) | Input data, reference results, and checking programs of each chapter |
| [`Chapters.csv`](Chapters.csv) | Titles, paths, and SHA-256 checksums |
| [`requirements.txt`](requirements.txt) | Tested package versions |
| [`scripts/run_notebooks.py`](scripts/run_notebooks.py) | Execution and comparison of the notebooks |
| [`CHANGELOG.md`](CHANGELOG.md) | Changes of the notebooks |

## Cite and contribute

Please cite the textbook and the archived companion package on Zenodo: [doi:10.5281/zenodo.25714459](https://doi.org/10.5281/zenodo.25714459). Name the commit or release that you used. [`CITATION.cff`](CITATION.cff) contains the citation data of this repository.

A report about an error is welcome. It should contain the chapter, the failing cell, the versions of Python and of the packages, the complete message, and whether the notebook ran in Colab or locally.

## License

The code is covered by the [MIT License](LICENSE), and the instructional content by [CC BY-NC 4.0](CONTENT_LICENSE.md), unless a file states otherwise. The material of other authors in Chapters 4, 6, 7, and 23 keeps its own licenses, which are listed in [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt). The textbook itself is not part of this repository.
