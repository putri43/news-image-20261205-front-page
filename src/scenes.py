# Vector scenes for the front page. Flat shapes, no text inside any scene.
# Every scene is an SVG with viewBox 0 0 200 100, drawn in the story's own palette.

def _svg(inner, bg="#e8dfc8"):
    return (f'<svg viewBox="0 0 200 100" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg"><rect width="200" height="100" fill="{bg}"/>'
            f"{inner}</svg>")

def tunnel():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#2b2620"/>
      <path d="M100 8 C 55 8 30 38 30 100 L170 100 C170 38 145 8 100 8 Z" fill="#4a4238"/>
      <path d="M100 22 C 66 22 46 46 46 100 L154 100 C154 46 134 22 100 22 Z" fill="#171310"/>
      <rect x="46" y="82" width="108" height="18" fill="#3a332b"/>
      <rect x="70" y="58" width="58" height="24" rx="3" fill="#c8b98a"/>
      <rect x="70" y="58" width="58" height="8" rx="3" fill="#a89468"/>
      <circle cx="80" cy="84" r="6" fill="#141210"/><circle cx="118" cy="84" r="6" fill="#141210"/>
      <path d="M128 78 C138 60 132 48 142 38 C146 48 154 52 150 66 C158 58 160 48 168 42 C170 56 176 66 168 80 Z" fill="#e8590c"/>
      <path d="M140 78 C146 66 144 58 150 52 C154 60 158 64 154 74 Z" fill="#ffd43b"/>
      <circle cx="100" cy="14" r="3" fill="#ffd43b"/>''')

def execution():
    # Symbolic only: flag, empty chair, courthouse columns. No violence depicted.
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#dfe3e6"/>
      <rect x="0" y="78" width="200" height="22" fill="#8a7f6a"/>
      <g><rect x="28" y="18" width="52" height="60" fill="#1b4d7a"/>
      <rect x="28" y="18" width="52" height="60" fill="none" stroke="#141210" stroke-width="1.5"/>
      <g fill="#f4efe4"><rect x="28" y="18" width="52" height="6"/><rect x="28" y="30" width="52" height="6"/><rect x="28" y="42" width="52" height="6"/><rect x="28" y="54" width="52" height="6"/><rect x="28" y="66" width="52" height="6"/></g>
      <rect x="28" y="18" width="22" height="30" fill="#b8231e"/>
      <g fill="#f4efe4"><circle cx="33" cy="23" r="1.6"/><circle cx="41" cy="23" r="1.6"/><circle cx="33" cy="30" r="1.6"/><circle cx="41" cy="30" r="1.6"/><circle cx="33" cy="37" r="1.6"/><circle cx="41" cy="37" r="1.6"/><circle cx="33" cy="44" r="1.6"/><circle cx="41" cy="44" r="1.6"/></g></g>
      <rect x="118" y="30" width="10" height="48" fill="#c8b98a"/><rect x="138" y="30" width="10" height="48" fill="#c8b98a"/><rect x="158" y="30" width="10" height="48" fill="#c8b98a"/>
      <rect x="110" y="22" width="66" height="8" fill="#a89468"/><rect x="110" y="78" width="66" height="6" fill="#a89468"/>
      <path d="M104 52 h18 v8 h-6 v18 h-6 v-18 h-6 Z" fill="#5c4a33"/>
      <rect x="96" y="70" width="34" height="8" rx="2" fill="#5c4a33"/>''')

def mine():
    return _svg('''
      <path d="M0 100 L60 18 L110 70 L150 30 L200 100 Z" fill="#8a6d4b"/>
      <path d="M0 100 L60 18 L84 52 L40 100 Z" fill="#a5875f"/>
      <path d="M150 30 L200 100 L168 100 L150 58 Z" fill="#6e5638"/>
      <rect x="86" y="66" width="28" height="34" rx="3" fill="#2b2620"/>
      <path d="M86 66 A14 14 0 0 1 114 66 Z" fill="#171310"/>
      <circle cx="100" cy="86" r="5" fill="#ffd43b"/>
      <g><rect x="128" y="20" width="46" height="12" rx="6" fill="#1b4d7a"/>
      <rect x="132" y="32" width="6" height="8" fill="#141210"/><rect x="160" y="32" width="6" height="8" fill="#141210"/>
      <circle cx="128" cy="26" r="3" fill="#141210"/>
      <path d="M118 22 L186 22" stroke="#141210" stroke-width="2"/>
      <circle cx="152" cy="24" r="2" fill="#ffd43b"/></g>
      <rect x="0" y="92" width="200" height="8" fill="#5c4a33"/>''')

