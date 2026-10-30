#!/usr/bin/env python3
"""Build the annotated courtroom: the scene image inside an SVG, with the facts on it.

The generated scene at 01-p13-nandakumar is atmosphere. On its own it carries one
caption and one sentence. This build puts the same image inside an SVG and draws on
it what a reader needs in order to answer a question: who is in the room, what
happened, why it happened, what came of it, and the source for each.

Two outputs, one data table:

  scene-nandakumar-annotated.svg   the plate. No script, no network, prints as drawn.
  scene-nandakumar.html            the same plate with the detail panel wired up.

The rule that keeps it honest: a pin whose identity the record does not give says so
on the plate. Two pins here say "not named in the record", and one says "to verify".
The image is a reconstruction and the plate says that too, once, at the top.

    python3 build_scene_annot.py
"""
import os

W = 1240
IMG_X, IMG_Y, IMG_W, IMG_H = 20, 108, 1200, 669
IMG_SRC = '../../../assets/img/01-p13-nandakumar.webp'  # from polity/audit/prototypes/; the book passes '../assets/img/...'
SANS = "DejaVu Sans, Verdana, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'DejaVu Serif', Palatino, serif"
INK, MUTE, RULE = '#12161a', '#5b6570', '#c9d0d6'
RED, BLUE, GOLD, PALE, CREAM = '#8c1c13', '#123a5c', '#7d6218', '#eef1f4', '#fdfcf8'

# A 1240 wide canvas shown at 980 scales by 0.79, so the house floor of 11 rendered
# px is 14 source px here. Nothing on this plate is drawn smaller than 14.
FLOOR = 14

# id, image x, image y, label, who, what happened, why, result, fact, source
PINS = [
    ('impey', 322, 150, 'The Chief Justice',
     'Elijah Impey, first Chief Justice of the Supreme Court at Fort William, appointed 1774 under the Regulating Act of 1773.',
     'He presides. The Court he sits in was created by royal charter, and the Council that governed Bengal was created by statute.',
     'One province now had two supremacies: a Court by charter and a Council by statute, with nothing saying which prevailed.',
     'He presides over the trial of Maharaja Nandakumar for forgery.',
     'The Court refused to register the Council\u2019s regulations in 1775, the same year as the hanging.',
     'Chapter 1, the six pillars: "One Chief Justice, Elijah Impey, and three judges."'),
    ('accused', 800, 400, 'The accused',
     'Maharaja Nandakumar.',
     'He stands at the bar on a charge of forgery, before the Supreme Court of Judicature at Calcutta.',
     'The charge was a private crime tried in a charter Court, in a province where the same acts could also be read as revenue business, and revenue was the Council\u2019s.',
     'The Court hanged him in 1775.',
     'The Governor-General\u2019s friends called the hanging "murder by law", and the quarrel became a statute in 1781.',
     'Chapter 1: "The Court hanged Maharaja Nandakumar for forgery, in 1775."'),
    ('counsel', 930, 345, 'Counsel at the bar',
     'Not named in the record this book carries.',
     'Advocates address the bench from beside the accused, and the trial is reported as a trial, with a charge, evidence and a verdict.',
     'A chartered Court needed pleaders, and the pleaders needed the Court to be the highest authority in the province.',
     'The record of the trial is the reason the affair is a fact and not a rumour.',
     'The plate does not name this man, because the page does not name him. Naming him would be an invention.',
     'to verify: counsel of record, 1775. Not in PACK-01.'),
    ('sepoys', 545, 420, 'The Company\u2019s sepoys',
     'Soldiers of the Governor-General in Council.',
     'They stand in the room in 1775. Four years later they do more than stand: the Council answers the Court\u2019s writs with the Company\u2019s armed sepoys.',
     'The Council had revenue and an army. The Court had a charter and no force. The conflict was settled by whichever of the two could be enforced.',
     'Both governed Bengal in 1779. Parliament stopped it in 1781.',
     'A Court whose writs are answered by troops is not the highest authority, whatever the charter says.',
     'Chapter 1, defect 3: "SEPOYS: Hastings answered the writs with the Company\u2019s own armed sepoys."'),
    ('gallery', 1050, 470, 'The town in the room',
     'Calcuttans, named and unnamed, watching.',
     'The gallery is full, and the trial is public in a way the Council\u2019s own proceedings were not.',
     'A public trial is the Court\u2019s one advantage in the contest: it makes the case a matter of record instead of a minute in a council chamber.',
     'The Court kept the town and lost the treasury. That sentence is the settlement of 1781 in one line.',
     'Publicity did not save the Court\u2019s jurisdiction over revenue, and it is why the affair is remembered.',
     'Chapter 1: "The Court kept the town and lost the treasury."'),
    ('punkah', 700, 120, 'The punkah above the bench',
     'A servant, out of the frame, pulling the cord.',
     'The cloth fan is a fixture of a Calcutta room in the 1770s, and it is here for that reason only.',
     'Nothing in this object decides anything. It dates the room.',
     'No bearing on the law, and the plate says so rather than implying a meaning it has not got.',
     'Atmosphere in a generated scene: the plate marks what is decoration and what is evidence.',
     'Reconstruction. See the note at the top of the plate.'),
    ('arch', 865, 250, 'The door out of the room',
     'The way the quarrel left Calcutta.',
     'The dispute did not end in this room. It went to the Touchet Committee in 1780, to three petitions in 1781, and to Parliament.',
     'A Court and a Council cannot both be supreme. When the quarrel could not be settled inside the province, it was settled by statute.',
     'The Amending Act of 1781 put revenue and official acts beyond the Court, and the executive won.',
     '1788 to 1795: Hastings impeached, and acquitted on every charge.',
     'Chapter 1, Act 2: "FROM THE GALLOWS TO THE STATUTE", and the pillars after 1781.'),
    ('boy', 1080, 92, 'The spectator on the balcony',
     'Not named in the record.',
     'He watches from above, as the gallery does from below.',
     'The room has two audiences, the floor and the balcony, and neither is a party to the case.',
     'No bearing on the verdict.',
     'Unnamed people in a generated scene stay unnamed. The plate does not dress a bystander as a witness.',
     'Reconstruction.'),
]

