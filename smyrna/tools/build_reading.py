"""Write the trial reading pages of the Smyrna Octateuch: leaves 5 and 6, three pages of Numbers, and Joshua 2."""
import html
import re

from check import read

GOOGLE = 'https://books.google.com/books?id=6yBVAAAAcAAJ&pg=PA'
GOOGLE_2 = 'https://books.google.com/books?id=FiNVAAAAcAAJ&pg=PA'
STYLE = '''*{box-sizing:border-box}body{max-width:72rem;margin:auto;padding:2rem 1.15rem 4rem;background:#faf7ef;color:#302b24;font:18px/1.6 Georgia,serif}nav,figcaption,.who,.key,label{font-family:system-ui,sans-serif;font-size:.86rem}h1{font-size:clamp(2rem,6vw,3.4rem);line-height:1.06;margin:.8rem 0}h2{font-size:1.55rem;line-height:1.23;margin:2.6rem 0 .6rem;border-top:1px solid #d6cebe;padding-top:1.4rem}h3{font-size:1rem;margin:0 0 .5rem}p{max-width:46rem}a{color:#733c22;text-underline-offset:.16em}figure{margin:1.2rem 0}figure img{max-width:100%;max-height:34rem;height:auto;display:block}figcaption{margin-top:.5rem}.leaf{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.2fr);gap:2.2rem;align-items:start}.leaf p{margin:.2rem 0 .7rem}.note{margin-bottom:1.5rem}.who{color:#5f574b;margin:0}.sum{font-style:italic}[lang=el]{font-family:"Palatino Linotype","Book Antiqua",Palatino,"Gentium Plus","Times New Roman",serif;line-height:1.75}p[lang=el]{font-size:1.06rem}.s{color:#1d1a16;font-weight:600}.l{color:#8f4a1f}.key{display:flex;flex-wrap:wrap;gap:.4rem 1.6rem;margin:1.2rem 0;padding:.8rem 1rem;background:#f1ebdc}.key [lang=el]{font-size:1rem}.only .l{opacity:.22}footer{margin-top:3rem;border-top:1px solid #d6cebe;padding-top:1rem;font-size:.9rem}@media(max-width:760px){.leaf{grid-template-columns:minmax(0,1fr);gap:1rem}}'''


def greek(text):
    """Words outside {} were read in a photograph; words inside come from the stand-in, Vat. gr. 747 (Leipzig where the column vat is empty)."""
    assert text.count('{') == text.count('}') and text.count('*') % 2 == 0
    out = []
    for piece in re.split(r'(\{[^{}]*\}|\*|/)', text):
        if piece == '*':
            out.append('<HEAD>')
        elif piece == '/':
            out.append('<br>')
        elif piece.startswith('{'):
            out.append('<span class="l">' + html.escape(piece[1:-1]) + '</span>')
        elif piece:
            out.append('<span class="s">' + html.escape(piece) + '</span>')
    parts = ''.join(out).split('<HEAD>')
    return ''.join(p if i % 2 == 0 else '<em>' + p + '</em>' for i, p in enumerate(parts))


def column_link(columns, joshua=False):
    first = int(columns.split('–')[0])
    return f'<a href="{GOOGLE_2 if joshua else GOOGLE}{first - (first + 1) % 2}">Leipzig {"vol. 2, " if joshua else ""}col. {columns}</a>'


def vatican_link(page):
    number = {'15r': '0024', '15v': '0025', '16r': '0026', '16v': '0027', '17r': '0028',
              '162r': '0275', '165v': '0281', '167v': '0285', '216v': '0365', '217r': '0366', '217v': '0367', '218r': '0368'}[page]
    return f'<a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/{number}">Vat. gr. 747, {page}</a> · '


def block(row):
    label = row['author'] if row['kind'] == 'Note' else 'Bible text'
    return (f'<div class="note"><p class="who"><b>{html.escape(label)}</b> · {vatican_link(row["vat"]) if row["vat"] else ""}{column_link(row["columns"], row["place"][:2] == "22")}</p>'
            f'<p class="sum">{html.escape(row["summary"])}</p><p lang="el">{greek(row["text"])}</p></div>')


def leaf(rows, place):
    here = [r for r in rows if r['place'] == place]
    bible, notes = (''.join(block(r) for r in here if r['kind'] == k) for k in ('Bible', 'Note'))
    return f'<div class="leaf"><section><h3>Bible text</h3>{bible}</section><section><h3>Notes</h3>{notes}</section></div>' if bible else notes


def figure(number, alt, caption):
    p = next(r for r in read('bologna') if r['handle'].endswith('/' + number))
    return (f'<figure><img src="images/{p["uuid"]}.jpg" alt="{alt}"><figcaption>{caption} '
            f'<a href="{p["url"]}">Bologna photograph {number}</a>, Fondazione Federico Zeri, '
            '<a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a>.</figcaption></figure>')