def kyiv():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#2b3a55"/>
      <g fill="#141a26"><rect x="8" y="52" width="26" height="48"/><rect x="40" y="38" width="22" height="62"/><rect x="68" y="58" width="30" height="42"/><rect x="104" y="30" width="20" height="70"/><rect x="130" y="48" width="26" height="52"/><rect x="162" y="40" width="24" height="60"/></g>
      <g fill="#ffd43b"><rect x="14" y="58" width="4" height="5"/><rect x="24" y="66" width="4" height="5"/><rect x="46" y="46" width="4" height="5"/><rect x="110" y="38" width="4" height="5"/><rect x="136" y="56" width="4" height="5"/><rect x="168" y="48" width="4" height="5"/></g>
      <path d="M104 30 L104 12 L112 30 Z" fill="#c69128"/>
      <circle cx="160" cy="22" r="16" fill="#ff922b" opacity="0.85"/>
      <path d="M160 2 L166 16 L182 10 L170 22 L184 28 L168 30 L172 44 L160 34 L148 44 L152 30 L136 28 L150 22 L138 10 L154 16 Z" fill="#ffd43b"/>
      <path d="M150 34 C146 44 152 50 146 58 C156 56 160 48 158 40 Z" fill="#e8590c"/>
      <rect x="0" y="94" width="200" height="6" fill="#141210"/>''')

def boat():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#cfe0e8"/>
      <circle cx="168" cy="18" r="12" fill="#ffd43b"/>
      <path d="M0 62 Q25 54 50 62 T100 62 T150 62 T200 62 L200 100 L0 100 Z" fill="#1b4d7a"/>
      <path d="M0 74 Q25 66 50 74 T100 74 T150 74 T200 74 L200 100 L0 100 Z" fill="#2b6ea3"/>
      <path d="M52 58 L148 58 L138 74 L62 74 Z" fill="#7a4a21"/>
      <rect x="96" y="34" width="5" height="26" fill="#5c3a1a"/>
      <path d="M101 34 L126 52 L101 52 Z" fill="#f4efe4"/>
      <circle cx="172" cy="66" r="10" fill="none" stroke="#e8590c" stroke-width="5"/>
      <circle cx="172" cy="66" r="4" fill="#1b4d7a"/>
      <path d="M30 82 Q40 78 50 82" stroke="#f4efe4" stroke-width="2" fill="none"/>
      <path d="M120 88 Q130 84 140 88" stroke="#f4efe4" stroke-width="2" fill="none"/>''')

def jet():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#dfe8ee"/>
      <g fill="#3a3f45"><path d="M20 56 L120 40 L150 34 L146 44 L120 52 L150 62 L118 60 L60 66 L30 64 Z"/>
      <path d="M96 44 L108 20 L114 44 Z"/><path d="M96 58 L108 82 L114 58 Z"/>
      <path d="M150 34 L176 28 L172 40 Z"/></g>
      <circle cx="60" cy="50" r="3" fill="#ffd43b"/>
      <path d="M30 78 A 70 70 0 0 1 170 78" fill="none" stroke="#b8231e" stroke-width="2" stroke-dasharray="6 5"/>
      <path d="M30 88 A 86 86 0 0 1 170 88" fill="none" stroke="#b8231e" stroke-width="2" stroke-dasharray="6 5" opacity="0.55"/>
      <circle cx="100" cy="84" r="4" fill="#b8231e"/>
      <path d="M0 92 Q50 86 100 92 T200 92 L200 100 L0 100 Z" fill="#1b4d7a"/>''')

def gavel():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#e8dfc8"/>
      <rect x="0" y="80" width="200" height="20" fill="#8a7f6a"/>
      <rect x="58" y="26" width="10" height="54" fill="#c8b98a"/><rect x="90" y="26" width="10" height="54" fill="#c8b98a"/><rect x="122" y="26" width="10" height="54" fill="#c8b98a"/>
      <rect x="50" y="18" width="90" height="8" fill="#a89468"/><rect x="50" y="80" width="90" height="5" fill="#a89468"/>
      <g transform="rotate(-24 150 46)"><rect x="128" y="38" width="44" height="16" rx="4" fill="#5c4a33"/><rect x="172" y="42" width="16" height="8" fill="#7a5c3a"/></g>
      <ellipse cx="150" cy="66" rx="26" ry="6" fill="#5c4a33"/>
      <ellipse cx="150" cy="63" rx="20" ry="4" fill="#8a6d4b"/>''')

