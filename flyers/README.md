# Flyers

Two share flyers, 1080 x 1350 rendered at 2x (2160 x 2700 px). That ratio posts
uncropped to WhatsApp status, Instagram and a Facebook group.

| File | QR goes to |
|---|---|
| `flyer-ghostwriting.png` | mdwriters.vercel.app |
| `flyer-academic.png` | mdwriters.vercel.app/academic |

Captions are plain text, ready to copy straight out:

- `caption-ghostwriting.txt`
- `caption-academic.txt`
- `caption-academic-short.txt`, for groups where long posts get scrolled past

## Rebuilding

```bash
python build.py
```

Needs Microsoft Edge (it does the rendering), `qrcode`, and `pillow`. The book
images on the ghostwriting flyer come from `plates/`, rendered out of the real
sample PDFs in `public/samples/`.

## The QR codes

Drawn as SVG rects, not scaled PNGs, so they stay crisp. Error correction sits
at M rather than Q on purpose: Q pushes the symbol to a denser version whose
modules stop resolving once a messaging app compresses the image, which is the
only place these ever get scanned. Both codes decode from 640px wide upward.

Check after any change that moves the footer:

```bash
python -c "import cv2,numpy as np;from PIL import Image;d=cv2.QRCodeDetector();im=Image.open('flyer-academic.png').convert('RGB');print([(w,bool(d.detectAndDecode(np.array(im.resize((w,int(w*1.25)),Image.LANCZOS))[:,:,::-1])[0])) for w in (1080,810,720,640)])"
```