def reading_page():
    rows = read('reading_a01')
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reading leaf 5 of the Smyrna Octateuch · trial page</title>
<style>{STYLE}</style>
<nav><a href="./#octateuch/5r">Smyrna Octateuch, leaf 5</a> / Trial reading page</nav>
<main id="page"><h1>Reading leaf 5: Genesis 1:6–13</h1>
<p>The Smyrna Octateuch burned in 1922. This page puts together the text of one leaf, front and back: the words that can still be read in the photographs, and, where the photographs stop, the same passages from a close relative, manuscript Vat. gr. 747 in the Vatican Library.</p>
<div class="key"><span><span lang="el" class="s">Καὶ εἶπεν ὁ θεὸς</span> read in a photograph of the Smyrna page</span><span><span lang="el" class="l">Καὶ εἶπεν ὁ Θεὸς</span> taken from Vat. gr. 747, not seen in Smyrna</span><label><input type="checkbox" onchange="document.getElementById('page').classList.toggle('only',this.checked)"> Fade the Vatican text</label></div>
<p>The brown words are a stand-in. Vat. gr. 747 has the same kind of pictures and notes as the Smyrna book, and where both can be read on this leaf they nearly always agree. The Smyrna leaf may still have differed. We read the manuscript on the Vatican’s website, pages <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0024">15r</a>, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0025">15v</a> and <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0026">16r</a>. Until December 2026 this page used the edition printed in Leipzig in 1772; the links to it are kept beside each passage.</p>
<h2>Front of the leaf (5r)</h2>
{figure('73863', 'Bands of water and sky, with lines of Greek above and below.', 'The firmament between the waters. The print cuts off the right part of every line.')}
{leaf(rows, '5r')}
<p><b>The gaps fit.</b> Seven times a line on 5r runs on past the edge of the photograph. The words of Vat. gr. 747 that fill it come to between 52 and 64 letters every time. Leipzig did not fit everywhere: after <span lang="el">τὸ αὐτὸ</span> it has about 110 letters. Vat. gr. 747 and its relative <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.1/0027">Vat. gr. 746, page 22r</a>, leave out a Bible quotation there and begin a new note under the name of John (<span lang="el">Ἰωάννου</span>; 747 adds “Chrysostom”). If Smyrna had the same heading, that note went under Chrysostom’s name, not Severus’s as in Leipzig.</p>
<p><b>Where 747 differs from Leipzig.</b> Most differences are single words. The largest is in the note on the many heavens, where 747 and 746 have a sentence that Leipzig lacks: <span lang="el">διὰ τοῦτο τοίνυν οὕτως εἴρηται, οἱ οὐρανοὶ τῶν οὐρανῶν</span>, “this is why it says ‘the heavens of heavens’”. At the end of Basil’s note 747 has <span lang="el">ἀποδείξεις</span> (“proofs”) for Leipzig’s <span lang="el">ὑπολήψεις</span> (“opinions”).</p>
<h2>Between the two photographs</h2>
<p>The rest of 5r and the top of 5v are not in any photograph we know. These passages come next in Vat. gr. 747, after a long note by Gennadius that is not transcribed here. We cannot tell where one side ended and the other began.</p>
{leaf(rows, 'between')}
<h2>Back of the leaf (5v)</h2>
{figure('73864', 'Water flowing round a dark hill of plants, beside two blocks of Greek text.', 'Dry land and plants. This photograph shows almost the whole lower half of the page: Bible text on the left, notes on the right.')}
{leaf(rows, '5v')}
<p><b>What this side tells us.</b> Theotokis put two asterisks on notes that he added from printed books. Between Theodoret’s note on the gatherings and the end of the page (columns 27–28) he prints five such notes and five others. Smyrna has all five of the others and none of the additions. That supports leaving the asterisked notes out, as this page does.</p>
<p><b>Two of these notes are not by Basil.</b> Smyrna puts Basil’s name over the first, and Leipzig gives him the second as well. The modern edition, <a href="https://www.google.com/books/edition/_/tcGuxTO_KD0C?gbpv=1&bsq=%CF%83%CF%85%CF%83%CF%84%CE%AE%CE%BC%CE%B1%CF%84%CE%B1">Françoise Petit, <i>La Chaîne sur la Genèse</i> 1 (1991), pp. 42–44</a>, traces both to the Genesis commentary of Didymus the Blind. Petit could not identify the author of the short note numbered 18 (<span lang="el">ιη΄</span>).</p>
<p><b>Smyrna is sometimes closer to the other manuscripts than Leipzig is.</b> In Petit’s edition, as in Smyrna, the second Didymus note runs on without a break; Leipzig cuts it in two and puts the halves in different places. Smyrna also has the usual word order <span lang="el">κατὰ τόπους εἶναι</span>, where Leipzig has <span lang="el">εἶναι κατὰ τόπους</span>. Petit reports Leipzig’s order from one manuscript only, Patmos 216. She says that Leipzig was printed from a relative of that book: <a href="https://www.google.com/books/edition/_/tcGuxTO_KD0C?gbpv=1&bsq=Ath%C3%A8nes%2043">Athens, National Library 43</a>, of the 11th century, which she counts among the poorest copies of its kind. The words Leipzig lost on <a href="reading-leaf-6.html">leaf 6</a> are damaged in Patmos 216 too. Smyrna belongs to the same broad group, and Patmos 216 also numbers the short note 18, but in these two places Smyrna does not share the mistakes.</p>
<p>The Vatican manuscripts agree with Smyrna here. <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0026">Vat. gr. 747, page 16r</a>, has the same five notes in the same order. It gives the first to Basil, runs the second on without a break, numbers the short note 18, and has <span lang="el">κατὰ τόπους εἶναι</span>. <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.1/0029">Vat. gr. 746, page 23r</a>, also gives the first to Basil.</p>
<p>We could read only short extracts of Petit’s book in Google Books. We did not find the notes on the front of this leaf there. Athens 43 and Patmos 216 are listed by the French manuscript institute (IRHT), but we found no scan of either that is open to the public.</p>
<h2>Notes without a place</h2>
<p>Leipzig prints these on the same verses, but the photograph of 5r shows that they did not stand where Leipzig has them. They may have been elsewhere on the leaf, or missing from Smyrna. Vat. gr. 747 has all three. The one by Hippolytus comes first, on <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0024">page 15r</a>, before the notes on the firmament. On <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0025">page 15v</a> the one by Basil stands just before Severian’s note on the vault, and Chrysostom’s stands after the note on the many heavens.</p>
{leaf(rows, 'unplaced')}
<p>Five more notes without two asterisks on these verses are not transcribed here: Akakios, Theodoret and the long note of Gennadius on verse 6 (columns 19–23), and two by Basil on verse 8 (column 24). Vat. gr. 747 has at least those of Akakios and Gennadius.</p>
<p><a href="reading-leaf-6.html">Go on to leaf 6: Genesis 1:14–23</a></p>
<h2>Where else can the text be read?</h2>
<p>We looked at all 294 Octateuch photographs from Bologna to see how much text each one shows. They were taken for the pictures, so most show little of it: 110 have only clipped lines or captions, 135 have one or two lines, and 42 have three to nine. Seven show ten lines or more. One is 5v, above. Another is 6v, on the <a href="reading-leaf-6.html">page for leaf 6</a>, two are 220v and 221v, on the <a href="reading-joshua.html">page for Joshua 2</a>, and three are 158r, 161v and 163v, on the <a href="reading-numbers.html">page for Numbers</a>.</p>
<p><a href="reading-joshua.html">Go on to Joshua 2: Rahab and the two spies</a></p>
<footer><p>Both texts were read by eye from the scans: the Smyrna words from Bologna’s full-size photographs, the rest from the Vatican’s scans, with the <a href="https://books.google.com/books?id=6yBVAAAAcAAJ">Leipzig edition</a> as a guide to the abbreviations. Abbreviations are written out; capitals, punctuation, spelling of vowels and word breaks are regularised, and small slips are possible. In Basil’s note, 747 seems to write <span lang="el">σπείλου</span> for Leipzig’s <span lang="el">σπέκλου</span>, which we kept. Letters cut by the edge or too worn to read are given in brown. The author names on 5r are from Vat. gr. 747; on 5v the photograph names Basil and Theodoret itself, once each. Didymus’s name comes from Petit’s edition. The summaries are ours and are not translations.</p><p><a href="./">The Evangelical School of Smyrna</a> · <a href="https://github.com/orpheas/smyrna-evangelical-school-reconstruction">Project on GitHub</a></p></footer></main></html>
'''


def leaf_6_page():
    rows = read('reading_a01')
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reading leaf 6 of the Smyrna Octateuch · trial page</title>
<style>{STYLE}</style>
<nav><a href="./#octateuch/6r">Smyrna Octateuch, leaf 6</a> / Trial reading page / <a href="reading-leaf-5.html">Leaf 5</a></nav>
<main id="page"><h1>Reading leaf 6: Genesis 1:14–23</h1>
<p>The sun, the moon and the stars, then the fish and the birds. The Smyrna Octateuch burned in 1922. This page puts together the text of one leaf: the words that can still be read in the photographs, and, where the photographs stop, the same passages from a close relative, manuscript Vat. gr. 747 in the Vatican Library.</p>
<div class="key"><span><span lang="el" class="s">Καὶ εἶπεν ὁ θεὸς</span> read in a photograph of the Smyrna page</span><span><span lang="el" class="l">Καὶ εἶπεν ὁ Θεὸς</span> taken from Vat. gr. 747, not seen in Smyrna</span><label><input type="checkbox" onchange="document.getElementById('page').classList.toggle('only',this.checked)"> Fade the brown text</label></div>
<p>The brown words are a stand-in. Vat. gr. 747 has the same kind of pictures and notes as the Smyrna book, but the Smyrna leaf may still have differed. We read the manuscript on the Vatican’s website, pages <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0026">16r</a>, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0027">16v</a> and <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0028">17r</a>. Until December 2026 this page used the edition printed in Leipzig in 1772; the links to it are kept beside each passage. We did not find two of the notes in 747. They are at the end of the page, in Leipzig’s wording.</p>
<h2>What this leaf tells us</h2>
<p><b>Smyrna kept words that Leipzig lost.</b> In Eusebius’s note on the back, Leipzig’s editor added a footnote: the sense is incomplete, and something seems to be missing. At that place the Smyrna photograph has <span lang="el">ἐτῶν φαινόμενα· εἰ δὲ ἐκινεῖτο ὁ οὐρανὸς</span>, “… appearing [after many] years. But if heaven moved …”.</p>
<p>The words are not a new discovery. They are in the modern edition of these notes, made from other manuscripts: <a href="https://www.google.com/books/edition/_/tcGuxTO_KD0C?gbpv=1&bsq=%E1%BC%90%CE%BA%CE%B9%CE%BD%CE%B5%E1%BF%96%CF%84%CE%BF">Françoise Petit, <i>La Chaîne sur la Genèse</i> 1 (1991), p. 84</a>. There Eusebius says that some stars never set and others appear only after many years, which could not happen if heaven turned with all of them fixed in it. Leipzig’s odd word <span lang="el">εἰσδυσπηγότα</span> shows how the words were lost: a copyist jumped from <span lang="el">δυσ-</span> (“setting”) to the end of <span lang="el">πεπηγότα</span> (“fixed”). Smyrna did not have that mistake. Nor does its relative in the Vatican, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0028">Vat. gr. 747, page 17r</a>, which has the whole passage. The other Vatican relative, Vat. gr. 746, has lost the leaf where it stood.</p>
<p><b>The gaps fit.</b> The notes below the picture on the back are cut at the left. Between the words we can read, 747 has 50 to 63 letters in seven places out of eight. The eighth is discussed below the text.</p>
<p><b>Two notes were not here.</b> Beside the picture on the back, only the last letters of each line survive. Of the 28 line ends, 24 fall into place in the notes by Severian, Basil and Theodoret, about 50 letters apart. They do so only if two notes that Leipzig prints between them are left out. <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0028">Vat. gr. 747</a> does not have them there either. It puts Diodorus’s note much earlier, near the top of <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0027">page 16v</a>, and Severian’s second note later, among the notes on the fish and birds.</p>
<p><b>Where 747 differs from Leipzig.</b> Two authors have other names: 747 gives the note on the moon to Severian, not Severus, and the one on Adam in the garden to Theodoret, not Theodore. The photographs do not show the names that Smyrna had there. Most other differences are single words. In the note on the moon, Leipzig has a longer sentence about the sun’s circle in one place; without the extra words, 747 fits the Smyrna line better.</p>
<h2>Before the first photograph</h2>
<p>These notes come next in Vat. gr. 747, on pages 16r and 16v, after the last one on leaf 5. The end of that note and some or all of these probably filled the top of 6r. None of it was photographed, as far as we know. 747 has one more short note before the first of these, under Basil’s name, which is not transcribed here.</p>
{leaf(rows, 'before 6r')}
<h2>Front of the leaf (6r)</h2>
{figure('73865', 'A bowl of starry sky with the sun and the moon, above an oval of land and sea.', 'The sun, the moon and the stars. To the right are the first letters of each line of the notes; one more line starts below the picture.')}
{leaf(rows, '6r')}
<p>The line beginnings fall 53 to 63 letters apart in the text of 747, except that the line with Theodoret’s name is shorter, at 45. In Theodoret’s opening question 747 puts the days before the years. That fits the Smyrna lines better than Leipzig’s order, which has the years first. Six more lines are too worn to read, and six is the number that should stand there.</p>
<h2>Between the two photographs</h2>
<p>These two notes come next in Vat. gr. 747. We cannot tell which stood at the foot of 6r and which at the top of 6v, or whether both were in Smyrna.</p>
{leaf(rows, '6r to 6v')}
<h2>Back of the leaf (6v)</h2>
{figure('73866', 'Birds in the air and fish and sea creatures in the water, with lines of Greek above and below.', 'Birds, fish and sea creatures. Three lines of Bible text stand above the picture and ten lines of notes below, with an eleventh half cut off at the foot. The notes are cut at the left.')}
{leaf(rows, '6v')}
<p>The notes here lag behind the Bible text: the verses are 1:22–23, while the notes are still on 1:16–17. Below the picture, more than half of each line lies outside the photograph. The text of 747 usually fills the gap to the right length, but after <span lang="el">αὐτὸν</span> it has 140 letters, more than twice too many, so Smyrna must have been shorter there. The word <span lang="el">αὐτὸν</span> comes again further on, in <span lang="el">εἰς δύσιν αὐτὸν εἰσάγοντος</span>. A copyist who jumped from an earlier <span lang="el">αὐτὸν</span> to that one would leave 62 letters, close to the usual length. This is our guess.</p>
<p>Petit’s edition and 747 also have three smaller Smyrna readings that differ from Leipzig. The lights are not “hindered” (<span lang="el">κεκωλυμένοι</span>) but “glued on” (<span lang="el">κεκολλημένοι</span>; only the end of the word is visible in Smyrna). Smyrna has <span lang="el">ἀπό τε</span> for Leipzig’s <span lang="el">ἀπό γε</span>, and probably <span lang="el">ἕτερά τινα</span> for <span lang="el">ἑτέρου τινὰ</span>. We could read only short extracts of Petit’s pages 83–85 in Google Books, not the whole pages.</p>
<h2>Notes without a place</h2>
<p>The first and third of these are in Leipzig, but we did not find them in Vat. gr. 747. They are not in Vat. gr. 746 either, as far as it goes: it has no such note by Theodoret beside verse 11 (<a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.1/0030">23v–24r</a>), and the leaf after <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.1/0031">24v</a>, where Chrysostom’s could have stood, is lost. The second and fourth are in both. Leipzig prints them between Severian’s first note and Theodoret’s last one, where they did not stand in Smyrna. All four may have been elsewhere on the leaf or in the book, or missing.</p>
{leaf(rows, 'unplaced 6')}
<p>As on leaf 5, notes that Theotokis marked with two asterisks, because he added them from printed books, are left out: three by Basil, on verses 11, 14 and 18. Leipzig’s notes on verses 20–22 are not given either, because they must have come after this leaf.</p>
<p><a href="reading-numbers.html">Go on to three pages of Numbers</a></p>
<p><a href="reading-joshua.html">Go on to Joshua 2: Rahab and the two spies</a></p>
<footer><p>Both texts were read by eye from the scans: the Smyrna words from Bologna’s full-size photographs, the rest from the Vatican’s scans, with the <a href="https://books.google.com/books?id=6yBVAAAAcAAJ">Leipzig edition</a> as a guide to the abbreviations. Abbreviations are written out; capitals, punctuation, spelling of vowels and word breaks are regularised, and small slips are possible. Letters cut by the edge or too worn to read are given in brown. The author names are from Vat. gr. 747, except that 6r names Theodoret itself and the two notes not found in 747 have Leipzig’s names. In the narrow column on 6v many line ends are only two or three letters, and we used the printed text to decide what they are. In Eusebius’s note, Petit’s edition corrected our first reading of <span lang="el">ἐτῶν φαινόμενα</span> and <span lang="el">ἕτερά τινα</span>. The summaries are ours and are not translations.</p><p><a href="./">The Evangelical School of Smyrna</a> · <a href="https://github.com/orpheas/smyrna-evangelical-school-reconstruction">Project on GitHub</a></p></footer></main></html>
'''