def podium():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#1b4d7a"/>
      <rect x="0" y="84" width="200" height="16" fill="#141210"/>
      <rect x="78" y="46" width="44" height="38" fill="#f4efe4"/>
      <rect x="78" y="46" width="44" height="10" fill="#b8231e"/>
      <circle cx="100" cy="30" r="12" fill="#c8b98a"/>
      <path d="M82 46 Q100 34 118 46 Z" fill="#141210"/>
      <path d="M86 34 L80 22 M114 34 L120 22" stroke="#141210" stroke-width="2"/>
      <circle cx="80" cy="20" r="4" fill="#141210"/><circle cx="120" cy="20" r="4" fill="#141210"/>
      <g><rect x="30" y="14" width="24" height="34" fill="#b8231e"/><rect x="30" y="14" width="24" height="5" fill="#f4efe4"/><rect x="30" y="24" width="24" height="5" fill="#f4efe4"/><rect x="30" y="34" width="24" height="5" fill="#f4efe4"/><rect x="30" y="44" width="24" height="4" fill="#f4efe4"/></g>
      <g><rect x="146" y="14" width="24" height="34" fill="#b8231e"/><rect x="146" y="14" width="24" height="5" fill="#f4efe4"/><rect x="146" y="24" width="24" height="5" fill="#f4efe4"/><rect x="146" y="34" width="24" height="5" fill="#f4efe4"/><rect x="146" y="44" width="24" height="4" fill="#f4efe4"/></g>''')

def asteroid():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#101418"/>
      <g fill="#f4efe4"><circle cx="18" cy="16" r="1.6"/><circle cx="52" cy="10" r="1.2"/><circle cx="90" cy="20" r="1.6"/><circle cx="150" cy="12" r="1.2"/><circle cx="182" cy="26" r="1.6"/><circle cx="30" cy="44" r="1.2"/><circle cx="170" cy="58" r="1.2"/><circle cx="14" cy="78" r="1.2"/><circle cx="186" cy="82" r="1.6"/></g>
      <circle cx="118" cy="58" r="26" fill="#8a7f6a"/>
      <circle cx="110" cy="50" r="7" fill="#6e6252"/><circle cx="130" cy="66" r="9" fill="#6e6252"/><circle cx="122" cy="42" r="4" fill="#6e6252"/>
      <g><rect x="52" y="30" width="22" height="14" rx="2" fill="#c8b98a"/><rect x="40" y="33" width="12" height="8" fill="#1b4d7a"/><rect x="74" y="33" width="12" height="8" fill="#1b4d7a"/><path d="M74 37 L92 48" stroke="#f4efe4" stroke-width="1.5" stroke-dasharray="3 3"/></g>
      <path d="M96 56 L110 60" stroke="#ffd43b" stroke-width="2"/>
      <circle cx="96" cy="56" r="2.5" fill="#ffd43b"/>''')

