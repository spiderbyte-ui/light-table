"""Optional. Run with Python 3 from a networked computer. Downloads the
five drive STLs and five optical files into SourceParts/. No third-party
packages. Reads only the pinned public Sandbot-Models revision and checks
Git object IDs. Leaves existing destination files untouched.
"""
import csv, hashlib, urllib.request
from pathlib import Path
root=Path(__file__).resolve().parent
folder=root/'SourceParts'
folder.mkdir(exist_ok=True)
prefix='https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/'
with (root/'Source-STLs.csv').open(encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        if row['Group'] not in ('Drive','Optical'):continue
        file=folder/Path(row['File']).name
        url=row['Direct source']
        if file.exists() or not url.startswith(prefix) or file.suffix.lower()!='.stl':
            print('Skipped',file.name)
            continue
        try:
            with urllib.request.urlopen(url,timeout=30) as src: data=src.read(2000000)
            git_id=hashlib.sha1(('blob %d\0'%len(data)).encode()+data).hexdigest()
            if git_id!=row['Git blob ID']:raise ValueError('File does not match the pinned revision')
            with file.open('xb') as dest:dest.write(data)
            print('Saved',file.name)
        except Exception as e:print('Download failed',file.name,e)
