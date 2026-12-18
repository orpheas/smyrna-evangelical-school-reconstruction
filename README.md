# Reconstructing the Evangelical School of Smyrna

**Ευαγγελική Σχολή Σμύρνης** · Research edition 02 · 16 December 2026

This project brings together a nineteenth-century catalogue, photographs and Greek verse inscriptions to reconstruct the manuscript collection of the Evangelical School of Smyrna. It distinguishes historical descriptions, modern catalogue records and proposed identifications.

## Explore the collection

- Download [Smyrna.html](smyrna/Smyrna.html) and open it locally to search the catalogue and view 102 embedded photograph previews.
- Read [Smyrna-evidence.pdf](Smyrna-evidence.pdf) for a proposed identification of the two visitors before Joshua and comparisons with an 1899 study.
- Consult [Smyrna-1877.pdf](Smyrna-1877.pdf) for the original catalogue digitized from the Harvard copy.
- See the [research notes and rebuild guide](smyrna/README.md) for attribution, open questions, data definitions and reproducibility.

## Research data

| Dataset | Coverage |
| --- | --- |
| [1877 inventory](smyrna/data/catalogue.csv) | 143 numbered entries with short English descriptions |
| [Bologna records](smyrna/data/bologna.csv) | 294 photographs indexed |
| [Editorial observations](smyrna/data/review.csv) | 36 records with blank source descriptions |
| [Photograph and verse comparisons](smyrna/data/links.csv) | 44 proposed links across 40 photographs |
| [Research database](smyrna/smyrna.sqlite) | SQLite tables and views |

The catalogue covers the main 1877 manuscript sequence. The total holdings in 1922 remain unknown. Proposed matches await independent review.

## Verify and rebuild

From the repository root, run these commands with Python 3.10 or later.

```sh
cd smyrna
python tools/check.py
python tools/order.py
python tools/build.py
```

## Attribution

For noncommercial research. Photograph previews from the University of Bologna, Fondazione Federico Zeri, via AMS Historica are licensed [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The Database of Byzantine Book Epigrams at Ghent University supplies verse data. Pinakes at IRHT–CNRS supplies manuscript references. See [attribution and use](smyrna/README.md#attribution-and-use) for sources and terms applicable to each collection.
