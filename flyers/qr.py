"""QR as inline SVG rects. Error correction stays at M, not Q: Q pushes the
symbol to a denser version and the modules then fall below the size WhatsApp
compression can survive, which is the only place these are ever scanned from.
 A PNG scaled up goes soft at flyer size; rects stay
crisp at any resolution and let the finder eyes take the brand gold."""
import qrcode

def qr_svg(data, px=1000, dark='#14110d', eye='#b8860b', quiet=3):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    total = n + quiet * 2
    u = px / total
    def in_eye(r, c):
        return ((r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" '
           f'viewBox="0 0 {px} {px}"><rect width="{px}" height="{px}" fill="#fbf8f2"/>']
    for r in range(n):
        for c in range(n):
            if not m[r][c]:
                continue
            x = (c + quiet) * u; y = (r + quiet) * u
            fill = eye if in_eye(r, c) else dark
            out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{u:.2f}" height="{u:.2f}" fill="{fill}"/>')
    out.append('</svg>')
    return ''.join(out)
