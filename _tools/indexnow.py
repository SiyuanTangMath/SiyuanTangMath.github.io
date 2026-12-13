"""Check changed site files against GitHub Pages before notifying Bing via IndexNow."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPSConnection
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
HOST = 'siyuantangmath.github.io'
BASE = f'https://{HOST}/'


def verify(name):
    url = BASE if name == 'index.html' else BASE + name
    with urlopen(Request(url, headers={'Cache-Control': 'no-cache'}), timeout=20) as response:
        if response.status != 200 or response.geturl() != url:
            raise SystemExit('Expected a direct HTTP 200 response from GitHub Pages.')
        online = response.read()
    local = (ROOT / name).read_bytes()
    if name.endswith('.html'):
        local = local.replace(b'\r\n', b'\n')
        online = online.replace(b'\r\n', b'\n')
    if online != local:
        raise SystemExit(f'Online copy of {name} differs from this checkout; not submitting.')
    return url


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+', help='New or meaningfully changed HTML/PDF files in the site root')
    parser.add_argument('--submit', action='store_true', help='Send the verified batch (otherwise just check)')
    args = parser.parse_args()
    files = list(dict.fromkeys(args.files))
    sitemap = ElementTree.parse(ROOT / 'sitemap.xml')
    urls = {node.text for node in sitemap.iterfind('{*}url/{*}loc')}
    for name in files:
        url = BASE if name == 'index.html' else BASE + name
        if not re.fullmatch(r'[A-Za-z0-9_-]+\.(?:html|pdf)', name) or url not in urls:
            parser.error(f'Expected a canonical site file listed in the sitemap: {name}')

    keys = [p for p in ROOT.glob('*.txt') if re.fullmatch('[a-f0-9]{32}', p.stem)]
    if len(keys) != 1 or keys[0].read_bytes() != keys[0].stem.encode('ascii'):
        parser.error('Expected one matching IndexNow verification file in the site root.')
    verify(keys[0].name)
    with ThreadPoolExecutor(max_workers=4) as pool:
        batch = list(pool.map(verify, files))
    print(*batch, sep='\n', flush=True)
    if not args.submit:
        print('Verified only; no URLs submitted.')
        return

    payload = {'host': HOST, 'key': keys[0].stem, 'urlList': batch}
    conn = HTTPSConnection('www.bing.com', timeout=30)
    try:
        conn.request('POST', '/indexnow', json.dumps(payload).encode('utf-8'),
                     {'Content-Type': 'application/json; charset=utf-8'})
        response = conn.getresponse()
        print(f'Bing IndexNow: HTTP {response.status}, {len(batch)} URLs, {response.getheader("Date")}')
        body = response.read(1024).strip()
        if response.status not in (200, 202) or body.startswith(b'<'):
            raise SystemExit('Unexpected response. Check Bing Webmaster Tools before retrying.')
        if response.status == 202:
            print('Received; key validation pending.')
    finally:
        conn.close()


if __name__ == '__main__':
    main()