def bitcoin():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#fdf3d7"/>
      <path d="M18 22 L58 40 L96 30 L150 52 L182 44" fill="none" stroke="#b8231e" stroke-width="3"/>
      <path d="M150 52 L182 44" stroke="#b8231e" stroke-width="3"/>
      <path d="M182 44 L168 44 L182 58 Z" fill="#b8231e"/>
      <circle cx="118" cy="62" r="26" fill="#f59f00" stroke="#c69128" stroke-width="3"/>
      <circle cx="118" cy="62" r="20" fill="none" stroke="#ffd43b" stroke-width="1.5"/>
      <path d="M112 48 v28 M112 48 h10 a6 6 0 0 1 0 12 h-10 M122 60 h-10 a6 6 0 0 0 0 12 h10 M126 48 v28" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round"/>
      <g fill="#1e6b45"><rect x="20" y="70" width="10" height="14"/><rect x="36" y="62" width="10" height="22"/><rect x="52" y="66" width="10" height="18"/></g>''')

def ballot():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#e8dfc8"/>
      <rect x="0" y="82" width="200" height="18" fill="#8a7f6a"/>
      <rect x="72" y="44" width="56" height="38" rx="3" fill="#1e6b45"/>
      <rect x="66" y="36" width="68" height="10" rx="2" fill="#14532d"/>
      <rect x="92" y="38" width="16" height="4" fill="#0b2e18"/>
      <rect x="92" y="14" width="16" height="24" fill="#f4efe4" stroke="#141210" stroke-width="1.5"/>
      <path d="M96 26 L101 31 L108 20" stroke="#1e6b45" stroke-width="2.5" fill="none"/>
      <circle cx="34" cy="34" r="14" fill="#b8231e"/><circle cx="166" cy="30" r="14" fill="#1b4d7a"/>
      <path d="M34 24 v20 M24 34 h20" stroke="#f4efe4" stroke-width="3"/>
      <path d="M158 30 l8 8 M174 30 l-8 8 M158 38 l8 -8 M174 38 l-8 -8" stroke="#f4efe4" stroke-width="2"/>
      <circle cx="52" cy="66" r="5" fill="#c69128"/><circle cx="150" cy="64" r="5" fill="#c69128"/>''')

def cannon():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#cfe0e8"/>
      <path d="M0 66 Q25 58 50 66 T100 66 T150 66 T200 66 L200 100 L0 100 Z" fill="#1b4d7a"/>
      <path d="M0 78 Q25 70 50 78 T100 78 T150 78 T200 78 L200 100 L0 100 Z" fill="#2b6ea3"/>
      <g><rect x="22" y="52" width="70" height="14" rx="3" fill="#8a7f6a"/><rect x="34" y="36" width="30" height="16" fill="#a89468"/><rect x="44" y="22" width="6" height="14" fill="#5c4a33"/></g>
      <path d="M92 46 Q130 20 168 26" fill="none" stroke="#a8d8ea" stroke-width="7" stroke-linecap="round"/>
      <path d="M92 52 Q128 34 162 40" fill="none" stroke="#d0ecf7" stroke-width="4" stroke-linecap="round"/>
      <g><rect x="138" y="56" width="44" height="10" rx="3" fill="#b8231e"/><rect x="146" y="44" width="18" height="12" fill="#8a1d1a"/></g>
      <circle cx="170" cy="30" r="3" fill="#a8d8ea"/><circle cx="178" cy="22" r="2.5" fill="#a8d8ea"/><circle cx="160" cy="18" r="2" fill="#d0ecf7"/>''')

def gaia():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#0d1026"/>
      <path d="M0 78 Q60 40 110 52 T200 30 L200 100 L0 100 Z" fill="#2b3a6e" opacity="0.8"/>
      <path d="M0 88 Q70 58 120 66 T200 52 L200 100 L0 100 Z" fill="#4a5aa8" opacity="0.7"/>
      <g fill="#f4efe4"><circle cx="22" cy="18" r="2"/><circle cx="48" cy="34" r="1.5"/><circle cx="76" cy="14" r="2.4"/><circle cx="104" cy="30" r="1.5"/><circle cx="132" cy="12" r="2"/><circle cx="160" cy="26" r="1.6"/><circle cx="184" cy="14" r="2.2"/><circle cx="60" cy="58" r="1.4"/><circle cx="96" cy="70" r="1.8"/><circle cx="150" cy="60" r="1.4"/><circle cx="178" cy="72" r="1.8"/><circle cx="34" cy="70" r="1.6"/><circle cx="120" cy="82" r="1.4"/></g>
      <g fill="#ffd43b"><circle cx="76" cy="14" r="4" opacity="0.5"/><circle cx="184" cy="14" r="4" opacity="0.5"/><circle cx="132" cy="12" r="3.5" opacity="0.5"/></g>
      <circle cx="100" cy="46" r="14" fill="none" stroke="#ffd43b" stroke-width="2"/>
      <path d="M100 28 v-6 M100 64 v6 M82 46 h-6 M118 46 h6" stroke="#ffd43b" stroke-width="2"/>''')

