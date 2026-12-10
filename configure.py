from pathlib import Path
import re,sys
from urllib.parse import urlparse
root=Path(__file__).resolve().parent
base=sys.argv[1].rstrip('/')+'/'
assert urlparse(base).scheme=='https' and urlparse(base).netloc, 'Use the permanent HTTPS folder URL'
p=root/'config.js';p.write_text(re.sub(r'publicBaseURL:"[^"]*"', 'publicBaseURL:"'+base+'"',p.read_text()))
for who in ('gabio','daniel'):
 p=root/who/'index.html';s=p.read_text();s=re.sub(r'(<meta property="og:image" content=")[^"]+',lambda m:m[1]+base+'assets/'+who+'.webp',s);s=re.sub(r'<meta property="og:url"[^>]*>','',s);s=s.replace('</head>','<meta property="og:url" content="'+base+who+'/"></head>');p.write_text(s)
print('Configured',base)
