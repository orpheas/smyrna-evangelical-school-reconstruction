# Reconstructing the Evangelical School of Smyrna

**Ευαγγελική Σχολή Σμύρνης** · Research edition 03 · 18 December 2026

This project brings together a nineteenth-century catalogue, photographs and Greek verse inscriptions to reconstruct the manuscript collection of the Evangelical School of Smyrna. It distinguishes historical descriptions, modern catalogue records and proposed identifications.

[Browse the public catalogue](https://orpheas.github.io/smyrna-evangelical-school-reconstruction/).

## Research note · 19 December 2026

Bologna photograph 74062 preserves two scenes on the lower register of Smyrna A-01, folio 224r. The [illustrated note](https://orpheas.github.io/smyrna-evangelical-school-reconstruction/field-notes/folio-224r.html) compares the full photograph with a folio-labelled reproduction, identifies five Zeri inventory numbers and revisits the unnumbered photograph 74081.

## Research note · Folio anchors

Strzygowski’s plate XXXII labels three Smyrna miniatures that match Bologna photographs: 73862 (4v, day and night), 73868 (8v, creation of Adam) and 73869 (9r, Adam rises). The lead placing the firmament, 73863, on 4v is corrected. In Joshua, the 1899 table and Ghent’s verses for 234r–234v both put Smyrna three leaves ahead of Vat. gr. 747 across leaves 229–234. That alignment proposes folios 229r–233r for mounts 300–310, including 232v for the capture of Gezer (74079) and 233r for the daughters of Zelophehad (74080). Paul Buberl's labelled 1908 negatives in Vienna confirm 229r (74070), 229v (74073) and 232v (74079), and the Vienna catalogue places the Numbers 15 stoning (74015) on 162r, though Hesseling and Ouspensky both give 162v. Image matching and comparison by eye give Vienna folios to 40 of the 44 negatives, including 225r for 74063, which Bologna captions as the fall of Jericho, and 95v for the withdrawn match 73975. It also corrects the Vienna catalogue’s 55r to 55v and its 6r to a leaf in the 60s. Vat. gr. 747 makes 72r the likelier folio for the miniature photographed under both 71v and 72r. The plague captions correct three Bologna descriptions: 74091 is the boils, 74092 the hail and 74095 the request for gold and silver vessels. Strzygowski’s plates place 73881 on 16r, 73892 on 21v and 73894 on 22v. The remaining four negatives include three of the Judges and Ruth miniatures; the Princeton Index shows Hesseling's plates of all 16 Judges and Ruth pages he reproduced. Fyodor Ouspensky’s 1907 concordance of the Smyrna, Seraglio and Vatopedi miniatures gives Smyrna folios for 362 of 394 subjects, independently of Hesseling. It confirms 224r and 79r against the Index, and 162v against the Vienna catalogue. It also quotes the note on fol. 262, which dates the book’s dedication to the church of St Nikon “Metanoeite” to 1260. The 44 negatives are listed in [vienna.csv](smyrna/data/vienna.csv). See the [illustrated note](https://orpheas.github.io/smyrna-evangelical-school-reconstruction/field-notes/folio-anchors.html).

## The Joshua photographs in edition 03

In photograph 74079 the words *Φαραὼ ἐν φερνῇ* appear immediately above the siege. Greek Joshua 16:10 describes Pharaoh taking Gezer and giving it to his daughter as a dowry. Compare the mounted attack in [Vatican 746, fol. 459r](https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2/0575) and [Vatican 747, fol. 229v](https://digi.vatlib.it/view/MSS_Vat.gr.747/0391). Both images precede the petition about land in Manasseh. This identifies the episode with considerable confidence. Alignment with Vat. gr. 747 proposes Smyrna 232v; see the [folio anchors note](https://orpheas.github.io/smyrna-evangelical-school-reconstruction/field-notes/folio-anchors.html).

The [comparison table](smyrna/data/joshua.csv) joins fourteen Bologna photographs to two Vatican witnesses. Five consecutive records, 74070–74074, warrant review of their passage or subject. Seven further images have blank source descriptions, and two earlier photographs anchor the sequence. Use **Joshua sequence** in the offline catalogue to compare the original wording, the proposed subject and details supporting each reading. Four intervening entries record scenes in the comparison manuscripts. Their order follows Strzygowski’s 1899 table on p. 118, rows 28, 29, 30 and 32. Row 31 occurs in the Joshua Roll alone among the surviving witnesses tabulated there.

The Italian note on mount 300 mentions a gap of five numbers. A leaf was already missing between Smyrna 228 and 229 when Strzygowski wrote. Neither witness establishes an exact mapping from the numbers to the lost scenes. The unnumbered photograph 74081 remains a candidate for 228v. Printed pages 6–7 of the 1877 catalogue, missing from the Harvard scan, are present in the [Crete copy](https://anemi.lib.uoc.gr/metadata/4/9/1/metadata-265-0000263.tkl) and in the [Veria Public Library copy](https://medusa.libver.gr/iguana/iiif/3_8320/manifest) (37 images, pages 4–72 without a gap, CC BY 4.0).

The [comparison sources](smyrna/data/joshua_sources.csv) give viewer links for 26 folio sides and checksums for the consulted previews. The Vatican links open the library's own viewer. For the history of the Smyrna prints, see [Giulia Calanna, pp. 110–112](https://intreccidarte.unibo.it/article/view/3975). Calanna identifies a second line of evidence in Paul Buberl’s Vienna negatives, marked with Smyrna folio numbers. A legible print or labelled negative from that series would allow a direct test of the proposed placement.

## Explore the collection

- Download [Smyrna.html](smyrna/Smyrna.html) and open it locally to search the catalogue and view 294 embedded photograph previews.
- Read [Smyrna-evidence.pdf](Smyrna-evidence.pdf) for a proposed identification of the two visitors before Joshua and comparisons with an 1899 study.
- Consult [Smyrna-1877.pdf](Smyrna-1877.pdf) for the original catalogue digitized from the Harvard copy.
- The [University of Crete copy](https://anemi.lib.uoc.gr/metadata/4/9/1/metadata-265-0000263.tkl) in Anemi supplies printed pages 6–7, which the Harvard copy lacks.
- See the [research notes and rebuild guide](smyrna/README.md) for attribution, open questions, data definitions and reproducibility.

## Research data

| Dataset | Coverage |
| --- | --- |
| [1877 inventory](smyrna/data/catalogue.csv) | 143 numbered entries with short English descriptions |
| [Bologna records](smyrna/data/bologna.csv) | 294 photographs indexed |
| [Editorial observations](smyrna/data/review.csv) | 36 records with blank source descriptions |
| [Photograph and verse comparisons](smyrna/data/links.csv) | 45 proposed links across 41 photographs |
| [Vienna negatives](smyrna/data/vienna.csv) | 44 labelled 1908 negatives, 40 matched to Bologna photographs |
| [Mount numbers](smyrna/data/mounts.csv) | Pencilled numbers on 152 mounted Bologna photographs, 144–310, in codex order |
| [Hesseling numbers](smyrna/data/hesseling.csv) | 13 illustration numbers from Hesseling 1909, as cited by Kominko 2013, with the photographs they match |
| [Strzygowski plates](smyrna/data/strzygowski.csv) | Ten folio-labelled miniatures on his 1899 plates, nine matched to Bologna photographs |
| [Millet photographs](smyrna/data/millet.csv) | 29 Gabriel Millet prints of the Physiologus (B-08) at Princeton, by page; one shows the verse line that plate XXV cuts off |
| [Princeton Index records](smyrna/data/princeton_index.csv) | 257 Index of Medieval Art records of the Octateuch, giving a folio for each of Hesseling's 334 illustrations |
| [Index matches](smyrna/data/index_matches.csv) | Each of the 294 Bologna photographs matched by subject to the Index page that shows its scene |
| [A-04 menologion](smyrna/data/a04_menologion.csv) | The 58 commemorations, September to December, of the menologion A-04 as Ehrhard reconstructs them from the 1877 description; 16 draw on Symeon Metaphrastes |
| [Rahlfs 1914](smyrna/data/rahlfs.csv) | The two Smyrna books in Rahlfs’s register of Greek Old Testament manuscripts: A-01, the Octateuch catena, as 716, and A-31, Niketas’s catena on Job, as 717 |
| [Recovered texts](smyrna/data/texts.csv) | Greek texts of eleven manuscripts, transcribed from the catalogue of 1877 and from Smyrna newspapers and journals of 1874 to 1877: fourteen poems, seven lists of bishoprics, a short chronicle, an eyewitness note on the massacre at Tripolitsa in 1770, a patriarch’s letter, another’s notes on his exile, two prefaces, an epilogue, scribes’ notes and two chapters on the walking dead |
| [Gifts](smyrna/data/gifts.csv) | The 23 manuscripts given to the library in 1875–78, with donors and matching catalogue entries |
| [Plato’s Gorgias](smyrna/data/gorgias.csv) | Telling readings of the lost Smyrna copy beside Paris gr. 2953 and Vat. gr. 933 |
| [Early reports](smyrna/data/witnesses.csv) | Printed reports of single manuscripts, mostly before 1900: Pococke (1745), Theotokis (1772) and Schuyler (1878) on the Octateuch, Papadopoulos-Kerameus (1876) on A-01, B-42 and B-49, the footnotes of the 1877 catalogue on eleven books whose texts were printed or discussed elsewhere, Philipp Meyer (1886) and Lipsius (1890) on the apocrypha in A-04, Krumbacher (1897) on B-09, Kehrer (1909) with a photograph of the B-08 Nativity by G. Weber, Reil (1910) on the accents of Γ-01, and Demus (1976) on the Vienna and Paris negatives of B-08 |
| [Vienna card index](smyrna/data/vienna_cards.csv) | The Austrian National Library’s cards for its Smyrna negatives: 52 of the Octateuch and 65 of B-08, with the page each shows where known |
| [Bernabò 1998](smyrna/data/bernabo_b08.csv) | The 89 photographs of B-08 in Bernabò’s book, with the page each shows, the photographer and the Vienna and Paris negative numbers; facts only, no pictures |
| [Redin 1916](smyrna/data/redin_b08.csv) | The ten miniatures of B-08 printed in Redin’s Russian book on Kosmas, with the scan page of each; [redin_texts.csv](smyrna/data/redin_texts.csv) gives his descriptions of 23 pages, with colours and Greek captions |
| [Demus 1976](smyrna/data/demus_b08.csv) | Every miniature of the Physiologus–Kosmas book (B-08), with Strzygowski’s plates and the negative numbers of the Paris photographs (Hautes Études, H. 752–774) and of Buberl’s Vienna photographs (NB 102.043–102.107) |
| [Lost leaves of the Octateuch](smyrna/data/lost_a01.csv) | The five leaves already missing before 1922, after Lowden (1992), with the matching pages of Vat. gr. 747 and the ten pictures there |
| [Weitzmann photographs](smyrna/data/weitzmann.csv) | The pages of the Octateuch and the Physiologus (B-08) in Kurt Weitzmann’s photographs, from the guide to the copies at Dumbarton Oaks; not online |
| [Courtauld prints](smyrna/data/courtauld.csv) | The 93 mounted pictures of the Octateuch that the Courtauld’s Conway Library (London) shows online at high resolution, with the page each belongs to; 17 show pictures that Bologna lacks and are shown on this site (CC BY-NC), the rest are linked |
| [Octateuch coverage](smyrna/data/coverage_a01.csv) | Every page of the Octateuch (A-01) with a miniature, matched across Ouspensky’s 1907 concordance, Hesseling’s 1909 illustrations (via the Princeton Index), the Bologna prints, the Vienna negatives, Strzygowski’s plates and single prints. Generated by `smyrna/tools/coverage.py`. Every page has a known photograph; with the pages checked against the prints ([coverage_review.csv](smyrna/data/coverage_review.csv)) and the prints placed on another page than the Index’s by their captions and text, by Ouspensky’s descriptions and by Hesseling’s own list of his plates ([a01_placements.csv](smyrna/data/a01_placements.csv)), 3 of Ouspensky’s 362 scenes have none: the Joshua 10:12–27 pictures he lists on 229r, which probably stood on a leaf already lost. One more, no. 232 (Leviticus 11), is in his table, but his text says the Smyrna codex lacks it. All eight books are compared scene by scene: 324 scenes are in Bologna prints and 34 only in Hesseling’s plates. See [genesis_scenes.csv](smyrna/data/genesis_scenes.csv), [exodus_scenes.csv](smyrna/data/exodus_scenes.csv), [leviticus_scenes.csv](smyrna/data/leviticus_scenes.csv), [numbers_scenes.csv](smyrna/data/numbers_scenes.csv), [deuteronomy_scenes.csv](smyrna/data/deuteronomy_scenes.csv), [joshua_scenes.csv](smyrna/data/joshua_scenes.csv), [judges_scenes.csv](smyrna/data/judges_scenes.csv) and [ruth_scenes.csv](smyrna/data/ruth_scenes.csv). |
| [Zeri inventory](smyrna/data/zeri_inventory.csv) | Five Fototeca Zeri inventory numbers from Calanna 2013, four matched to Bologna records and mounts; inventory numbers run in print order with the mount numbers (booklet XIII: mounts 210–229, inventory 4363–4380) |
| [INTF Liste](smyrna/data/liste.csv) | The three Gospel books that Münster’s Liste registers for the school, Γ-01, Γ-02 and Γ-05, as Gregory–Aland 1257–1259, with von Soden’s numbers and the 1908 shelfmarks from Gregory; the fourth, Γ-28, has no number |
| [Ouspensky 1907](smyrna/data/ouspensky.csv) | The 394 rows of Ouspensky’s table of the Smyrna, Seraglio and Vatopedi miniatures, with the Smyrna folio of 362 |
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

For noncommercial research. Photograph previews from the University of Bologna, Fondazione Federico Zeri, via AMS Historica are licensed [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The lithograph of the lost Gorgias manuscript is from the Veria Public Library, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), cropped. The Database of Byzantine Book Epigrams at Ghent University supplies verse data. Pinakes at IRHT–CNRS supplies manuscript references. See [attribution and use](smyrna/README.md#attribution-and-use) for sources and terms applicable to each collection.

## Website

The static website is in `docs/`. Open the site to browse edition 03, compare the Joshua photographs and download the two source PDFs. The web edition loads images as needed. The self-contained HTML remains available for offline use.

To rebuild from the source data, run `python smyrna/tools/build.py` followed by `python smyrna/tools/build_site.py` from the repository root. Commit the regenerated files with the source changes. For GitHub Pages, the publishing source can be `main`, folder `/docs`. For Cloudflare Pages Git integration, select `main`, leave the build command empty and set the output directory to `docs`.
