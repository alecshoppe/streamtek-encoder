# StreamTek: gera os ícones de src/resources/*.svg no padrão do StreamTek Studio (ícones de linha: traço 2 numa grade
# de 24, pontas e cantos redondos, na cor do texto do estúdio; os de "fundo", como o da área de soltar arquivos, na cor
# apagada). Os nomes são os do Shutter Encoder: o código continua chamando os mesmos arquivos.
# Rodar: python build/art/make-icons.py
import os

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src', 'resources')
TEXT = '#E6E8EB'   # pal::text do estúdio
MUTED = '#8A909A'  # pal::muted do estúdio


def svg(body, color=TEXT, box='0 0 24 24'):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" fill="none" stroke="%s" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>\n' % (box, color, body))


def filled(body, color=TEXT, box='0 0 24 24'):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" fill="%s" stroke="%s" stroke-width="1.5" '
            'stroke-linejoin="round">%s</svg>\n' % (box, color, color, body))


# engrenagem como a do estúdio (iconGear): anel + 8 dentes curtos
def gear():
    import math
    teeth = ''
    for k in range(8):
        a = k * math.pi / 4
        x1, y1 = 12 + 6 * math.cos(a), 12 + 6 * math.sin(a)
        x2, y2 = 12 + 9.2 * math.cos(a), 12 + 9.2 * math.sin(a)
        teeth += '<path d="M%.2f %.2fL%.2f %.2f" stroke-width="3.4"/>' % (x1, y1, x2, y2)
    return svg('<circle cx="12" cy="12" r="5.6" stroke-width="2.4"/><circle cx="12" cy="12" r="2"/>' + teeth)


# forma de onda (desenhada em 30x20 no player): barras de alturas diferentes
def waveform():
    heights = [4, 9, 14, 7, 17, 11, 5, 13, 18, 9, 6, 12, 15, 8, 4]
    body = ''
    for i, h in enumerate(heights):
        x = 2.5 + i * 2.2
        body += '<path d="M%.1f %.1fV%.1f"/>' % (x, 12 - h / 2, 12 + h / 2)
    return svg(body.replace('<path ', '<path stroke-width="1.4" '), box='0 0 36 24')


ICONS = {
    'add': svg('<path d="M12 5v14M5 12h14"/>'),
    'arrow': svg('<path d="M4 12h15M13 6l6 6-6 6"/>'),
    'audio': svg('<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>'),
    'check': svg('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>', MUTED),
    'cut': svg('<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.5 8L20 18M8.5 16L20 6"/>'),
    'drop': svg('<path d="M12 3v12M7 10l5 5 5-5M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/>', MUTED),
    'expand': svg('<rect x="5" y="5" width="14" height="14" rx="1.5"/>'),
    'file': svg('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>'),
    'generate': svg('<path d="M20 11a8 8 0 0 0-14.5-4.5M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5M20 20v-4h-4"/>', MUTED),
    'help': svg('<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.6 2.2c-.7.4-1.1 1-1.1 1.8v.5"/>'
                '<circle cx="12" cy="17" r=".6" fill="%s"/>' % TEXT),
    'image': svg('<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.6"/>'
                 '<path d="M21 16l-5-5-8 8"/>'),
    'list': svg('<path d="M4 6h16M4 12h16M4 18h16"/>'),
    'lock': svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
    'unlock': svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.6-1.8"/>'),
    'mail': svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>'),
    'minimize': svg('<path d="M5 12h14"/>'),
    'new': svg('<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M12 8v8M8 12h8"/>'),
    'pause': filled('<rect x="6.5" y="5" width="3.5" height="14" rx="1"/><rect x="14" y="5" width="3.5" height="14" rx="1"/>'),
    'play': filled('<path d="M7.5 5.2v13.6a1 1 0 0 0 1.5.9l11-6.8a1 1 0 0 0 0-1.8l-11-6.8a1 1 0 0 0-1.5.9z"/>'),
    'stop': filled('<rect x="6" y="6" width="12" height="12" rx="1.5"/>'),
    'presets': svg('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>'),
    'preview': svg('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/>'
                   '<circle cx="12" cy="12" r="3"/>'),
    'quit': svg('<path d="M6 6l12 12M18 6L6 18"/>'),
    'reset': svg('<path d="M4 12a8 8 0 1 0 2.4-5.7L4 8.5"/><path d="M4 3.5v5h5"/>'),
    'screenshot': svg('<path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2"/>'
                      '<circle cx="12" cy="12" r="3"/>'),
    'settings': gear(),
    'stream': svg('<circle cx="12" cy="12" r="1.6" fill="%s"/>' % TEXT +
                  '<path d="M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.6 5.6a9 9 0 0 0 0 12.8M18.4 5.6a9 9 0 0 1 0 12.8"/>'),
    'thumbnails': svg('<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/>'
                      '<rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>'),
    'video': svg('<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10.5l5-3v9l-5-3z"/>'),
    'volume': svg('<path d="M4 9.5v5h3.5l5 4v-13l-5 4z"/><path d="M16 9a4.5 4.5 0 0 1 0 6M18.8 6.5a8 8 0 0 1 0 11"/>'),
    'vumeter': svg('<path d="M6 20V11M10 20V5M14 20V9M18 20V14" stroke-width="2.6"/>'),
    'waveform': waveform(),
}

for name, data in ICONS.items():
    with open(os.path.join(RES, name + '.svg'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(data)
left = sorted(f[:-4] for f in os.listdir(RES) if f.endswith('.svg') and f[:-4] not in ICONS)
print('%d ícones gerados%s' % (len(ICONS), ('; sem versão nova: ' + ', '.join(left)) if left else ''))