# the chain that the room produced, drawn under the image
CHAIN = [
    ('1773', 'Regulating Act', 'A Supreme Court is created, and a Council with four votes against the Governor-General.'),
    ('1774', 'The Court sits', 'One Chief Justice, Elijah Impey, and three judges at Fort William.'),
    ('1775', 'Nandakumar hanged', 'Forgery, tried in the charter Court. The Court also refuses to register the Council\u2019s regulations.'),
    ('1779', 'Writs and sepoys', 'The Court\u2019s writs at Cossijurah and Patna are answered with the Company\u2019s troops.'),
    ('1781', 'The Amending Act', 'Revenue matters and official acts are put outside the Court. The executive wins.'),
    ('1788', 'Impeachment', 'Hastings impeached, 1788 to 1795, and acquitted on every charge.'),
]


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wrap(text, chars):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) <= chars:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def txt(x, y, s, size=16, fill=INK, weight='normal', anchor='start', family=None, extra=''):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    fam = f' font-family="{family}"' if family else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}"'
            f'{fam}{a}{extra}>{esc(s)}</text>')


def plate_body(interactive):
    """The SVG body. `interactive` adds the data attributes and the tab stops."""
    o = []
    h = 108 + IMG_H + 30
    # header
    o.append(f'<rect x="0" y="0" width="{W}" height="108" fill="{PALE}"/>')
    o.append(txt(20, 40, 'The trial of Nandakumar, 1775: who is in the room, and what the room decided',
                 size=27, weight='bold', family=SERIF))
    o.append(txt(20, 66, 'A generated reconstruction, cut and annotated. Eight pins, each with who, what, why, result and source.',
                 size=16, fill=MUTE))
    o.append(txt(20, 88, 'Chapter 1, the Nandakumar scene. The reconstruction is atmosphere; the pins carry the record. '
                         'A pin that says not named in the record is exactly that.',
                 size=14, fill=MUTE))

    # the image
    o.append(f'<image href="{IMG_SRC}" x="{IMG_X}" y="{IMG_Y}" '
             f'width="{IMG_W}" height="{IMG_H}" preserveAspectRatio="xMidYMid slice"/>')
    o.append(f'<rect x="{IMG_X}" y="{IMG_Y}" width="{IMG_W}" height="{IMG_H}" fill="none" stroke="{RULE}"/>')

    # a soft vignette so the pins sit on a readable ground
    o.append('<defs><radialGradient id="vig" cx="50%" cy="45%" r="72%">'
             '<stop offset="55%" stop-color="#000" stop-opacity="0"/>'
             '<stop offset="100%" stop-color="#000" stop-opacity="0.34"/>'
             '</radialGradient>'
             '<filter id="pinshadow" x="-40%" y="-40%" width="180%" height="180%">'
             '<feDropShadow dx="0" dy="1.5" stdDeviation="1.6" flood-color="#000" flood-opacity="0.55"/>'
             '</filter></defs>')
    o.append(f'<rect x="{IMG_X}" y="{IMG_Y}" width="{IMG_W}" height="{IMG_H}" fill="url(#vig)"/>')

    # leader labels for the four pins that carry the argument, drawn always
    leaders = {'impey': (150, 120), 'accused': (1100, 640), 'sepoys': (250, 520), 'arch': (1105, 200)}
    for pid, (lx, ly) in leaders.items():
        pin = next(p for p in PINS if p[0] == pid)
        px, py = IMG_X + pin[1], IMG_Y + pin[2]
        o.append(f'<line x1="{px}" y1="{py}" x2="{lx}" y2="{ly}" stroke="#ffffff" stroke-width="1.4" '
                 f'stroke-opacity="0.8" stroke-dasharray="4 3"/>')
        label = pin[3]
        wlab = len(label) * 8.6 + 20
        o.append(f'<rect x="{lx - wlab / 2:.1f}" y="{ly - 15}" width="{wlab:.1f}" height="24" rx="4" '
                 f'fill="#12161a" fill-opacity="0.82"/>')
        o.append(txt(lx, ly + 2, label, size=15, fill='#ffffff', weight='bold', anchor='middle'))

    # the pins
    for i, p in enumerate(PINS, start=1):
        pid, px, py = p[0], IMG_X + p[1], IMG_Y + p[2]
        if interactive:
            data = (f' data-pin="{pid}" data-who="{esc(p[4])}" data-what="{esc(p[5])}" '
                    f'data-why="{esc(p[6])}" data-result="{esc(p[7])}" data-fact="{esc(p[8])}" '
                    f'data-source="{esc(p[9])}"')
            o.append(f'<g class="pin" role="button" tabindex="0" aria-label="Pin {i}: {esc(p[3])}"{data}>')
        else:
            o.append('<g class="pin">')
        o.append(f'<circle cx="{px}" cy="{py}" r="17" fill="{RED}" filter="url(#pinshadow)"/>')
        o.append(f'<circle cx="{px}" cy="{py}" r="17" fill="none" stroke="#ffffff" stroke-width="2"/>')
        o.append(txt(px, py + 6, str(i), size=18, fill='#ffffff', weight='bold', anchor='middle'))
        o.append('</g>')

    y = IMG_Y + IMG_H + 18

    # the chain
    o.append(txt(20, y + 20, 'What the room produced, in six dates', size=19, weight='bold', family=SERIF))
    y += 34
    for i, (year, head, body) in enumerate(CHAIN):
        colw = (W - 40) / 3
        cx = 20 + (i % 3) * colw
        cy = y + (i // 3) * 104
        o.append(f'<rect x="{cx + 4:.1f}" y="{cy}" width="{colw - 16:.1f}" height="92" rx="6" '
                 f'fill="#ffffff" stroke="{RULE}"/>')
        o.append(f'<rect x="{cx + 4:.1f}" y="{cy}" width="4" height="92" fill="{BLUE if i < 5 else RED}"/>')
        o.append(txt(cx + 20, cy + 30, year, size=24, weight='bold', fill=BLUE if i < 5 else RED, family=SERIF))
        o.append(txt(cx + 92, cy + 29, head, size=17, weight='bold'))
        for j, line in enumerate(wrap(body, 52)):
            o.append(txt(cx + 20, cy + 54 + j * 18, line, size=14, fill=INK))
    y += 2 * 104 + 6

    # the key: one line per pin, so the plate teaches with no script at all
    o.append(txt(20, y + 22, 'The eight pins, one line each', size=19, weight='bold', family=SERIF))
    y += 40
    for i, p in enumerate(PINS, start=1):
        o.append(f'<circle cx="34" cy="{y - 5}" r="11" fill="{RED}"/>')
        o.append(txt(34, y - 0.5, str(i), size=14, fill='#ffffff', weight='bold', anchor='middle'))
        o.append(txt(56, y, p[3], size=16, weight='bold'))
        short = p[7]
        for j, line in enumerate(wrap(short, 96)[:1]):
            o.append(txt(300, y, line, size=15, fill=INK))
        y += 26
    y += 8
    o.append(txt(20, y, 'Drawn from the chapter\u2019s own record. Where the record is silent the pin says so. '
                         'The image is a generated reconstruction and is labelled one.',
                 size=14, fill=MUTE))
    y += 26
    return ''.join(o), y


def build_svg(path):
    body, h = plate_body(interactive=False)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" '
           f'viewBox="0 0 {W} {h:.0f}" font-family="{SANS}" role="img" '
           f'aria-label="Annotated courtroom scene: the trial of Nandakumar, 1775, with eight numbered pins, '
           f'a six date chain and a key.">'
           f'<rect width="{W}" height="{h:.0f}" fill="{CREAM}"/>{body}</svg>')
    open(path, 'w', encoding='utf-8').write(svg)
    return svg, h


