# Changes

## 28 December 2026, references to Volume 1

- **5.1** describes how the XML and CBOR examples were encoded.
- **13.3 and 17.1** distinguish charge drawn in each operating state from energy measurements on an NB-IoT device.
- **14.1** gives the final configuration count of 985 out of 1,000 devices.
- **16.3** describes the probability of detecting a faulty release in the initial group.
- **20.1** identifies the three simulated sensors and both reference signals.

Only the introductory text of these exercises changed. The code, inputs, saved outputs, and reference results are unchanged. The six notebook checksums in `Chapters.csv` have been updated.

## 28 December 2026, corrections

The numbers printed in the book are unchanged.

- **Exercise 3.2:** the largest deviation is rounded in a way that also works if pandas uses the package Bottleneck, as in Google Colab. The cell stopped there before. The same construction was made safe in Exercises 6.2 and 7.1.
- **`check_run.py`:** one common version for all chapters. Values that may vary are now also compared with the other values of the same run: the thresholds and counts of Exercise 6.4 with the measured times, the search statistics of Exercise 15.1 with their limits, and the results of Exercise 23.4 with the number of weeks and the order of the models.
- **`scripts/run_notebooks.py`:** returns an error if a requested chapter has no notebook or more than one.
- **Notices:** the data set of Exercise 23.4 (John Hogue, CC BY 4.0) is listed in `THIRD_PARTY_NOTICES.txt`.
- **Instructions:** the README names the file with the complete comparison and the dependence of Exercise 23.4 on scikit-learn. The README files of the chapters warn that `campus.py` is written again in every run.
- **Notebooks:** uniform titles in Chapters 9 to 17, sources with DOI instead of bare numbers in Chapters 18, 20, and 24, no messages about the size of figure labels in Chapters 1 to 8.

## 28 December 2026

First public edition with 26 notebooks.
