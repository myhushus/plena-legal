#!/usr/bin/env python3
"""Validate published paths, translations and audited dependency/license evidence."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import hashlib,json,re,subprocess,html
R=Path(__file__).resolve().parents[1];P=R/'public';errors=[]
class Page(HTMLParser):
 def __init__(self,s):
  super().__init__();self.links=[];self.lang=None;self.ids=set();self.feed(s)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html':self.lang=a.get('lang')
  if a.get('id'):self.ids.add(a['id'])
  for k in ['href','src']:
   if a.get(k):self.links.append(a[k])
pages={f:Page(f.read_text()) for f in P.rglob('*.html')}
for f,page in pages.items():
 for link in page.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  dest=P/unquote(u.path).lstrip('/') if u.path.startswith('/') else f.parent/unquote(u.path)
  if dest.is_dir():dest=dest/'index.html'
  if not dest.exists():errors.append(f'{f.relative_to(P)}: missing {link}')
  elif u.fragment and dest.suffix=='.html' and u.fragment not in pages[dest].ids:errors.append(f'Bad fragment {link}')
for kind,version,sections in [('privacy','1.4',15),('terms','1.4',17),('licenses','1.2',9)]:
 for lang in ['ko','en','es','fr','pt','de','ja','id','hi','bn','mr','te','ta','tr']:
  f=P/f'{kind}/{lang}/v{version}/index.html';s=f.read_text();page=pages[f]
  if page.lang!=({'pt':'pt-BR','bn':'bn-BD','mr':'mr-IN','te':'te-IN','ta':'ta-IN'}.get(lang,lang)):errors.append('Wrong lang '+str(f))
  if len(re.findall(r'<h2>',s))!=sections:errors.append('Section count '+str(f))
  for target in ['ko','en','es','fr','pt','de','ja','id','hi','bn','mr','te','ta','tr']:
   if f'/{kind}/{target}/v{version}/' not in page.links:errors.append('Missing language '+str(f))
  for forbidden in ['flutter_map','latlong2','2.12.0']:
   if forbidden in s:errors.append('Obsolete '+forbidden+' '+str(f))
  required = {
   'privacy': ['https://www.geoapify.com/privacy-policy/'],
   'terms': ['https://www.geoapify.com/terms-and-conditions/', 'https://www.geoapify.com/privacy-policy/'],
   'licenses': ['https://www.geoapify.com/', 'https://www.openstreetmap.org/copyright', 'https://www.whosonfirst.org/docs/licenses/'],
  }[kind]
  assert all(url in page.links for url in required), f
  effective = '2026-11-20' if kind == 'terms' else '2026-11-18'
  assert f'<time datetime="{effective}">' in s and 'Geoapify' in s, f
  if kind == 'terms':
   assert f'/terms/{"en" if lang == "tr" else lang}/v1.3/' in page.links, f
   sections_html = s.split('<h2>')
   pricing = sections_html[7]
   assert all(text in pricing for text in ('Android', 'iOS', '1.0.0', '13', 'Plena Pro')), f
   assert sections_html[16].count('<p>') == 2, f
  if kind!='licenses' and 'Google Places API' not in s:errors.append('Missing Places disclosure')
 if kind == 'terms':
  for lang in ['ko','en','es','fr','pt','de','ja','id','hi','bn','mr','te','ta','tr']:
   path = P / f'terms/{lang}/v{version}/index.html'
   current = pages[path]
   assert 'google-maps-terms' in current.ids, path
   assert 'https://maps.google.com/help/terms_maps/' in current.links, path
   assert 'https://policies.google.com/privacy' in current.links, path
 if kind!='licenses':
  for lang in ['ko','en']:
   # Previously published versions are byte-for-byte preserved.
   vv=['1.0','1.1'] if kind=='privacy' else ['1.0']
   for old in vv:
    path=f'public/{kind}/{lang}/v{old}/index.html'
    expected=subprocess.check_output(['git','show','origin/main:'+path],cwd=R)
    if (R/path).read_bytes()!=expected:errors.append('Changed archive '+path)
archive=subprocess.check_output(['git','show','origin/main:public/licenses/index.html'],cwd=R)
# This assertion applies before deployment; after main updates the existing archive is the baseline.
if b'OpenStreetMap' in archive and (P/'licenses/v1.0/index.html').read_bytes()!=archive:errors.append('License archive not preserved')
x=json.loads((P/'licenses/data/inventory.json').read_text());records=x['records']
assert x['appHead']=='35596b94258d3d7c6b6e628685fc4c53a178656c'
assert x['pubspecLockSha256']=='80d1f9a020e2d3217c8d8837d2fe302e629a1faba9fbcfd05b2635f714b71f9c'
for eco,count in [('Dart',134),('Android',123),('iOS',3)]:
 assert len([r for r in records if r['ecosystem']==eco])==count
expected={'google_maps_flutter':'2.18.1','google_maps_flutter_android':'2.21.0','google_maps_flutter_ios_sdk10':'2.19.0','google_maps_flutter_ios':'2.18.7','google_maps_flutter_platform_interface':'2.17.0','google_maps_flutter_web':'0.6.5','com.google.android.gms:play-services-maps':'20.0.0','ios-maps-sdk':'10.15.0','com.google.code.gson:gson':'2.13.2','cwlcatchexception':'2.2.1'}
for name,version in expected.items():assert next(r for r in records if r['name']==name)['version']==version
refs=set()
for r in records:
 for t in r['texts']:
  f=P/t['file'].lstrip('/');assert hashlib.sha256(f.read_bytes()).hexdigest()==t['sha256'];refs.add(f.resolve())
assert refs<=set(f.resolve() for f in (P/'licenses/texts').glob('*.txt')),'Missing original text files'
for lang in ['ko','en','es','fr','pt','de','ja','id','hi','bn','mr','te','ta','tr']:
 s=(P/f'licenses/{lang}/v1.2/index.html').read_text()
 for r in records:
  if html.escape(r['name']) not in s:errors.append('Missing component '+r['name'])
  if r['version'] not in s:errors.append('Missing version '+r['name'])
 rows=re.findall(r'<th scope="row"><code>(.*?)</code>',s)
 assert len(rows)==len(records)
assert (P/'CNAME').read_text().strip()=='plena.meroviq.com'
assert not (P/'terms/es/v1.0/index.html').exists()
# Translation-only release: policy dates, body structure and prior-language text stay stable.
for kind,version,date in [('privacy','1.2','24 octobre 2026'),('terms','1.1','26 octobre 2026'),('licenses','1.1','26 octobre 2026')]:
 current=P/f'{kind}/fr/v{version}/index.html';translated=current.read_text()
 assert date in translated, 'French policy effective date changed'
 if kind!='licenses':
  def body(text):return text[text.index('<div class="notice">'):text.index('<footer>')]
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','f23ca0fcb675356eb3c85641b12498308b30b4cb:'+path],cwd=R).decode()
  after=(R/path).read_text()
  # Only language navigation may differ in existing documents.
  strip=lambda v:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>', '', v, flags=re.S)
  assert strip(before)==strip(after), 'Existing legal content changed: '+path
for path in ['public/licenses/data/inventory.json','public/CNAME']:
 assert (R/path).read_bytes()==subprocess.check_output(['git','show','f23ca0fcb675356eb3c85641b12498308b30b4cb:'+path],cwd=R)

# Portuguese is a translation-only addition; existing policies and all archives stay intact.
for kind,version,date in [('privacy','1.2','24 de outubro de 2026'),('terms','1.1','26 de outubro de 2026'),('licenses','1.1','26 de outubro de 2026')]:
 translated=(P/f'{kind}/pt/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','9acded8:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path
for path in subprocess.check_output(['git','ls-tree','-r','--name-only','9acded8','public'],cwd=R).decode().splitlines():
 if '/texts/' in path or '/data/' in path or path.endswith('CNAME') or re.search(r'/(privacy|terms)/[^/]+/v1\.0/',path) or '/privacy/' in path and '/v1.1/' in path or '/licenses/v1.0/' in path:
  assert (R/path).read_bytes()==subprocess.check_output(['git','show','9acded8:'+path],cwd=R),path

# German translation preserves all prior policy content and metadata.
for kind,version,date in [('privacy','1.2','24. Oktober 2026'),('terms','1.1','26. Oktober 2026'),('licenses','1.1','26. Oktober 2026')]:
 translated=(P/f'{kind}/de/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr','pt']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','ac17d53:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path

# Japanese translation preserves all prior policy content and metadata.
for kind,version,date in [('privacy','1.2','2026年10月24日'),('terms','1.1','2026年10月26日'),('licenses','1.1','2026年10月26日')]:
 translated=(P/f'{kind}/ja/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr','pt','de']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','224c7f2:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path

# Indonesian translation preserves all prior policy content and metadata.
for kind,version,date in [('privacy','1.2','24 Oktober 2026'),('terms','1.1','26 Oktober 2026'),('licenses','1.1','26 Oktober 2026')]:
 translated=(P/f'{kind}/id/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr','pt','de','ja']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','b61e40f:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path

# Hindi translation preserves all eight previous bodies and source structure.
for kind,version,date in [('privacy','1.2','24 अक्टूबर 2026'),('terms','1.1','26 अक्टूबर 2026'),('licenses','1.1','26 अक्टूबर 2026')]:
 translated=(P/f'{kind}/hi/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr','pt','de','ja','id']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','5ab8c3c:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path
# Bengali is a translation-only addition; preserve all nine existing bodies.
for kind,version,date in [('privacy','1.2','২৪ অক্টোবর ২০২৬'),('terms','1.1','২৬ অক্টোবর ২০২৬'),('licenses','1.1','২৬ অক্টোবর ২০২৬')]:
 translated=(P/f'{kind}/bn/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr','pt','de','ja','id','hi']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','9036d7a:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path


# Marathi adds a translation while preserving all ten existing document bodies.
for kind,version,date in [('privacy','1.2','२४ ऑक्टोबर २०२६'),('terms','1.1','२६ ऑक्टोबर २०२६'),('licenses','1.1','२६ ऑक्टोबर २०२६')]:
 translated=(P/f'{kind}/mr/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr','pt','de','ja','id','hi','bn']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','f572153:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path


# Telugu preserves all eleven existing document bodies and policy dates.
for kind,version,date in [('privacy','1.2','24 అక్టోబర్ 2026'),('terms','1.1','26 అక్టోబర్ 2026'),('licenses','1.1','26 అక్టోబర్ 2026')]:
 translated=(P/f'{kind}/te/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 for lang in ['ko','en','es','fr','pt','de','ja','id','hi','bn','mr']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','f814213:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path

# Tamil translation preserves all twelve previous bodies, link targets and policy dates.
for kind,version,date in [('privacy','1.2','24 அக்டோபர் 2026'),('terms','1.1','26 அக்டோபர் 2026'),('licenses','1.1','26 அக்டோபர் 2026')]:
 translated=(P/f'{kind}/ta/v{version}/index.html').read_text()
 assert date in translated
 if kind!='licenses':
  original=(P/f'{kind}/en/v{version}/index.html').read_text()
  body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
  for tag in ['h2','p','li','tr','th','td']:
   assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
  normalize=lambda links:sorted(link.replace('/ta/','/en/') for link in links)
  assert normalize(Page(body(original)).links)==normalize(Page(body(translated)).links),(kind,'link meaning parity')
 for lang in ['ko','en','es','fr','pt','de','ja','id','hi','bn','mr','te']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','1a49ec4:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path


# Turkish current documents translate the latest source; past versions remain
# in their published languages. Only the current language navigation changes.
for kind,version,date in [('privacy','1.4','18 Kasım 2026'),('terms','1.4','20 Kasım 2026'),('licenses','1.2','18 Kasım 2026')]:
 translated=(P/f'{kind}/tr/v{version}/index.html').read_text()
 original=(P/f'{kind}/en/v{version}/index.html').read_text()
 body=lambda s:s[s.index('<div class="notice">'):s.index('<footer>')]
 assert date in translated
 for tag in ['h2','p','li','tr','th','td']:
  assert len(re.findall('<'+tag+r'(?:>|\s)',body(original)))==len(re.findall('<'+tag+r'(?:>|\s)',body(translated))), (kind,tag)
 normalize=lambda links:sorted(link.replace('/tr/','/en/') for link in links)
 assert normalize(Page(body(original)).links)==normalize(Page(body(translated)).links),(kind,'link meaning parity')
 assert '(İngilizce)' in translated
 for lang in ['ko','en','es','fr','pt','de','ja','id','hi','bn','mr','te','ta']:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  before=subprocess.check_output(['git','show','8b50107:'+path],cwd=R).decode()
  strip=lambda s:re.sub(r'<nav aria-label="Language[^>]*>.*?</nav>','',s,flags=re.S)
  assert strip(before)==strip((R/path).read_text()),path
 for nav in [P/f'{kind}/index.html',P/'index.html']:
  assert f'/{kind}/tr/v{dict(privacy="1.5",terms="1.5",licenses="1.3")[kind]}/' in pages[nav].links
 assert translated.count('aria-current="page"')==1
# Archive bytes and audited inventory/license originals must not change.
for path in subprocess.check_output(['git','ls-tree','-r','--name-only','8b50107','public'],cwd=R).decode().splitlines():
 if ('/texts/' in path or '/data/' in path or path.endswith('CNAME')
     or re.search(r'/privacy/[^/]+/v1\.[0123]/',path)
     or re.search(r'/terms/[^/]+/v1\.[0123]/',path)
     or re.search(r'/licenses/(?:[^/]+/)?v1\.[01]/',path)):
  assert (R/path).read_bytes()==subprocess.check_output(['git','show','8b50107:'+path],cwd=R),path

# Current functionality revision: all languages share the same policy structure,
# document dates, cross-document navigation, and resolved component inventory.
langs=['ko','en','es','fr','pt','de','ja','id','hi','bn','mr','te','ta','tr','vi','ms']
versions={'privacy':'1.5','terms':'1.5','licenses':'1.3'}
prior={'privacy':'1.4','terms':'1.4','licenses':'1.2'}
sections={'privacy':15,'terms':17,'licenses':9}
new=json.loads((P/'licenses/data/inventory-v1.3.json').read_text())
new_records=new['records']
assert len(new_records)==267 and new_records[:len(records)]==records
assert [(r['name'],r['version']) for r in new_records[-2:]]==[
 ('com.google.android.play:app-update','2.1.0'),('com.google.android.play:core-common','2.0.3')]
assert new['pubspecLockSha256']==x['pubspecLockSha256']
for r in new_records:
 for t in r['texts']:
  f=P/t['file'].lstrip('/')
  assert hashlib.sha256(f.read_bytes()).hexdigest()==t['sha256'],f
  refs.add(f.resolve())
assert refs==set(f.resolve() for f in (P/'licenses/texts').glob('*.txt')),'Unreferenced text files'
for kind,version in versions.items():
 entry=P/f'{kind}/index.html'
 assert f'data-document="{kind}" data-version="{version}"' in entry.read_text()
 for lang in langs:
  f=P/f'{kind}/{lang}/v{version}/index.html';s=f.read_text();page=pages[f]
  assert page.lang=={'pt':'pt-BR','bn':'bn-BD','mr':'mr-IN','te':'te-IN','ta':'ta-IN'}.get(lang,lang),f
  assert len(re.findall(r'<h2>',s))==sections[kind],f
  assert '<time datetime="2026-12-26">' in s and f'{version}<br>' in re.search(r'<p class="meta">.*?</p>',s,re.S).group(),f
  assert s.count('aria-current="page"')==1,f
  assert f'href="/{kind}/{lang}/v{version}/"' in s,f
  for target in langs:
   link=f'/{kind}/{target}/v{version}/'
   assert link in page.links and link in pages[entry].links and link in pages[P/'index.html'].links,(f,link)
  for target,target_version in versions.items():
   assert f'/{target}/{lang}/v{target_version}/' in page.links,f
  archive_lang = 'en' if lang in ('vi','ms') else lang
  assert f'/{kind}/{archive_lang}/v{prior[kind]}/' in page.links,f
  if kind=='licenses':
   assert '/licenses/data/inventory-v1.3.json' in page.links,f
   rows=re.findall(r'<th scope="row"><code>(.*?)</code></th><td>(.*?)</td>',s)
   assert len(rows)==267,f
   for r in new_records:
    assert any(code.split('<br>')[0]==html.escape(r['name']) and ver==html.escape(r['version']) for code,ver in rows),(f,r['name'])
    assert all(t['file'] in page.links for t in r['texts']),(f,r['name'])
   assert all(r['url'] in page.links for r in new_records[-2:]),f
for lang in langs:
 privacy=(P/f'privacy/{lang}/v1.5/index.html').read_text().split('<h2>')
 terms=(P/f'terms/{lang}/v1.5/index.html').read_text().split('<h2>')
 ps=lambda section:re.findall(r'<p(?: [^>]*)?>(.*?)</p>',section,re.S)
 assert ps(privacy[6])[1]==ps(terms[6])[0],(lang,'backup parity')
 assert ps(privacy[7])[0]==ps(terms[7])[0],(lang,'pricing parity')
 assert ps(privacy[11])[1].startswith(ps(terms[6])[1]),(lang,'security parity')
 assert all(t in privacy[7]+privacy[11] for t in ('Apple','Google Play','App Store','Android','iOS','Pro','.plena')),lang
 assert all(t in terms[6]+terms[7] for t in ('Android','iOS','Pro','.plena')),lang
 if lang not in ('vi','ms'):
  old_terms=(P/f'terms/{lang}/v1.4/index.html').read_text().split('<h2>')
  assert old_terms[16]==terms[16],(lang,'jurisdiction changed')
# Vietnamese translates the existing policies at the same versions and points
# to the English archives. Normalize the current links only for parity checks.
for kind,version in versions.items():
 source=(P/f'{kind}/en/v{version}/index.html').read_text()
 localized=(P/f'{kind}/vi/v{version}/index.html').read_text()
 meta=re.search(r'<p class="meta">.*?</p>',localized,re.S).group()
 assert 'Liên hệ' in meta and 'Contact:' not in meta,kind
 def policy_body(text):
  return text[text.index('<div class="notice">'):]
 for tag in ('h2','p','li','tr','th','td','caption'):
  count=lambda text:len(re.findall(r'<'+tag+r'(?:>|\s)',policy_body(text)))
  assert count(source)==count(localized),(kind,tag)
 normalize=lambda text:[link.replace('/vi/','/en/') for link in Page(policy_body(text)).links]
 assert normalize(source)==normalize(localized),(kind,'source links changed')
 assert '/vi/v'+prior[kind]+'/' not in localized,(kind,'archive translation invented')

# Malay uses the same sections, links, archive versions and dependency rows as English.
for kind,version in versions.items():
 source=(P/f'{kind}/en/v{version}/index.html').read_text()
 localized=(P/f'{kind}/ms/v{version}/index.html').read_text()
 meta=re.search(r'<p class="meta">.*?</p>',localized,re.S).group()
 assert ('Kemas kini terakhir:' if kind=='privacy' else 'Tarikh kuat kuasa:') in meta,kind
 assert '26 Disember 2026' in meta and 'Hubung' in meta,kind
 for tag in ('h2','p','li','tr','th','td','caption'):
  count=lambda text:len(re.findall(r'<'+tag+r'(?:>|\s)',policy_body(text)))
  assert count(source)==count(localized),(kind,tag)
 localized_links=[link.replace('/ms/','/en/') for link in Page(policy_body(localized)).links]
 assert localized_links==Page(policy_body(source)).links,(kind,'source links changed')
 assert '/ms/v'+prior[kind]+'/' not in localized,(kind,'archive translation invented')

# The fifteen published document bodies stay identical apart from the new selector entry.
published='63994d29c94100fe17d0d450da4a0516ab32725d'
for kind,version in versions.items():
 for lang in langs[:-1]:
  path=f'public/{kind}/{lang}/v{version}/index.html'
  original=subprocess.check_output(['git','show',published+':'+path],cwd=R).decode()
  current=(R/path).read_text()
  current=current.replace(f'<a href="/{kind}/ms/v{version}/" lang="ms" hreflang="ms">Bahasa Melayu</a>','')
  assert current==original,(kind,lang,'published policy changed')
if errors:raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages, links, KO/EN/ES/FR/PT/DE/JA/ID/HI/BN/MR/TE/TA/TR/VI/MS sections, {len(new_records)} inventory records, {len(refs)} original text hashes, CNAME and published archives')