def vial():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#e2ece4"/>
      <circle cx="100" cy="50" r="40" fill="#1e6b45" opacity="0.12"/>
      <circle cx="100" cy="50" r="40" fill="none" stroke="#1e6b45" stroke-width="3"/>
      <path d="M84 58 L96 70 L118 44" stroke="#1e6b45" stroke-width="6" fill="none" stroke-linecap="round"/>
      <g><rect x="28" y="42" width="20" height="34" rx="3" fill="#f4efe4" stroke="#141210" stroke-width="1.5"/><rect x="31" y="34" width="14" height="8" fill="#b8231e"/><rect x="32" y="52" width="12" height="16" fill="#4a90d9"/></g>
      <g transform="rotate(28 160 50)"><rect x="156" y="30" width="8" height="26" fill="#dfe3e6" stroke="#141210" stroke-width="1.2"/><rect x="158" y="56" width="4" height="14" fill="#8a8a8a"/><rect x="154" y="24" width="12" height="6" fill="#1b4d7a"/></g>
      <circle cx="168" cy="76" r="8" fill="#c69128"/><circle cx="36" cy="22" r="6" fill="#c69128"/>''')

def rocket():
    return _svg('''
      <rect x="0" y="0" width="200" height="100" fill="#101418"/>
      <g fill="#f4efe4"><circle cx="16" cy="14" r="1.5"/><circle cx="44" cy="26" r="1.2"/><circle cx="120" cy="10" r="1.6"/><circle cx="156" cy="20" r="1.2"/><circle cx="184" cy="40" r="1.6"/><circle cx="30" cy="52" r="1.2"/><circle cx="170" cy="66" r="1.4"/><circle cx="90" cy="84" r="1.2"/></g>
      <g><path d="M100 8 C108 22 110 38 108 52 L92 52 C90 38 92 22 100 8 Z" fill="#f4efe4"/><circle cx="100" cy="24" r="5" fill="#1b4d7a"/><path d="M92 52 L84 66 L92 62 Z" fill="#b8231e"/><path d="M108 52 L116 66 L108 62 Z" fill="#b8231e"/><path d="M96 52 L100 72 L104 52 Z" fill="#e8590c"/><path d="M98 66 L100 80 L102 66 Z" fill="#ffd43b"/></g>
      <g><rect x="138" y="52" width="30" height="12" rx="2" fill="#c8b98a"/><rect x="146" y="46" width="14" height="6" fill="#1b4d7a"/><rect x="132" y="55" width="6" height="6" fill="#1b4d7a"/><rect x="168" y="55" width="6" height="6" fill="#1b4d7a"/></g>
      <g><rect x="30" y="70" width="26" height="10" rx="2" fill="#c8b98a"/><rect x="36" y="65" width="14" height="5" fill="#1b4d7a"/><rect x="25" y="73" width="5" height="5" fill="#1b4d7a"/><rect x="56" y="73" width="5" height="5" fill="#1b4d7a"/></g>''')

SCENES = {
    "tunnel": tunnel, "execution": execution, "mine": mine, "kyiv": kyiv,
    "boat": boat, "jet": jet, "gavel": gavel, "podium": podium,
    "asteroid": asteroid, "bitcoin": bitcoin, "ballot": ballot, "cannon": cannon,
    "gaia": gaia, "vial": vial, "rocket": rocket,
}

def scene(name):
    return SCENES[name]()
