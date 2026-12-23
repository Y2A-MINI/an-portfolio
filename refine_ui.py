"""Small design-study interactions: entirely synthetic, read-only and offline."""
from html import escape as e
from pathlib import Path
CSS="""
.vis-journey .vis-image,.vis-sequence .vis-image,.vis-pair .vis-image,.vis-diagram .vis-image,.vis-gallery .vis-image{min-height:0;overflow:visible}.vis-journey .vis-image>a,.vis-sequence .vis-image>a,.vis-pair .vis-image>a,.vis-diagram .vis-image>a,.vis-gallery .vis-image>a{height:100%;min-height:0;display:flex;align-items:center;justify-content:center}.vis-journey .vis-image img,.vis-sequence .vis-image img,.vis-pair .vis-image img,.vis-diagram .vis-image img,.vis-gallery .vis-image img{height:100%;max-height:100%;width:100%;object-fit:contain;min-height:0}.vis-journey .vis-image{height:clamp(310px,35vw,490px)}@media(max-width:760px){.vis-journey .vis-image{height:440px}.vis-journey .vis-tile:last-child .vis-image{height:240px}}
.decision-arrow{pointer-events:none}@media(max-width:520px){.decision-comparison .decision-arrow{width:24px;justify-self:center;display:block}}
.pf-context{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:0 1.4rem;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin:.85rem 0 1.15rem}
.pf-context div{min-width:0;padding:.55rem 0}.pf-context div:nth-child(-n+2){border-bottom:1px solid var(--line)}
.pf-context small,.pf-proof small{display:block;font-size:10px;color:#555;letter-spacing:.1em;line-height:1.6}.pf-context strong{display:block;font-size:13px;font-weight:500;line-height:1.6}
.pf-proof{margin:.8rem 0 1.2rem;padding:.65rem 0;border-bottom:1px solid var(--line);font-size:11px;color:#555;line-height:1.5}
.pf-study summary,.pf-study button{scroll-margin-top:95px;scroll-margin-bottom:28px}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto!important}}
.pf-study{margin:1.5rem 0;border-top:1px solid var(--ink);border-bottom:1px solid var(--line);padding:.7rem 0}
.pf-study h3{font-size:12px;letter-spacing:.1em;font-weight:500;margin:.2rem 0 .6rem}.pf-study p{font-size:12px;margin:.3rem 0;max-width:none}
.pf-study details{border:1px solid var(--line);padding:.55rem .75rem}.pf-study summary{cursor:pointer;font-size:13px;min-height:30px}
.pf-study .study-grid{display:grid;grid-template-columns:1fr 1.45fr;gap:1rem;align-items:start;margin:.85rem 0}.pf-study .study-lane{display:grid;gap:5px}.study-lane button{font:inherit;text-align:left;min-height:44px;border:1px solid var(--line);background:#fff;color:var(--ink);padding:.5rem .65rem;cursor:pointer}.study-lane button[aria-pressed=true]{border-color:var(--ink);background:var(--ink);color:var(--bg)}
.pf-study .study-pane{border:1px solid var(--line);background:#fff;padding:1rem;min-height:130px}.study-pane strong{display:block;font-size:18px;font-weight:500;line-height:1.5}.study-pane small{display:block;font-size:10px;color:#555}.study-pane p{margin:.7rem 0 0;font-size:13px}
.pf-study video{width:100%;max-width:240px;margin:.7rem auto;height:auto}.pf-study .study-vid{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:1rem}.pf-study .study-vid p{font-size:13px;line-height:1.7}
.profile-domain{font-size:13px;color:#555;margin-top:.4rem!important}.profile-practice{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin:1.4rem auto;max-width:640px}.profile-practice span{font-size:12px;padding:.65rem .3rem}.profile-practice span+span{border-left:1px solid var(--line)}.story-context{font-size:12px!important;color:#555;border-left:1px solid var(--line);padding-left:.8rem}
@media(max-width:520px){.pf-context{grid-template-columns:1fr;gap:0}.pf-context div{border-bottom:1px solid var(--line);padding:.4rem 0}.pf-context div:last-child{border-bottom:0}.pf-study .study-grid{grid-template-columns:1fr;gap:.5rem}.pf-study .study-vid{grid-template-columns:1fr}.profile-practice{grid-template-columns:repeat(2,1fr)}.profile-practice span:nth-child(3){border-left:0}.profile-practice span:nth-child(n+3){border-top:1px solid var(--line)}}
"""
S={
'wholesale':('卸先と受注担当の判断を分ける',[('卸先：商品を選択','商品を比較して選ぶ','数量と単価を確認してから注文へ。'),('管理：受注を確認','対応する注文を選ぶ','注文状態と未確認項目を見て処理対象を選ぶ。'),('管理：明細を承認','明細を確認して次へ','数量・金額を確認し、承認判断へ。')]),
'inventory':('在庫の数から、判断の根拠へ',[('在庫を見つける','DEMO-01｜販売可能数 120','架空例：拠点A 100＋拠点B 20。'),('取得時刻を確認','更新時刻・出所を確認','出所と鮮度を明示し、古い情報は再確認。'),('発注の判定','要確認｜判定の理由','架空例：30日売上 150。販売可能数との差を根拠として確認。')]),
'cs':('同じ受信箱で、対応の境界を見分ける',[('定型：配送状況','自動対応の対象','架空例。確認済みの情報で定型返信する対象。'),('例外：商品の不良','人による確認','架空例。会話と返信案を見て判断する対象。'),('送信後：返信あり','再確認','架空例。新しい返信があれば解決済みとは扱わない。')]),
'brain':('悩み別の傾向から、個票を読む',[('悩み：汚れが落ちない','質問のテーマ','分類の根拠となる質問の一覧へ。'),('AIボットの会話','「白い靴の黄ばみは落ちますか？」','架空の質問。回答の根拠を会話履歴で確認する。'),('スニーカー診断','試験診断の結果を見る','実績の公開用写真・試験診断の例。個票で状態と注意事項を確認する。')]),
'asklayer':('回答と配信の操作を分ける',[('回答者：1問ずつ','1 / 3｜選んで回答','架空例。選択肢と進み具合を示す。'),('運用者：配信前確認','配信OFF｜下書き','架空例。対象と設問を確認する。'),('運用者：集計','回答は版ごとに確認','架空例。異なる設問版の回答を混ぜない。')])}
def study(slug):
 if slug=='tamary':
  return '<section class="pf-study"><h3>INTERACTION / 提示する時間・選ぶ時間</h3><details><summary>実際のFigma試作の操作を見る</summary><div class="study-vid"><video controls playsinline preload="none" poster="../assets/selected-work/tamary-poster.jpg" src="../media/selected-work/tamary-membership-prototype.mp4"></video><div><p>会員証を開いて、QRを提示するまでの操作。</p><p>急ぐ操作を先に置き、特典を探す画面とは分けています。</p><small>実店舗での操作時間・効果は未計測。</small></div></div></details></section>'
 if slug not in S:return ''
 title,steps=S[slug]
 buttons=''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}" data-heading="{e(h)}" data-note="{e(n)}">{e(b)}</button>' for i,(b,h,n) in enumerate(steps))
 return f'''<section class="pf-study"><h3>DESIGN STUDY / {e(title)}</h3><details><summary>操作の考え方を試す（説明用・架空例）</summary><div class="study-grid"><div class="study-lane">{buttons}</div><div class="study-pane" aria-live="polite"><small>選んだ場面</small><strong>{e(steps[0][1])}</strong><p>{e(steps[0][2])}</p></div></div><p>設計意図を示す説明用ミニ試作です。本番画面・実際の結果ではありません。実際の操作や送信は行いません。</p></details><script>(()=>{{const box=document.currentScript.closest('.pf-study');box.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{{box.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));box.querySelector('.study-pane strong').textContent=b.dataset.heading;box.querySelector('.study-pane p').textContent=b.dataset.note;}}));}})();</script></section>'''
def context(c):
 d=c['context']; return '<div class="pf-context">'+''.join(f'<div><small>{e(k)}</small><strong>{e(d[v])}</strong></div>' for k,v in [('利用者','audience'),('解決したい場面','problem'),('担当領域','area'),('私の設計判断','scope')])+'</div>'
def proof(c):
 return '<div class="pf-proof"><small>確認できている段階</small>'+e(c['context']['boundary'])+'</div>'
