#!/usr/bin/env python3
"""Lossless gallery WebP previews. Preserve source files and verify every decoded pixel."""
import json, pathlib, os
from PIL import Image, ImageChops
root=pathlib.Path(__file__).resolve().parents[1]
file=root/'js/data.js'
data=json.loads(file.read_text().split('=',1)[1].strip().rstrip(';'))
before=after=converted=0
for item in data['items']:
    src=root/item['image']
    if not src.is_file(): raise FileNotFoundError(src)
    before+=src.stat().st_size
    item.pop('preview',None)
    if src.suffix.lower() not in ('.png','.jpg','.jpeg'):
        after+=src.stat().st_size;continue
    dest=root/'images/previews'/src.parent.name/(src.stem+'.webp')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with Image.open(src) as im:
        rgba=im.convert('RGBA')
        kwargs={'lossless':True,'quality':100,'method':6,'exact':True}
        if im.info.get('icc_profile'): kwargs['icc_profile']=im.info['icc_profile']
        rgba.save(dest,**kwargs)
        with Image.open(dest) as out:
            assert out.size==rgba.size and out.convert('RGBA').tobytes()==rgba.tobytes(),src
    if dest.stat().st_size < src.stat().st_size:
        item['preview']=dest.relative_to(root).as_posix()
        after+=dest.stat().st_size;converted+=1
    else:
        dest.unlink();after+=src.stat().st_size
file.write_text('window.VAULT_DATA = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n')
report={'references':len(data['items']),'converted':converted,'original_bytes':before,'gallery_bytes':after,'saved_bytes':before-after,'pixel_identical':True}
(root/'IMAGE-OPTIMIZATION.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
