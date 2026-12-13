import argparse, csv, json, sqlite3, re
from pathlib import Path
from datetime import datetime, timezone, timedelta
from urllib.request import urlopen
from xml.etree import ElementTree as ET

from urllib.parse import urlsplit

def catalog(offline,sitemap):
    here=Path(__file__).resolve().parent
    csv_path=here/'catalog.csv' if (here/'catalog.csv').exists() else here.parent/'references/catalog.csv'
    with csv_path.open(encoding='utf-8-sig') as f:
        items={r['url_current']:r['product_name_current'] for r in csv.DictReader(f)}
    source='snapshot'
    if not offline and sitemap:
        if not sitemap.startswith('https://'): raise ValueError('HTTPS required')
        try:
            with urlopen(sitemap,timeout=8) as f:
                root=ET.fromstring(f.read(4000000))
            urls=[n.text.strip() for n in root.findall('./{*}url/{*}loc') if n.text and n.text.startswith('https://') and urlsplit(n.text).netloc==urlsplit(sitemap).netloc]
            if urls:
                items={u:items.get(u,'') for u in urls}
                source='sitemap'
        except (OSError,ET.ParseError,ValueError):
            pass
    return items,source

def choose(db,day,items,save):
    db.execute('CREATE TABLE IF NOT EXISTS picks(day TEXT PRIMARY KEY,url TEXT)')
    db.execute('BEGIN IMMEDIATE')
    try:
        today=day.isoformat()
        old=dict(db.execute('SELECT day,url FROM picks WHERE day>? AND day<=?',((day-timedelta(days=30)).isoformat(),today)))
        url=old.get(today) or next((u for u in items if u not in old.values()),None)
        if save:
            if save!=url: raise ValueError('Selection changed. Preview again.')
            db.execute('INSERT OR IGNORE INTO picks VALUES (?,?)',(today,url))
        db.commit()
        return url
    except Exception:
        db.rollback()
        raise

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--offline',action='store_true')
    p.add_argument('--save')
    p.add_argument('--db',default=str(Path.home()/'.lighting-social-media/social.sqlite'))
    p.add_argument('--sitemap')
    a=p.parse_args()
    day=datetime.now().date()
    items,src=catalog(a.offline,a.sitemap)
    Path(a.db).parent.mkdir(exist_ok=True,parents=True)
    with sqlite3.connect(a.db) as db:
        url=choose(db,day,items,a.save)
    print(json.dumps(dict(day=str(day),source=src,count=len(items),url=url,title_hint=items.get(url),saved=bool(a.save))))