def build_html(path):
    """The interactive page. One plate, one panel, thirty lines of script, no library."""
    body, h = plate_body(interactive=True)
    svg = (f'<svg id="plate" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" '
           f'viewBox="0 0 {W} {h:.0f}" font-family="{SANS}">'
           f'<rect width="{W}" height="{h:.0f}" fill="{CREAM}"/>{body}</svg>')
    rows = '\n'.join(
        f'<li><button class="pinlink" data-pin="{p[0]}"><span class="n">{i}</span>'
        f'<span class="t">{esc(p[3])}</span><span class="s">{esc(p[7])}</span></button></li>'
        for i, p in enumerate(PINS, start=1))
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The trial of Nandakumar, 1775: an annotated plate</title>
<style>
  :root{{--ink:#12161a;--mute:#5b6570;--rule:#c9d0d6;--red:#8c1c13;--blue:#123a5c;--gold:#7d6218;--paper:#fdfcf8;--pale:#eef1f4}}
  *{{box-sizing:border-box}}
  body{{margin:0;background:#eceae4;color:var(--ink);font-family:"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.5}}
  .wrap{{max-width:1340px;margin:0 auto;padding:22px 16px 60px}}
  .top{{display:flex;gap:14px;align-items:baseline;flex-wrap:wrap;margin-bottom:14px}}
  h1{{font-family:Georgia,serif;font-size:22px;margin:0}}
  .hint{{font-size:13.5px;color:var(--mute)}}
  .stage{{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:18px;align-items:start}}
  @media (max-width:1050px){{.stage{{grid-template-columns:minmax(0,1fr)}}}}
  .plate{{background:var(--paper);border:1px solid var(--rule);overflow:hidden}}
  .plate svg{{display:block;width:100%;height:auto}}
  .pin{{cursor:pointer}}
  .pin:focus{{outline:none}}
  .pin:focus-visible circle:first-child{{stroke:#ffd15c;stroke-width:4}}
  .pin:hover circle:first-child{{fill:#b32218}}
  .pin.is-on circle:first-child{{fill:#7d6218}}
  aside{{position:sticky;top:14px;background:var(--paper);border:1px solid var(--rule);padding:18px 18px 14px}}
  aside .role{{font-family:Georgia,serif;font-size:19px;margin:0 0 2px}}
  aside .src{{font-size:12px;color:var(--mute);margin:0 0 12px}}
  aside dl{{margin:0}}
  aside dt{{font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--old,var(--mute));margin-top:12px;font-weight:700}}
  aside dd{{margin:3px 0 0;font-size:14.5px}}
  .empty{{font-size:14px;color:var(--mute)}}
  ol.key{{list-style:none;padding:0;margin:22px 0 0}}
  ol.key li{{margin:0 0 8px}}
  .pinlink{{display:grid;grid-template-columns:32px 210px minmax(0,1fr);gap:10px;align-items:baseline;width:100%;
    text-align:left;background:var(--paper);border:1px solid var(--rule);border-radius:6px;padding:9px 12px;cursor:pointer;font:inherit;color:inherit}}
  .pinlink:hover{{border-color:var(--red)}}
  .pinlink .n{{display:inline-block;width:22px;height:22px;border-radius:50%;background:var(--red);color:#fff;
    font-weight:700;font-size:13px;text-align:center;line-height:22px}}
  .pinlink .t{{font-weight:700;font-size:14.5px}}
  .pinlink .s{{font-size:13.5px;color:#2d3238}}
  @media (max-width:720px){{.pinlink{{grid-template-columns:32px minmax(0,1fr)}}.pinlink .s{{grid-column:2}}}}
  .foot{{margin-top:22px;font-size:13px;color:var(--mute);border-top:1px solid var(--rule);padding-top:12px}}
</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <h1>The trial of Nandakumar, 1775</h1>
    <span class="hint">Click a pin, or press Tab and Enter. The key under the plate carries the same detail without the script.</span>
  </div>

  <div class="stage">
    <div class="plate">{svg}</div>
    <aside id="panel" aria-live="polite">
      <p class="role">Eight pins</p>
      <p class="src">Who is in the room, what happened, why, and what came of it</p>
      <p class="empty">Pick a pin on the plate. Each one gives WHO, WHAT HAPPENED, WHY IT MATTERS, RESULT, THE FACT and the source line.</p>
    </aside>
  </div>

  <ol class="key">
{rows}
  </ol>

  <p class="foot">The image is a generated reconstruction and is labelled one in the chapter. Every fact on the plate is from
  the chapter's own record; a pin the record does not name says so. Built by
  <code>build_scene_annot.py</code>; the same data builds the static plate.</p>
</div>
<script>
(function () {{
  var panel = document.getElementById('panel');
  function show(g) {{
    if (!g) return;
    var d = g.dataset;
    panel.innerHTML =
      '<p class="role">' + g.getAttribute('aria-label').replace(/^Pin \\d+: /, '') + '</p>' +
      '<p class="src">' + d.source + '</p><dl>' +
      '<dt>Who</dt><dd>' + d.who + '</dd>' +
      '<dt>What happened</dt><dd>' + d.what + '</dd>' +
      '<dt>Why it matters</dt><dd>' + d.why + '</dd>' +
      '<dt>Result</dt><dd>' + d.result + '</dd>' +
      '<dt>The fact</dt><dd>' + d.fact + '</dd></dl>';
    Array.prototype.forEach.call(document.querySelectorAll('.pin.is-on'), function (p) {{ p.classList.remove('is-on'); }});
    g.classList.add('is-on');
  }}
  document.addEventListener('click', function (e) {{
    var g = e.target.closest ? e.target.closest('.pin, .pinlink') : null;
    if (!g) return;
    show(document.querySelector('.pin[data-pin="' + g.dataset.pin + '"]'));
  }});
  document.addEventListener('keydown', function (e) {{
    if (e.key !== 'Enter' && e.key !== ' ') return;
    var g = e.target.closest ? e.target.closest('.pin') : null;
    if (g) {{ e.preventDefault(); show(g); }}
  }});
}})();
</script>
</body>
</html>
"""
    open(path, 'w', encoding='utf-8').write(html)
    return len(html)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    if len(os.sys.argv) > 1:
        IMG_SRC = os.sys.argv[1]
    svg, h = build_svg(os.path.join(here, 'scene-nandakumar-annotated.svg'))
    n = build_html(os.path.join(here, 'scene-nandakumar.html'))
    print('plate  bytes', len(svg), 'height', round(h), 'pins', len(PINS))
    print('page   bytes', n)
    print('floor  source px', FLOOR, 'equals 11 rendered px at 980 display width')
