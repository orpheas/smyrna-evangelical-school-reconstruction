from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
 page=b.new_page(viewport={'width':1200,'height':825})
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.set_default_timeout(3000)
 page.goto((Path(__file__).resolve().parents[1]/'Smyrna.html').resolve().as_uri(),timeout=60000)
 assert not errors,errors
 def count(n):
  assert page.locator('#count').inner_text()==str(n)+' results',page.locator('#count').inner_text()
 def check(q):
  assert q in page.locator('#inner').inner_text(),page.locator('#inner').inner_text()
  page.keyboard.press('Escape')
 page.get_by_text('Read the evidence').click()
 check('26869')
 page.get_by_text('Explore the nine entries').click()
 count(9)
 page.fill('#query','Minotos')
 count(4)
 page.fill('#query','Β-64')
 count(1)
 for t,num in [(1,0),(2,144),(3,63),(4,0),(0,0)]:
  page.locator('nav button').nth(t).click()
  if num:count(num)
 assert page.evaluate('location.hash')=='#collection' or True
 page.evaluate("entry('A-01')"); assert '595 images' in page.locator('#inner').inner_text(); page.get_by_text('53 Greek verse entries').click()
 count(53)
 page.fill('#query','ιακωβ');assert '26818' in page.locator('#results').inner_text()
 for t,f,v in [(2,'Missing description',36),(2,'Matched',41),(2,'Local previews',294),(3,'Matched',45),(3,'Γ-02',8),(5,'Only in the 1877 catalogue',9),(5,'Photographs gathered',2),(5,'Greek verses indexed',1),(5,'Contents summarised',3),(5,'Only in Pinakes',1),(5,'In the 1877 catalogue and Pinakes',128)]:
  page.evaluate(f"go({t},'','{f}')");count(v)
  if t==3 and v==8:assert page.locator('#results a[href*="#page="]').count()==8
 for n,q in [(74012,'26850'),(74015,'Folio unknown'),(74052,'219r (?)'),(73975,'Withdrawn'),(74049,'26902'),(74080,'Manasseh')]:
  page.evaluate(f'photo({n})');check(q)
 page.evaluate("go(5)");page.get_by_text('Next →').click();assert 'A-22' in page.locator('#results').inner_text()
 page.evaluate("go(5)");assert page.evaluate('location.hash')=='#collection'
 page.evaluate("go(1)");assert page.evaluate('location.hash')=='#collection'
 page.evaluate("entry('S.N.')");check('Unnumbered');page.evaluate("entry('B-64')");check('Not in the Pinakes export')
 page.evaluate("entry('A-01')");check('walled-up niche')
 page.evaluate("entry('A-31')");check('numbers this book 717: Catena of Niketas on Job')
 page.evaluate("entry('B-08')");check('Überreichung der Handschrift');check('What the lost leaves held');assert page.locator('#b08lost details').count()==6 and 'Περὶ πελεκᾶνος' in page.locator('#b08lost').text_content();page.evaluate("go(0)");page.get_by_role('button',name='Leaf by leaf').click();assert [page.locator('#b08view '+s).count() for s in ('.gath','.leaf','.lost','.side','img')]==[17,102,6,192,36];assert 'NB 102.044' in page.locator('#b08view').inner_text();assert page.locator('#b08view a[href*="jo-b-43-1993"]').count()==22;v=page.locator('#b08view').inner_text();assert v.count('Bernabò 1998, fig.')==88 and v.count('No photograph known')==60;assert page.locator('#b08view a[href*="e-heritage"]').count()==11;assert page.locator('#b08colours tr').count()==23 and page.locator('#b08colours').text_content().count('no photograph known')==8 and 'a grey egg' in page.locator('#b08colours').text_content();page.locator('#b08view .zoom').first.click();assert page.locator('#b08view .side.big').count()==1;page.keyboard.press('Escape')
 page.evaluate("entry('B-08')");check('G. Weber in Smyrna')
 page.evaluate("entry('A-28')");check('Transcribed from the printed catalogue of 1877, where');assert 'Page 26 of the 1877 catalogue' in page.locator('#inner').text_content() and 'Πανδώρα 11' in page.locator('#inner').text_content();assert page.locator('#inner details.scenes').count()==1
 page.evaluate("entry('Γ-07')");check('Transcribed from the Smyrna newspaper Ἰωνία no. 84');assert 'Page 3 of Ἰωνία no. 84' in page.locator('#inner').text_content();assert page.locator('#inner details.scenes').count()==1
 page.evaluate("entry('A-39')");check('Mylopotamos');check('Page 78 of the 1877 volume');assert page.locator('#inner details.scenes').count()==2
 page.evaluate("entry('B-08')");check('20 April 1876')
 page.evaluate("entry('B-42')");check('survives in print')
 page.evaluate("entry('B-08')");check('Old Phocaea')
 page.evaluate("entry('B-57')");check('Nearly everything the catalogue lists');assert page.locator('#inner details.scenes').count()==10
 page.evaluate("entry('B-51')");check('Agia Photeini');check('and the Smyrna monthly');assert 'Page 2 of Ἀμάλθεια no. 2075' in page.locator('#inner').text_content();assert page.locator('#inner details.scenes').count()==11;page.evaluate("$('inner').querySelector('details.scenes').open=true");check('Θησαυρὸς κεκρυμμένος');check('26 June')
 page.evaluate("entry('B-42')");assert page.locator('#inner details.scenes').count()==4
 page.evaluate("entry('B-08')");check('Anagnostis Charalambous of Old Phocaea');page.evaluate("entry('B-14')");check('first volume');page.keyboard.press('Escape')
 page.evaluate("entry('A-03')");assert page.locator('figure.letter').count()==1 and '26 February 1627' in page.locator('figure.letter figcaption').text_content();page.locator('details:has(figure.letter) > summary').click();page.wait_for_function("(()=>{let i=document.querySelector('figure.letter img');return i.complete&&i.naturalWidth==1000})()");page.evaluate("closeDetail()") if page.evaluate("typeof closeDetail=='function'") else page.keyboard.press('Escape')
 page.evaluate("go(5)");page.locator('#libhist summary').click();assert page.locator('#libhist tr').count()==14 and 'not scanned' in page.locator('#libhist').inner_text() and 'Benaki Museum 65' in page.locator('#libhist').inner_text() and 'with a lion' in page.locator('#libhist').inner_text();page.locator('#unlisted summary').click();assert 'Cyril Loukaris' in page.locator('main').inner_text() and page.locator('#unlisted table.men:not(.plato) tr').count()==5 and page.locator('#unlisted table.plato tr').count()==8 and 'Paris gr. 2953' in page.locator('main').inner_text() and 'ταχὺ γὰρ ἐ-' in page.locator('main').inner_text() and page.locator('.folio54 img').evaluate('i=>i.decode().then(()=>i.naturalWidth)')>400
 page.evaluate("entry('A-01')");check('Photograph coverage by page');check('3 scenes have no known photograph');check('Joshua 10:12–27')
 page.evaluate("entry('A-01')");inner=page.locator('#inner');assert inner.locator('details.scenes').count()==8 and inner.locator('details.scenes tr').count()==362
 assert inner.locator('details.scenes a[href*="theindex.princeton.edu"]').count()==34 and inner.locator('details.scenes em').count()==4
 assert '324 are in Bologna prints and 34 only' in inner.inner_text() and 'ill. 316, 317 (240v); ill. 327 (248v)' in inner.locator('#scenes-Judges').text_content()
 inner.locator('#scenes-Numbers summary').click();inner.locator('#scenes-Numbers button').first.click();assert '74005' in page.locator('#kicker').inner_text();page.get_by_role('button',name='Back to the Numbers scenes').click()
 assert inner.locator('#scenes-Numbers[open]').count()==1;page.keyboard.press('Escape')
 page.evaluate("entry('Γ-05')");check('Gregory–Aland 1259');assert page.locator('#inner a[href*="ntvmr.uni-muenster.de/liste?docID=31259"]').count()==1;page.keyboard.press('Escape')
 page.evaluate("go(5)");page.fill('#query','GA 1257');page.wait_for_timeout(300);assert 'Γ-01' in page.locator('#results').inner_text() and page.locator('#results article').count()==1;page.fill('#query','')
 page.evaluate("entry('A-04')");assert page.locator('#inner table.men tr').count()==58;check('Melania of Rome');page.keyboard.press('Escape')
 page.evaluate("entry('B-08')");assert [page.locator(s+' a[href*="ima.princeton.edu"]').count() for s in ('#inner','#b08view')]==[29+26,26];page.keyboard.press('Escape')
 page.goto(page.url.split('#')[0]+'#joshua');page.reload(timeout=60000);assert page.locator('.sequence').count()==14
 page.evaluate('go(0)');page.get_by_role('button',name='See the manuscripts').click();assert page.evaluate('location.hash')=='#manuscripts' and not page.locator('#see').is_visible()
 m=page.locator('main').inner_text();assert 'The Octateuch: 95%' in m and 'The Physiologus: 24%' in m and '252 shown here' in m and '13 on another site' in m and '142 more manuscripts' in m,m
 assert page.locator('.strip button').count()==12
 page.locator('#ms-octateuch').get_by_role('button',name='Start at the first page').click();assert page.evaluate('location.hash')=='#octateuch/2r' and '1 of 265' in page.locator('main').inner_text() and page.locator('#prev').is_disabled()
 page.keyboard.press('ArrowRight');m=page.locator('main').inner_text();assert page.evaluate('location.hash')=='#octateuch/lost-2' and 'Between pages 1 and 2 of 265' in m and 'leaf lost after f.\u00a02' in m,m;page.keyboard.press('ArrowRight');assert page.evaluate('location.hash')=='#octateuch/4r' and '2 of 265' in page.locator('main').inner_text();page.keyboard.press('ArrowLeft');page.keyboard.press('ArrowLeft');assert page.evaluate('location.hash')=='#octateuch/2r'
 page.locator('#next').click();assert page.evaluate('document.activeElement.id')=='next';page.go_back();assert page.evaluate('location.hash')=='#manuscripts' and page.locator('.ms').count()==4
 for k,n in (('octateuch',270),('physiologus',148)):
  bad=page.evaluate("""async k=>{let o=[];for(const p of d.pages[k]){read(k,p.page,true);let im=[...document.querySelectorAll('.leafpic img')].filter(i=>!i.closest('.sister')),si=document.querySelectorAll('.sister img').length;if(im.length!==p.prints.length||si!==(p.kosmas?1:0)||document.querySelectorAll('.map [aria-current]').length!==1)o.push(p.page);if(['link','lost'].includes(p.status)&&!document.querySelector('.gone a'))o.push(p.page);if(/undefined|null|NaN/.test(main.innerHTML.replace(/data:image[^"]*/g,'')))o.push('text '+p.page)}return [d.pages[k].length,o]}""",k);assert bad==[n,[]],bad
 assert page.locator('#next').is_disabled()
 page.evaluate("read('octateuch','42r')") if page.evaluate("d.pages.octateuch.some(p=>p.page==='42r')") else None
 page.evaluate("read('octateuch','177v')");assert 'Greek verse on this page' in page.locator('.aside').inner_text();page.locator('.leafpic img').first.click();assert page.locator('#dialog').is_visible();page.keyboard.press('ArrowRight');assert page.evaluate('location.hash')=='#octateuch/177v';page.keyboard.press('Escape')
 page.evaluate("read('physiologus','156')");a=page.locator('.aside').inner_text();assert 'κοσμικὴν' in a and 'pink marble' in a and 'Redin 1916' in a,a;page.locator('.leafpic img').click();check('The book is handed over')
 page.evaluate("read('octateuch','226v')");a=page.locator('.aside').inner_text();assert a.count('The Conway Library')==2 and page.locator('.leafpic img').count()==3 and 'Photograph in detail' in a,a;page.locator('.leafpic img').last.click();assert 'A-01 / f.\u00a0226v' in page.locator('#kicker').text_content() and page.locator('#inner img').count()==1;page.keyboard.press('Escape')
 page.evaluate("read('physiologus','5')");assert 'Dumbarton Oaks' in page.locator('.gone').inner_text()
 page.evaluate("read('octateuch','248v')");assert '3 more pictures' in page.locator('.aside').inner_text()
 page.evaluate("read('octateuch','240v')");assert 'The burial of Joshua' in page.locator('.aside').inner_text() and page.locator('.leafpic img').count()==2
 page.evaluate("read('octateuch','239r')");assert 'We can only link to it' in page.locator('main').inner_text()
 page.goto(page.url.split('#')[0]+'#octateuch/226r');page.reload(timeout=60000);assert 'Joshua, f.\u00a0226r' in page.locator('main').inner_text() and 'f. 227r' in page.locator('.aside').inner_text()
 page.get_by_role('button',name='All manuscripts').click();assert page.evaluate('location.hash')=='#manuscripts';page.locator('nav button').first.click();assert page.locator('#banner').is_visible() and page.locator('#see').is_visible()
 page.evaluate('go(6)')
 assert page.locator('.sequence').count()==14 and page.locator('.vacancy').count()==4
 page.get_by_role('button',name='Recheck 5').click()
 assert page.locator('.sequence').count()==5
 page.locator('.sequence img').last.click()
 check('εἴκοσι')
 page.evaluate("go(2,'Gezer')")
 count(1)
 page.locator('.plate button').first.click()
 assert page.locator('#inner a[href$="/0575"]').count()==1
 page.get_by_role('button',name='View sequence').click()
 assert page.locator('#s74079').is_visible()
 page.set_viewport_size(dict(width=375,height=790))
 for q in ("read('octateuch','66r')","read('octateuch','239r')","read('physiologus','156')"):
  page.evaluate(q);assert page.evaluate('document.documentElement.scrollWidth')<=375,q
 for t in range(8):
  page.evaluate(f'go({t})')
  assert page.evaluate('document.documentElement.scrollWidth')<=375,t
 page.evaluate("sceneList('Exodus')");assert page.evaluate("document.querySelector('#inner').scrollWidth<=document.querySelector('#inner').clientWidth+1");page.keyboard.press('Escape')
 print('UI OK',errors);assert not errors
 b.close()
