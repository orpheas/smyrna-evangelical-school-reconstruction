# The Smyrna manuscripts

Research edition 03 · 18 December 2026 · Ευαγγελική Σχολή Σμύρνης

Open Smyrna.html locally. This offline catalogue contains 294 photograph previews. The companion Smyrna-evidence.pdf gathers the photograph of the two visitors with six pages from a pre-1922 publication. The project is for noncommercial research.

## The Joshua photographs in edition 03

In photograph 74079 the words *Φαραὼ ἐν φερνῇ* appear immediately above the siege. Greek Joshua 16:10 describes Pharaoh taking Gezer and giving it to his daughter as a dowry. Compare the mounted attack in [Vatican 746, fol. 459r](https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2/0575) and [Vatican 747, fol. 229v](https://digi.vatlib.it/view/MSS_Vat.gr.747/0391). Both images precede the petition about land in Manasseh. This identifies the episode with considerable confidence. Alignment with Vat. gr. 747 proposes Smyrna 232v; see the [folio anchors note](https://orpheas.github.io/smyrna-evangelical-school-reconstruction/field-notes/folio-anchors.html).

The [comparison table](data/joshua.csv) joins fourteen Bologna photographs to two Vatican witnesses. Five consecutive records, 74070–74074, warrant review of their passage or subject. Seven further images have blank source descriptions, and two earlier photographs anchor the sequence. Use **Joshua sequence** in the offline catalogue to compare the original wording, the proposed subject and details supporting each reading. Four intervening entries record scenes in the comparison manuscripts. Their order follows Strzygowski’s 1899 table on p. 118, rows 28, 29, 30 and 32. Row 31 occurs in the Joshua Roll alone among the surviving witnesses tabulated there.

The Italian note on mount 300 mentions a gap of five numbers. A leaf was already missing between Smyrna 228 and 229 when Strzygowski wrote. Neither witness establishes an exact mapping from the numbers to the lost scenes. The unnumbered photograph 74081 remains a candidate for 228v. The 1877 catalogue gap at printed pages 6–7 also remains open. The [Crete catalogue record](https://anemi.lib.uoc.gr/metadata/4/9/1/metadata-265-0000263.tkl) is a lead for checking the opening of A-04. Google Books also identifies a [separate Sapienza copy digitized in 2017](https://books.google.com/books?id=DqM5A84smWYC). Its bibliographic record confirms the copy exists. The images of printed pages 6–7 still need inspection.

The [comparison sources](data/joshua_sources.csv) give viewer links for 26 folio sides and checksums for the consulted previews. The Vatican links open the library's own viewer. For the history of the Smyrna prints, see [Giulia Calanna, pp. 110–112](https://intreccidarte.unibo.it/article/view/3975). Calanna identifies a second line of evidence in Paul Buberl’s Vienna negatives, marked with Smyrna folio numbers. A legible print or labelled negative from that series would allow a direct test of the proposed placement.

## What this edition reconstructs

[Papadopoulos-Kerameus, Smyrna 1877](https://archive.org/details/katalogostnchei00biblgoog) describes the Evangelical School manuscripts in three sequences, A (40), B (75) and Γ (28). The December 1876 preface states 140 manuscripts. The main catalogue ends at 143 before the appendix on other holdings. One entry can include several volumes. The discrepancy remains open. This inventory does not measure total holdings or survival in 1922.

The Harvard scan skips printed pages 6–7 and repeats 22–31. A second scan, the University of Crete copy in [Anemi](https://anemi.lib.uoc.gr/metadata/4/9/1/metadata-265-0000263.tkl), has pages 6–7: A-04 is a 16th-century volume of 347 leaves, which Pinakes dates to the 17th century. B-36 and B-42 have duplicate parenthetical serials. The nine records outside this Pinakes export include French, Italian, Latin and Slavonic material. Index scope may explain the pattern. No new Diktyon identifiers were assigned. S.N. remains a separate unnumbered record. The English descriptions are selective summaries, with historic attributions subject to revision.

## Findings and checks

We compared visible inscriptions and scenes with Ghent’s Database of Byzantine Book Epigrams. Edition 01 proposed seven links. Edition 02 retains six, adds 38 and withdraws one. The withdrawn 109r verse has since been read on 73989, mount 202. The resulting 44 proposals concern 40 photographs and 44 of 53 A-01 occurrences. Strong means the words and subject support the association. Probable signals an incomplete reading. These judgments await independent review. An uncertain folio is distinct from an uncertain identification.

- Bologna 74033 bears the opening of the verse about vows, DBBE 26869, despite a source description about Midian. Compare plate 1025.
- Mount 230 links to DBBE 26855, which supplies no folio. The adjacent matches point to 161v and 163v. The surrounding text includes Numbers 15.39–40. Buberl’s Vienna negative places the photograph, 74015, on 162r, and check.py tests that this lies between them. Ghent’s own location stays empty in epigrams.csv.
- The previous assignment of 73975 to 109r reverses two subsequent locations. Paul Buberl’s Vienna negative labelled 95v shows this photograph. Reinspection did not confirm the words. The verse is written beside Moses on 73989, mount 202, with Ghent’s line breaks. The order script tests all pairs with readable mount and folio numbers. Consistency cannot establish identity.
- In B-08, corrected page 161 carries manuscript number 163. Strzygowski prints the seventh verse on p. 56. Plate XXV cuts it off, but a Gabriel Millet photograph at Princeton's Index of Medieval Art ([record 52260](https://ima.princeton.edu/digital-image-collections/view/52260)) shows it: it begins Ἄ(γ)ει κυβερν… and ends in …νη, as Strzygowski reads it. [DBBE 26922](https://dbbe.ugent.be/occurrences/26922) and [the critical text](https://dbbe.ugent.be/types/7396) record different levels of evidence. This reading is already in scholarship.

## Files and joins

- catalogue.csv follows the 143 shelfmarks in the main printed sequence. Position is a counting aid. Printed serial preserves numerals as read, with a blank where the heading is missing. Start page uses the Pinakes reference where available. Evidence page is the printed page used for the short description. PDF page counts the cover sheet as page 1. Scan links open the remote file. The same PDF is included beside this project.
- review.csv holds an editorial reading for each blank Bologna description. A missing mount is left blank. links.csv can assign two separate mounts to one photo. withdrawn.csv preserves the old rejected match.
- verse_pages.csv connects eight Γ-02 DBBE openings to printed pages 50–54. Ghent cites that same catalogue as its source. These links trace dependence.
- references.csv records hashes for both primary PDFs and 63 DBBE occurrence records. plate_citations.csv gives 51 pointers to Weitzmann and Bernabò in the DBBE records. Plate numbers come from metadata. The 1999 plates still need direct comparison. The 1899 plates in the evidence PDF were inspected separately.
- vienna.csv lists Paul Buberl's 44 negatives at the Austrian National Library with their catalogued folio, record and preview links. Folio corrects a catalogue slip where the content and record order require it. Handle and note record a match to a Bologna photograph.
- b08_pages.csv maps manuscript numbers to corrected page numbers from Strzygowski p. 3. No conversion to folios is implied.

- inventory.csv contains the Pinakes bibliography and collection crosswalk. The source label and cross-reference notes are preserved. Page ranges are text.
- profiles.csv adds sourced summaries on diktyon. Titles are editorial descriptions.
- epigrams.csv links to DBBE occurrences via diktyon. Incipits are the opening words shown on the three Ghent manuscript pages, with marks of uncertainty. DBBE location notes are preserved separately. DBBE index entries can contain broken words and abbreviations.
- bologna.csv uses the exact title filter in tools/fetch_bologna.py. The IIIF manifest links use the DSpace convention for enabled records. The 294 image requests were checked: 102 in edition 03, 190 more added for the comparison with the Vienna negatives, and two that the image server first refused. tools/collect.py verified the licence and manifest title of each. That covers every Bologna record. 73934 and 73936 returned no file at first and were added on 20 December 2026; their captions read ἡ τῆς Ἄγαρ ἐκδίωξις and, for the well, …πρὸς Ἀβιμέλεχ περὶ τοῦ φρέατος. The title and description are kept separate from interpretive fields. All rows here concern A-01 according to Bologna.
- plates.csv joins by uuid and gives the server image URL and digest for each JPEG. Each image filename uses the matching uuid.
- links.csv connects occurrence to handle. leads.csv stores unconfirmed observations by handle. source_hashes.csv lists the Pinakes and Ghent input URLs and checksums for this run.
- smyrna.sqlite includes the CSV tables and the folio_index and historical_index views. The database and HTML are generated from the CSVs. Edit the CSVs first.

Example queries for SQLite or DuckDB with the SQLite extension

```sql
SELECT shelfmark, folio, incipit, status, photo_url, verse_url
FROM folio_index WHERE folio='159r' AND shelfmark='A-01';

SELECT handle, reference, url FROM bologna
WHERE description='' ORDER BY handle;

SELECT shelfmark, title, evidence_page, pdf_page
FROM historical_index WHERE pinakes IS NULL;
```

## Rebuild and verify

Run from the extracted project directory with Python 3.10 or later. No network or third-party packages are needed for the two main commands.

```sh
python tools/check.py
python tools/order.py
python tools/build.py
```

The check command regenerates smyrna.sqlite. It checks unique IDs, image checksums, source license metadata, counts and join keys. The build command generates Smyrna.html. UI checks are available via python tools/test_ui.py with Playwright and its Chromium browser installed. Use CHROMIUM_PATH for a locally installed executable.

To refresh external metadata in a separate directory, run python tools/fetch_bologna.py --out review --cache review/cache. Compare review/bologna_details.csv with data/bologna.csv before updating. For Pinakes and Ghent, obtain the five public HTML pages in data/source_hashes.csv and save them under the listed relative paths within a fresh input directory. Use python tools/extract.py input review with beautifulsoup4 installed. The original source sites may be unavailable or change their schemas. Do not copy challenge pages into the dataset. Check counts when changing the historical baseline in check.py. Preserve past exports.

The optional citations.py needs Beautiful Soup 4 and cached HTML named by occurrence number. It verifies source hashes before extracting references. The optional evidence.py needs PyMuPDF, ReportLab, DejaVu fonts and the full 1899 PDF at the URL in references.csv. Run python tools/evidence.py /path/to/1899.pdf. Its output goes beside the project directory. collect.py can add Bologna previews by handle suffix, retaining the existing manifest rows.

## Next investigation

1. Find a securely labelled print of 228v. The two Vatican copies (linked from photo 74081) show the same subject with different framing and writing. The Princeton Index describes 74081 as the second illustration on 228v, after the audience on mount 294, which it also puts on 228v (Strzygowski’s table reads 228r). The numbers 295–299, “missing in the codex” by the note on 74070, belong to the leaf lost between 228 and 229.
2. Pages 6–7 are now read from the Anemi copy. Check the different leaf counts for A-01 (261 in 1877, 262 in 1899); Strzygowski also counts 395 miniatures, against Hesseling’s 334. For B-08, Stephan-Kaissis (note 8) points to Bernabò 1998 for the surviving photographs and to Demus 1976, pp. 237–38, for Paul Buberl's set. The Millet set at Princeton (29 prints, `data/millet.csv`; the collection's location filter for the Evangelical School of Smyrna returns exactly these, and Princeton's other photograph collections list no Smyrna location) shows the final line of DBBE 26922; a full-resolution print would let it be read whole. Two of its prints (52244, 52248) are photographs of Strzygowski's plates I and III, captions included. The others are photographs of the manuscript, and 12 of their pages (5, 11, 12, 14, 28, 75, 91, 94, 156, 167, 176, 177) appear on none of his 30 Physiologus and Cosmas plates. The ÖNB catalogue lists no Buberl photographs of the Physiologus: "Smyrna Buberl" returns exactly the 44 Octateuch negatives (NB 101.995 to 102.042 - B, the shelfmark search confirmed on 102.042), and searches for the Physiologus, for Cosmas and for NB 102.043 find nothing. Demus 1976, pp. 237–38, is the next place to learn where Buberl's Physiologus set went.
3. Settle the folios the Vienna negatives leave open. 40 of the 44 negatives are matched to Bologna photographs. Two labels, 71v and 72r, show the same miniature; Vat. gr. 747 and Hesseling (via the Princeton Index) make it 72r. The label of the negative catalogued as 6r is cut off after “Sm 6”; Hesseling has Moses and Jethro parting on 66r, which is now entered. Strzygowski’s statement that the Moses cycle starts at fol. 64 (p. 116) agrees, and his 78v–81v for the Exodus agrees with Vienna’s 79r and 80r. Hesseling has the boils on 74v and the departure on 79v, where the unprimed labels were read as 74r and 79r, and the sabbath-breaker on 162v, where the catalogue has 162r; these sides remain open. The Index is a less reliable guide to sides where labels exist: it reverses 30r and 30v against the negative marked S.30v, gives 224v for Joshua and the angel where three sources give 224r, and 233r for Pharaoh at Gezer, marked Sm 232v. Four negatives have no Bologna match: 233v, and 242r, 243r and 260r from Judges and Ruth, books Bologna does not cover.
4. Reconcile physical prints, mounts, digital objects and scenes separately. mounts.csv now records the pencilled number on all 152 mounted photographs (144–310). The 21 Vienna folios among them run in mount order. Ten numbers have no photograph: 211, 286–287, 290–291 and 295–299, the last group missing in the codex. hesseling.csv records nine Hesseling numbers that Kominko cites with folios. strzygowski.csv records the 1899 plate labels: 73885 is 18r (Enoch, plate XXXIV) and 74009 is 158r (plate XL.1). Bologna’s Genesis records run in codex order in two blocks, so with the mounts 48 folios bound 245 other photographs. 73945 is the opening miniature that Strzygowski describes, above the red list of the eight books; his plate XXXI reproduces it as fol. 2r. The Princeton Index of Medieval Art gives the folio, subject and plate of all 334 Hesseling illustrations in 257 records (`data/princeton_index.csv`). They agree with Strzygowski’s plate labels and with Kominko except for the flies (74r, not 82r) and ill. 194 (99v, not 100r). `data/index_matches.csv` matches each of the 294 photographs to the Index page that describes its scene; three damaged Genesis photographs are matched by the Index's own images (each record shows Hesseling's plates; 332 images, counted in the `images` column). In Bologna’s order the pages run forward except among the damaged Creation prints (73870 is 11v), at the 30r/30v reversal, Bologna’s own order around 37v–38v, and leaf 227, which Strzygowski calls misbound. The mount numbers are a separate count: each change in their offset from Hesseling’s numbers falls at a suffix, a double number, a number with no print, the unnumbered 74081 or a photograph of two illustrations. Of the missing mounts, 286–287 are 227v, 290–291 two of the Ai scenes on 226v, and 295–299 the lost leaf; 211 marks no lost picture. Only one page Hesseling reproduced up to 233r has no Bologna photograph: 227v, a single strip that suits the double number 286–287. The Index's images also cover 24 pages beyond the last mount, including Judges and Ruth. See [Calanna on 329 prints](https://intreccidarte.unibo.it/article/view/3975).

## Attribution and use

For noncommercial research. Unedited 800-pixel IIIF previews from the University of Bologna, AMS Historica, Fondazione Federico Zeri, Constantinopolitan workshop, contributor recorded as “Eisle, Robert” in Bologna. Bologna marks these records [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Use the item-specific attribution and link in bologna.csv. The title, caption and provider fields reproduce source spellings. Pinakes, IRHT–CNRS, supplies catalogue references. The Database of Byzantine Book Epigrams, Ghent University, supplies the opening words, occurrence and manuscript IDs and folio references. Source URLs are included per record. Each institution’s terms apply to its materials. No blanket redistribution license is asserted.


The evidence sheets reproduce pages from Josef Strzygowski, Der Bilderkreis des griechischen Physiologus des Kosmas Indikopleustes und Oktateuch nach Handschriften der Bibliothek zu Smyrna, Leipzig, B.G. Teubner, 1899. ETH-Bibliothek Zürich, Rar 44134, [e-rara](https://doi.org/10.3931/e-rara-142672), Public Domain Mark. The 1877 facsimile comes from Harvard University, digitized by Google and preserved by the Internet Archive. DBBE occurrence records are licensed CC BY 4.0. Credit Ghent’s editors as specified on each linked record.
