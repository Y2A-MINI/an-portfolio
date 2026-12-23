"""PF visual design decisions: concept comparisons and annotated existing public/synthetic materials."""
import json
from pathlib import Path
from html import escape as e
from design_visuals import art as medium_art, CSS as VISUAL_CSS
from refine_ui import CSS as REFINE_CSS, context, proof, study
D=json.loads((Path(__file__).parent/'design-decisions.json').read_text())
CSS='''
/* Decision evidence is intentionally separate from the original full-size archive. */
.decision-section{scroll-margin-top:90px;margin:2.5rem 0 5.5rem;border-top:1px solid var(--ink);padding-top:1.1rem;color:var(--ink)}
.decision-section .decision-kicker{font-size:11px;letter-spacing:.14em;margin:0 0 .55rem;color:#555}
.decision-section h2{font-family:var(--serif);font-size:clamp(23px,3.3vw,43px);font-weight:500;line-height:1.45;letter-spacing:.01em;margin:.25rem 0 .7rem}
.decision-section .decision-statement{font-size:15px;line-height:1.7;margin:.5rem 0 1.25rem}
.decision-comparison{display:grid;grid-template-columns:1fr 2.2rem 1fr;gap:.6rem;align-items:stretch;margin:0 0 .45rem}
.decision-option{border:1px solid #ccc;display:flex;gap:.8rem;align-items:center;padding:.85rem;min-width:0;background:#fff}
.decision-option.chosen{border-color:var(--decision-accent);background:#fff;border-width:2px}
.decision-option img{width:54px;height:50px;object-fit:contain;flex:none;mix-blend-mode:multiply;margin:0!important;border:0!important}
.decision-option b{display:block;font-size:11px;font-weight:500;color:#565656;line-height:1.45}
.decision-option.chosen b{color:var(--decision-accent)}
.decision-option span{display:block;font:500 clamp(15px,1.7vw,21px)/1.45 var(--serif)}
.decision-arrow{align-self:center;text-align:center;font-size:26px;color:var(--decision-accent)}
.decision-caption{font-size:11px;line-height:1.55;color:#555;margin:.4rem 0 1.1rem}
.decision-board{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:1.3rem;align-items:start;margin:0}
.decision-primary{margin:0;padding:0;min-width:0}
.decision-primary a,.decision-detail a{display:block;min-width:0;text-decoration:none}.decision-primary a:focus-visible,.decision-detail a:focus-visible{outline:2px solid var(--ink);outline-offset:3px}.decision-primary img{width:100%;height:auto;display:block;border:1px solid #ddd;background:#fff}
.decision-evidence{display:grid;gap:.65rem;margin:0}
.decision-evidence h3{font:500 13px/1.5 var(--sans);letter-spacing:.07em;margin:0;color:#333}
.decision-detail{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.6rem;align-items:center;border-top:1px solid var(--line);padding:.6rem 0;min-width:0}
.decision-detail img{width:100%;height:86px;object-fit:contain;background:#fff;border:1px solid #ddd;margin:0;display:block}
.decision-detail b{display:block;font:500 13px/1.5 var(--sans);margin:0 0 .25rem}
.decision-detail p{font-size:11px;line-height:1.5;color:#555;margin:0}
.decision-detail .decision-n{color:var(--decision-accent);font-size:10px;margin-right:.35rem}
.decision-evidence.diagram .decision-detail{grid-template-columns:1fr}.decision-evidence.diagram img{height:auto;max-height:360px}
.decision-summary{display:block;border:1px solid var(--line);padding:.65rem .7rem;text-decoration:none;color:inherit;max-width:100%;margin-top:14px;background:#fff;line-height:1.5}
.decision-summary .decision-mini-label{display:block;font-size:10px;letter-spacing:.09em;color:#555;margin-bottom:4px}
.decision-summary .decision-mini-row{display:flex;align-items:center;gap:.5rem;font-family:var(--serif);font-size:15px;line-height:1.45}
.decision-summary .decision-mini-row img{width:80px!important;height:50px!important;object-fit:contain;border:0;margin:0!important;flex:none}
.decision-summary:hover,.decision-summary:focus-visible{border-color:var(--ink)}
.decision-summary .decision-mini-go{margin-left:auto;font-family:var(--sans);font-size:15px;flex:none}
.pf-role{font-family:var(--sans);font-size:clamp(13px,1.2vw,17px);letter-spacing:.08em;line-height:1.5;color:#333;margin:0 0 1rem;font-weight:500}
@media(max-width:800px){.decision-board{grid-template-columns:1fr;gap:1rem}.decision-detail{grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}.decision-detail img{height:108px}.decision-section{margin-bottom:3.4rem}.decision-summary{margin-top:10px}.decision-board .decision-primary img{max-height:none}}
@media(max-width:520px){.decision-comparison{grid-template-columns:1fr;gap:.3rem}.decision-arrow{transform:rotate(90deg);font-size:19px;line-height:1}.decision-option{padding:.55rem .65rem}.decision-option img{width:44px;height:40px}.decision-section h2{font-size:24px}.decision-detail img{height:85px}}
'''
CSS += VISUAL_CSS + REFINE_CSS
def visual(slug):
 c=D[slug];root='../';color=e(c['color']);diagram=c['kind']=='diagram';
 def img(key,alt):
  source=f'{root}{e(c[key])}'; picture=f'<img src="{source}" alt="{e(alt)}" loading="lazy" decoding="async">'
  return f'<a href="{source}" target="_blank" rel="noopener" aria-label="{e(alt)}を拡大（別タブ）">{picture}</a>' if key=='main' else picture
 options=f'''<div class="decision-comparison"><div class="decision-option">{img('before_icon','比較案の模式図')}<div><b>比較案</b><span>{e(c['before'])}</span></div></div><span class="decision-arrow" aria-hidden="true">→</span><div class="decision-option chosen">{img('after_icon','採用案の模式図')}<div><b>採用した考え方</b><span>{e(c['after'])}</span></div></div></div>'''
 if diagram:
  detail=f'<div class="decision-detail"><a href="{root}{e(c["evidence"][0])}" target="_blank" rel="noopener" aria-label="原本の公開用設計図解を拡大（別タブ）"><img src="{root}{e(c["evidence"][0])}" alt="原本の公開用設計図解" loading="lazy"></a><div><b>公開用設計図解</b><p>実画面の代替ではなく、設計の考え方を示す図。</p></div></div>'
 else:
  detail=''.join(f'<div class="decision-detail"><a href="{root}{e(file)}" target="_blank" rel="noopener" aria-label="{e(label)}を拡大（別タブ）"><img src="{root}{e(file)}" alt="{e(label)}の実績素材抜粋" loading="lazy" decoding="async"></a><div><b><span class="decision-n">{j:02d}</span>{e(label)}</b><p>{e(note)}</p></div></div>' for j,(label,note,file) in enumerate(zip(c['labels'],c['notes'],c['evidence']),1))
 return f'''<section class="decision-section" id="design-decision" style="--decision-accent:{color}" aria-labelledby="decision-title"><p class="decision-kicker">DESIGN DECISION / 設計判断と意匠</p><h2 id="decision-title">{e(c['headline'])}</h2><p class="decision-statement">{e(c['decision'])}</p>{context(c)}{medium_art(slug)}<p class="visual-caption">{e(c['status'])} · 画像を選択すると拡大できます</p>{study(slug)}{options}<p class="decision-caption">比較は考え方を示す説明図であり、実際の旧画面ではありません。</p><details class="decision-explainer"><summary>判断と意匠の拡大図を見る</summary><div class="decision-board"><figure class="decision-primary">{img('main','実績素材と設計の見方：'+ '／'.join(c['flow']))}<figcaption class="decision-caption">{e(c['status'])}</figcaption></figure><aside class="decision-evidence{' diagram' if diagram else ''}" aria-label="判断と意匠が現れる場所"><h3>{'原本の公開用図解' if diagram else '判断と意匠が現れる場所'}</h3><p class="decision-caption" style="margin:0">画像を選択すると拡大できます。</p>{detail}</aside></div></details>{proof(c)}</section>'''
def summary(slug):
 c=D[slug];return f'''<a class="decision-summary" href="works/{slug}.html#design-decision"><span class="decision-mini-label">設計判断・素材の抜粋を見る</span><span class="decision-mini-row"><img src="{e(c['evidence'][0])}" alt="" loading="lazy">{e(c['after'])}<span class="decision-mini-go" aria-hidden="true">↗</span></span></a>'''
