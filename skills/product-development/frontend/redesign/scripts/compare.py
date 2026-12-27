"""Package 2–5 self-contained HTML studies as one offline comparison page."""
import argparse
from html import escape
from html.parser import HTMLParser
from pathlib import Path


class Title(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = False
        self.text = ""

    def handle_starttag(self, tag, attrs):
        self.active = tag == "title"

    def handle_endtag(self, tag):
        if tag == "title":
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.text += data


# Scripts, forms, network requests and top navigation are unnecessary in a study.
POLICY = """<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:; base-uri 'none'; form-action 'none'">"""

PAGE = r"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Compare design directions</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#edece8;color:#222727;font:15px/1.45 system-ui,sans-serif}
main,header,footer{max-width:1720px;margin:auto;padding:20px clamp(12px,3vw,50px)}
header,nav,footer,section{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
header{justify-content:space-between;border-bottom:1px solid #cacbc4}
h1,h2{margin:0;font-size:17px;letter-spacing:-.02em}h2{margin-bottom:10px}
button,textarea,select{font:inherit;background:white;color:inherit;border:1px solid #adafa9;
 border-radius:7px;padding:10px 14px;min-height:44px;max-width:100%}
button,select{cursor:pointer}
button:hover{border-color:#1e4339}button[aria-pressed=true],#copy{background:#1c473c;color:white;border-color:#1c473c}
:focus-visible{outline:3px solid #a54709;outline-offset:3px}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:24px}
article{min-width:0}article[hidden]{display:none}
.stage{position:relative;overflow:hidden;margin:auto;box-shadow:0 3px 14px #0001;background:white}
iframe{border:0;transform-origin:top left;display:block}
footer{align-items:end;border-top:1px solid #cacbc4}
label{display:grid;gap:5px;font-weight:600;max-width:100%}
label.grow{flex:1 1 300px}textarea,select{font-weight:400}
p{width:100%;margin:0;font-size:14px;color:#46504e}
</style>
<header><h1>Design directions</h1>
<nav aria-label="Visible directions"><button data-view="all" aria-pressed="true">Compare</button></nav>
<section aria-label="Preview size"><button data-size="desktop" aria-pressed="true">Desktop</button>
<button data-size="mobile" aria-pressed="false">Mobile</button></section>
<p>Static studies · Select a letter for a larger view. Scroll inside each preview to inspect the full layout.</p></header>
<main><!--DRAFTS--></main>
<footer>
<label>Direction<select id="choice"><option>Explore another direction</option></select></label>
<label class="grow">Feedback<textarea id="notes" rows="2" placeholder="Keep the layout from A, use B’s type, simplify the header."></textarea></label>
<button id="copy">Copy feedback</button>
<p id="status" role="status">Paste your feedback into the conversation. Nothing is sent or saved automatically.</p>
<textarea hidden readonly id="manual" aria-label="Feedback to copy"></textarea>
</footer>
<script>
const cards = [...document.querySelectorAll('article')];
const choice = document.querySelector('#choice');
const nav = document.querySelector('nav');
let mobile = false;
function resize(){
  const [w,h] = mobile ? [390,844] : [1440,900];
  for (const card of cards) {
    if (card.hidden) continue;
    const scale = Math.min(1,card.clientWidth/w);
    const stage = card.querySelector('.stage'), frame = stage.firstElementChild;
    stage.style.width = w*scale+'px'; stage.style.height = h*scale+'px';
    frame.width = w; frame.height = h; frame.style.transform = 'scale('+scale+')';
  }
}
cards.forEach(card=>{
  const name = card.querySelector('h2').textContent;
  const b = document.createElement('button');
  b.textContent = card.id; b.dataset.view = card.id; b.title = name;
  b.setAttribute('aria-pressed','false'); nav.append(b);
  choice.add(new Option(name,name));
});
choice.add(new Option('Combine directions'));
for (const key of ['view','size']) {
  const buttons = document.querySelectorAll('[data-'+key+']');
  buttons.forEach(b=>b.onclick=()=>{
    buttons.forEach(x=>x.setAttribute('aria-pressed', String(x===b)));
    if (key==='view') cards.forEach(c=>c.hidden=b.dataset.view!=='all' && c.id!==b.dataset.view);
    else mobile=b.dataset.size==='mobile';
    resize();
  });
}
window.addEventListener('resize',resize);
resize();
document.querySelector('#copy').onclick = async ()=>{
  const message=[choice.value,document.querySelector('#notes').value.trim()].filter(Boolean).join(' — ');
  const status=document.querySelector('#status'), manual=document.querySelector('#manual');
  try {
    await navigator.clipboard.writeText(message);
    manual.hidden=true; status.textContent='Copied. Paste into the conversation to continue.';
  } catch {
    manual.hidden=false; manual.value=message; manual.select();
    status.textContent='Copy the selected text and paste it into the conversation.';
  }
};
</script></html>
"""


def card(letter, path):
    doc = path.read_text(encoding="utf-8")
    parser = Title()
    parser.feed(doc)
    title = escape(parser.text.strip() or path.stem)
    body = escape("<!doctype html>" + POLICY + doc)
    return (f'<article id="{letter}"><h2>{letter} · {title}</h2>'
            f'<div class="stage"><iframe sandbox title="{letter} · {title}" '
            f'srcdoc="{body}"></iframe></div></article>')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("drafts", type=Path, nargs="+")
    p.add_argument("-o", "--output", type=Path, required=True)
    args = p.parse_args()
    if not 2 <= len(args.drafts) <= 5:
        p.error("Supply two to five HTML drafts.")
    if len({file.resolve() for file in args.drafts}) != len(args.drafts):
        p.error("Supply distinct drafts.")
    cards = [card(letter, file) for letter, file in zip("ABCDE", args.drafts)]
    with args.output.open("x", encoding="utf-8") as output:
        output.write(PAGE.replace("<!--DRAFTS-->", "".join(cards)))


if __name__ == "__main__":
    main()