def joshua_page():
    rows = read('reading_a01')
    only = lambda place: ''.join(block(r) for r in rows if r['place'] == place)
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reading Joshua 2 in the Smyrna Octateuch · trial page</title>
<style>{STYLE}</style>
<nav><a href="./#octateuch/220v">Smyrna Octateuch, leaves 220–222</a> / Trial reading page / <a href="reading-leaf-5.html">Leaf 5</a> / <a href="reading-leaf-6.html">Leaf 6</a> / <a href="reading-numbers.html">Numbers</a></nav>
<main id="page"><h1>Reading Joshua 2: Rahab and the two spies</h1>
<p>Joshua sends two men to Jericho. Rahab hides them and lets them down from her window. The Smyrna Octateuch burned in 1922, but on two of its pages, 220v and 221v, the photographs show a whole column of text beside the pictures. This page gives those columns and fills the space between them from a close relative, manuscript Vat. gr. 747 in the Vatican Library.</p>
<div class="key"><span><span lang="el" class="s">Καὶ εἶπεν ὁ θεὸς</span> read in a photograph of the Smyrna page</span><span><span lang="el" class="l">Καὶ εἶπεν ὁ Θεὸς</span> taken from Vat. gr. 747, not seen in Smyrna</span><label><input type="checkbox" onchange="document.getElementById('page').classList.toggle('only',this.checked)"> Fade the brown text</label></div>
<p>The brown words are a stand-in, and the Smyrna pages may have differed. We read 747 on the Vatican’s website, pages <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0365">216v</a>, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0366">217r</a>, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0367">217v</a> and <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0368">218r</a>. Links to the edition printed in Leipzig in 1772 are given beside each passage.</p>
<h2>What these pages tell us</h2>
<p><b>The two manuscripts are laid out alike.</b> On 220v the Smyrna column stops above the second picture at <span lang="el">καὶ εἰσήλθοσαν</span>, “and they went in”, in the middle of a sentence. Vat. gr. 747 stops above the same picture at the same word. On 221v it happens again, at <span lang="el">οἱ γραμματεῖς διὰ τῆς</span>, “the officers through the”. Leipzig has no pictures, so only another illustrated copy can show this.</p>
<p><b>Smyrna agrees with 747 against Leipzig three times.</b> Leipzig has <span lang="el">υἱὸς τοῦ Ναυῆ</span> for “son of Nun”; the two manuscripts leave out <span lang="el">τοῦ</span>. In 3:1 Leipzig says that Joshua “set out” (<span lang="el">ἀπῆρεν</span>); the manuscripts say “they set out” (<span lang="el">ἀπῆραν</span>). In the same verse Leipzig has <span lang="el">τὸ πρωῒ</span> and the manuscripts <span lang="el">τῷ πρωῒ</span>, both meaning “in the morning”.</p>
<p><b>Smyrna also has forms of its own.</b> It has <span lang="el">εἶπον</span> for “they said”, where 747 and Leipzig have <span lang="el">εἶπαν</span>, and it spells the place name Shittim <span lang="el">Σαττὴν</span>, where both have <span lang="el">Σάττειν</span>.</p>
<h2>Page 220v</h2>
{figure('74054', 'Joshua seated, sending out two men; below, the two men meet a woman in front of a city gate.', 'Joshua sends out the two men; below, they meet Rahab. The top line of the text is half cut off.')}
{only('220v')}
<p>In the photograph the small number 14 (<span lang="el">ιδ΄</span>) stands above <span lang="el">εἰσήλθοσαν</span>. It refers to a note, which is not in the photograph. In 747 the notes on the next words are numbered 15 and 16, so the one before them, at the foot of page 216v, should be number 14. It is the first note below. Its own number is lost at the edge of the page.</p>
<h2>Between the two columns</h2>
<p>This text stood on the lost or unphotographed parts of 220v, 221r and 221v. The photograph of <a href="./#octateuch/221r">221r</a> shows only the picture and the edges of a few letters. We do not know which notes Smyrna had here; these are the ones in 747.</p>
{leaf(rows, '220v to 221v')}
<p>Leipzig has two more notes here that are not marked as additions, both by Theodoret, on the red cord and on the promise to Rahab (columns 14–15). We did not see them on these pages of 747. Notes with two asterisks, which Leipzig’s editor added from printed books, are left out.</p>
<h2>Page 221v</h2>
{figure('74056', 'Rahab beside a city wall with two men; the men climb down; below, two men hide in the hills and riders look for them.', 'Rahab and the two men at the wall of Jericho; below, the men hide in the hills. The top line of the text is half cut off.')}
{only('221v')}
<h2>The next page, 222r</h2>
<p>One more line can be read, above the picture on <a href="./#octateuch/222r">222r</a>. It is cut at the top, and it belongs to Joshua 3:7. In 747 the same verse begins beside the same picture.</p>
{only('222r')}
<footer><p>Both texts were read by eye from the scans: the Smyrna words from Bologna’s full-size photographs, the rest from the Vatican’s scans, with the <a href="https://books.google.com/books?id=FiNVAAAAcAAJ">Leipzig edition</a> as a guide to the abbreviations. Abbreviations are written out; capitals, punctuation, spelling of vowels and word breaks are regularised, and small slips are possible. In 2:22 and in the note on it, 747 seems to write <span lang="el">ἐξήτησαν</span>; we give <span lang="el">ἐξεζήτησαν</span>. In 2:6 the writer of 747 changed <span lang="el">τοῖς ἐστοιβασμένοις</span> to <span lang="el">τῆς ἐστοιβασμένης</span>, and we give the corrected words. Note numbers are given where we could read them in 747, or, for 14, work them out. The summaries are ours and are not translations.</p><p><a href="./">The Evangelical School of Smyrna</a> · <a href="https://github.com/orpheas/smyrna-evangelical-school-reconstruction">Project on GitHub</a></p></footer></main></html>
'''

def comparison_page():
    rows = read('vatican_comparison')
    where = {'same': 'At the same words', 'near': 'Close by', '': 'Cannot tell', 'elsewhere': 'Elsewhere'}
    other = {r['folio']: r for r in read('vatican746')}
    greek = lambda s: re.sub(r'([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿ ,·…’]*[Ͱ-Ͽἀ-῿]|-[Ͱ-Ͽἀ-῿]+)', r'<span lang="el">\1</span>', html.escape(s, quote=False))
    link = lambda r: f'<a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/{int(r["viewer"]):04d}">{r["vat"]}</a>' if r['vat'] else f'Lost; 746: <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2/{int(other[r["folio"]]["viewer"]):04d}">{other[r["folio"]]["vat"]}</a>'
    kept = [r for r in rows if r['vat']]
    prints = sum(r['source'] == 'Bologna' for r in kept)
    tables = ''
    for book in dict.fromkeys(r['book'] for r in rows):
        body = ''.join(f"""<tr><td><a href="./#octateuch/{r['folio']}">{r['folio']}</a></td><td>{r['passage']}</td><td>{link(r)}</td><td>{where[(r if r['vat'] else other[r['folio']])['picture']]}</td><td>{'<b>Small difference.</b> ' if r['wording'] == 'small' else ''}{greek(r['note'] + ('' if r['vat'] else ' ' + other[r['folio']]['note']))}</td></tr>""" for r in rows if r['book'] == book)
        tables += f'<h2>{book}</h2><div class="wide"><table><thead><tr><th>Smyrna</th><th>Passage</th><th>Vat. gr. 747</th><th>Picture stands</th><th>Notes</th></tr></thead><tbody>{body}</tbody></table></div>'
    lost = ''.join(f'''<tr><td>After {r['after']}</td><td>{html.escape(r['passage'])}</td><td><a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/{int(r['viewer']):04d}">{r['vat747']}</a></td><td>{html.escape(r['subjects'])}</td></tr>''' for r in read('lost_a01'))
    same, near = (sum(r['picture'] == k for r in kept) for k in ('same', 'near'))
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Smyrna Octateuch beside Vat. gr. 747</title>
<style>{STYLE}.wide{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:44rem;font-size:.92rem}}th,td{{text-align:left;vertical-align:top;padding:.45rem .8rem .45rem 0;border-bottom:1px solid #e2dac9}}th{{font-family:system-ui,sans-serif;font-size:.8rem;color:#5f574b}}td:nth-child(1),td:nth-child(3){{white-space:nowrap}}td:nth-child(2){{min-width:8rem}}td:nth-child(4){{min-width:7.5rem}}</style>
<nav><a href="./#octateuch">Smyrna Octateuch</a> / Comparison / <a href="reading-leaf-5.html">Leaf 5</a> / <a href="reading-leaf-6.html">Leaf 6</a> / <a href="reading-numbers.html">Numbers</a> / <a href="reading-joshua.html">Joshua 2</a></nav>
<main id="page"><h1>The Smyrna Octateuch beside its Vatican relative</h1>
<p>The Smyrna Octateuch burned in 1922. Most of its photographs show the pictures, with only a few lines of text around them. We compared those lines with an older illustrated Octateuch that survives, manuscript <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747">Vat. gr. 747</a> in the Vatican Library.</p>
<p><b>The text is nearly word for word the same.</b> {len(kept)} pictures with some text around them were compared, from all eight books: {prints} photographs at Bologna, and {len(kept) - prints} pictures from Hesseling’s 1909 plates and the Vienna negatives. All {len(kept)} passages are in 747. The words we could read are the same, apart from three small differences marked below. One worn note, on 49v, stands a page earlier in 747.</p>
<p><b>The pictures sit in the same places.</b> In {same} cases the picture stands at exactly the same words as in 747. In {near} more it is close by, at most about ten lines away. In the other {len(kept) - same - near} the photograph does not show enough to tell.</p>
<p><b>Lowden saw this first.</b> In 1992 John Lowden argued from the pictures and leaf numbers that the two books matched page for page, both copied from one lost model. The passages compared here support that with the text itself.</p>
<p><b>What this means.</b> Where the photographs show no text, 747 is a good guide to what the Smyrna page probably said. It is not a copy of it: single words differ, the pictures are drawn differently, and the notes around the text are often arranged differently on the page.</p>
<p><b>Where 747 cannot help.</b> It has lost leaves of its own: Leviticus 4:34–5:21, Leviticus from 23:27 to the end, and the start of Judges, up to 1:24. A second relative in the Vatican, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2">Vat. gr. 746</a>, still has all three, on pages <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2/0048">267v–268v</a>, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2/0142">302v–310v</a> and <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2/0609">468r–470r</a>. Three Smyrna pictures with readable text fall in these gaps: 120v, 141r and 239r. In all three the words we could read are the same in 746.</p>
<h2>The leaves lost before 1922</h2>
<p>John Lowden worked out that five leaves were already missing from the Smyrna book (<a href="https://books.google.com/books?id=vwfrAAAAMAAJ">The Octateuchs</a>, 1992, appendix 1). Our comparison supports this. Smyrna and 747 run side by side page after page, and at four of these places they move apart by one leaf (in Leviticus by one leaf and one page). For the one before Judges we allowed for a leaf that 747 has lost there itself. The start of Genesis is too uneven to test this way.</p>
<p>So 747 shows what was probably on the lost leaves. They hold ten pictures there, none of which survives in any photograph of the Smyrna book.</p>
<div class="wide"><table id="lost"><thead><tr><th>Lost leaf</th><th>Text, roughly</th><th>Vat. gr. 747</th><th>Pictures there</th></tr></thead><tbody>{lost}</tbody></table></div>
<p><b>The missing Samson.</b> Leaves 249r–254v were still in the book, and should have told the story of Samson. No picture from them is known, though 747 has about twenty on the matching pages. Lowden thinks spaces were left for them and never painted. We know of nobody who saw the book and said so.</p>
<h2>How far the comparison goes</h2>
<p><b>What it does not cover.</b> Judges and Ruth have no photographs at Bologna, and the plates show only short pieces of text. Longer passages are on the reading pages for <a href="reading-leaf-5.html">leaf 5</a>, <a href="reading-leaf-6.html">leaf 6</a>, <a href="reading-numbers.html">Numbers</a> and <a href="reading-joshua.html">Joshua 2</a>.</p>
<p><b>The list of contents.</b> The photograph of <a href="./#octateuch/2r">leaf 2r</a> shows a list below the picture: <span lang="el">Τάδε ἔνεστιν ἐν τῇδε τῇ βίβλῳ παλαιᾶς διαθήκης οὕτως· Γένεσις, Ἔξοδος, Λευιτικόν, Ἀριθμοί, Δευτερονόμιον, Ἰησοῦς, Κριταί, Ῥούθ. ταῦτά ἐστιν ἐν τῷ πρώτῳ βιβλίῳ παλαιᾶς</span>. In English: “This is what is in this book of the Old Testament”, then the eight books, then “these are in the first book of the Old”. A worn line below begins like Genesis: <span lang="el">ἐν ἀρχῇ ἐποίησεν ὁ Θεὸς τὸν οὐρανὸν</span>.</p>
<p>This page is probably not as old as the rest of the book. John Lowden, who translated the list in <a href="https://books.google.com/books?id=vwfrAAAAMAAJ">The Octateuchs</a> (1992, pp. 18–20), thinks the leaf was added in the second half of the 13th century or later, when the front of the book was already damaged. He sees the painting as unlike any other in the manuscript.</p>
<p>The last words of the list may mean that the book was, or was meant to be, the first volume of a set. We looked for a second one, starting with Kings, in the French manuscript database <a href="https://pinakes.irht.cnrs.fr/">Pinakes</a> and found no likely candidate. The words may also have been copied from another Bible: Lowden compares the title with one in Athens, National Library 44.</p>
<p>We did not find the list in the other two Octateuchs, and Lowden says no other illustrated one has it. In 747 we looked on the leaves just before Genesis. In 746 the leaves before Genesis, up to 13v, are in a later hand, and the original writing begins on <a href="https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.1/0016">14r</a>, so a list there could have been lost.</p>
{tables}
<footer><p>All three manuscripts were read by eye, Smyrna from Bologna’s full-size photographs, Hesseling’s plates in the Princeton Index and the Vienna previews, and 746 and 747 from the Vatican’s scans. Differences in accents, abbreviations and the spelling of vowels were not counted, and words cut off or too worn to read could not be compared. The table is in <a href="https://github.com/orpheas/smyrna-evangelical-school-reconstruction/blob/main/smyrna/data/vatican_comparison.csv">vatican_comparison.csv</a>, and the three passages in 746 are in <a href="https://github.com/orpheas/smyrna-evangelical-school-reconstruction/blob/main/smyrna/data/vatican746.csv">vatican746.csv</a>.</p></footer></main></html>'''


def numbers_page():
    rows = read('reading_a01')
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reading three pages of Numbers in the Smyrna Octateuch · trial page</title>
<style>{STYLE}</style>
<nav><a href="./#octateuch/158r">Smyrna Octateuch, Numbers</a> / Trial reading page / <a href="reading-leaf-5.html">Leaf 5</a> / <a href="reading-leaf-6.html">Leaf 6</a> / <a href="reading-joshua.html">Joshua 2</a></nav>
<main id="page"><h1>Reading three pages of Numbers</h1>
<p>The Smyrna Octateuch burned in 1922. On three of its pages in the book of Numbers the photographs show a column of text beside the pictures: 158r, 161v and 163v. On the first two, the edge of the photograph cuts the lines. This page gives what can be read and fills the gaps from a close relative, manuscript Vat. gr. 747 in the Vatican Library.</p>
<div class="key"><span><span lang="el" class="s">Καὶ εἶπεν ὁ θεὸς</span> read in a photograph of the Smyrna page</span><span><span lang="el" class="l">Καὶ εἶπεν ὁ Θεὸς</span> taken from Vat. gr. 747, not seen in Smyrna</span><label><input type="checkbox" onchange="document.getElementById('page').classList.toggle('only',this.checked)"> Fade the brown text</label></div>
<p>The brown words are a stand-in, and the Smyrna pages may have differed. We read 747 on the Vatican’s website, pages <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0275">162r</a>, <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0281">165v</a> and <a href="https://digi.vatlib.it/view/MSS_Vat.gr.747/0285">167v</a>. Links to the edition printed in Leipzig in 1772 are given beside each passage.</p>
<h2>What these pages tell us</h2>
<p><b>The notes have the same numbers.</b> Small numbers above the words of the Bible text refer to notes in the margins. In the photographs we can read 27 and 28 on 158r, 68 and 69 on 161v, and 96 on 163v. Vat. gr. 747 has notes with the same numbers on the matching pages, and 27, 28 and 69 stand above the same words. So the notes we take from 747 are probably the ones that Smyrna had here.</p>
<p><b>The pages begin almost at the same point.</b> On 158r both books have the same chapter title at the top, “On the tombs of craving”, and the text under it begins one word apart. On 161v and its match in 747 it begins a few words apart. On 163v the column beside the picture ends with the same verse in both.</p>
<p><b>Smyrna agrees with 747 against Leipzig.</b> Both leave out words in 11:26 that Leipzig prints in square brackets, “and they did not come to the tent”. Both have <span lang="el">προεφήτευσαν</span> (“they prophesied”) and <span lang="el">ἀνεπαύσατο</span> (“it rested”, 11:26) where Leipzig has <span lang="el">ἐπροφήτευσαν</span> and <span lang="el">ἐπανεπαύσατο</span>. In 15:5 both have <span lang="el">ποιήσει</span>, Leipzig <span lang="el">ποιήσεις</span>; in 16:38 both have <span lang="el">ἐν τοῖς υἱοῖς</span>, Leipzig only <span lang="el">τοῖς υἱοῖς</span>. In note 29 both have <span lang="el">λέγει</span>, “he says”, which Leipzig lacks.</p>
<h2>Page 158r</h2>
{figure('74009', 'Men carry the ark; Moses and others stand beside it, and twelve armed men look on from their own frames.', 'The ark is carried among the tribes. The right edge of the text is cut off.')}
{leaf(rows, '158r')}
<p>The title at the top is chapter 16 in both manuscripts. At the bottom left of the photograph are the first words of note 29. A number at the cut edge of the second line is probably 26.</p>
<h2>Page 161v</h2>
{figure('74014', 'Moses speaks to Joshua beside the tabernacle on a hill; below, horsemen and foot soldiers fight.', 'Moses and Joshua at the tabernacle; below, the Amalekites strike the Israelites. A few letters are cut off on the left.')}
{leaf(rows, '161v')}
<h2>Page 163v</h2>
{figure('74016', 'Moses and a group of men stand by a hill; the earth opens and swallows people.', 'The earth swallows Dathan and Abiram. The top line of the text is half cut off.')}
{leaf(rows, '163v')}
<p>The Greek words inside the pictures are short verses, not part of the Bible text. The one here says that the earth takes Dathan and Abiram alive. They are recorded in <a href="https://dbbe.ugent.be/occurrences/26857">Ghent University’s database of Byzantine book epigrams</a>.</p>
<p><a href="reading-joshua.html">Go on to Joshua 2: Rahab and the two spies</a></p>
<footer><p>Both texts were read by eye from the scans: the Smyrna words from Bologna’s full-size photographs, the rest from the Vatican’s scans, with the <a href="https://books.google.com/books?id=6yBVAAAAcAAJ">Leipzig edition</a> as a guide to the abbreviations and to some faint lines at the foot of 162r. Abbreviations are written out; capitals, punctuation, spelling of vowels and word breaks are regularised, and small slips are possible. The first brown words on 158r stand at the end of 161v in 747. Verse numbers are the usual ones; Leipzig counts 16:37–38 as part of chapter 17. The numbers of the notes are those of 747; notes without a number have none there that we could read. The summaries are ours and are not translations.</p><p><a href="./">The Evangelical School of Smyrna</a> · <a href="https://github.com/orpheas/smyrna-evangelical-school-reconstruction">Project on GitHub</a></p></footer></main></html>
'''
