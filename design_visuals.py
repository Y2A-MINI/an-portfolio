"""Medium-specific visual evidence for the 16 PF works. Existing public/synthetic sources only."""
from html import escape as e
from pathlib import Path
import json
R=Path(__file__).parent
D=json.loads((R/'design-decisions.json').read_text())
# Paths and captions refer only to existing portfolio materials, not fabricated screenshots.
A='assets/'; S=A+'selected-work/'; K='images/kw/'; G='images/diagrams/'; P=A+'design-decisions/'
V={
 'tamary':('phone','会員QRを先に、特典は別の階層へ',[(S+'tamary-figma-home.png','会員ホーム','Figma'),(P+'tamary-detail-1.webp','先に提示するQR','素材抜粋'),(P+'tamary-detail-2.webp','特典・スタンプ','素材抜粋'),(P+'tamary-detail-3.webp','店頭のオレンジとストライプ','素材抜粋')]),
 'diagnosis':('journey','写真・判断・ケアへの導線',[(A+'diagnosis-current-20261221.png','写真から始める','公開画面'),(A+'diagnosis-real-result-20261221.png','結果・注意・ケア可否','公開用写真の試験診断'),(K+'dr-shin-cart.png','可能な場合のみ用品へ','用品画面素材')]),
 'drshin':('conversation','相談内容に合わせて入口を分ける',[(A+'drshin-public.jpg','相談の入口','公開画面'),(P+'drshin-detail-2.webp','相談範囲を案内','素材抜粋'),(S+'brain-bot-mock-20261022.jpg','回答の振り返り','管理モック')]),
 'storefront':('pair','共通の比較軸と、知りたい答え',[(S+'storefront-comparison-live-20261013.jpg','商品を比べる','公開画面'),(S+'storefront-faq-live-20261013.jpg','疑問を解消する','公開画面')]),
 'product-photos':('gallery','商品が変わっても同じ視覚のルール',[(K+'product-keeper.webp','KEEPER','商品画像'),(K+'product-shoelaces.webp','SHOELACES','商品画像'),(K+'product-eraser.webp','ERASER','商品画像')]),
 'wholesale':('sequence','選択から処理の判断まで',[(S+'wholesale-products-mock-20261013.jpg','商品を選ぶ','操作モック'),(A+'wholesale-current-synthetic-20261221.png','対応対象を見つける','架空データ'),(S+'wholesale-detail-mock-20261013.jpg','個別に確認・承認','操作モック')]),
 'inventory':('focus','在庫数だけでなく、次の判断が見える',[(A+'inventory-demo.png','在庫の出所・鮮度','架空データ'),(P+'inventory-detail-2.webp','確認が必要な例外','架空データ抜粋'),(A+'stockout-demo.png','発注の判定','架空データ')]),
 'cs':('workspace','一覧で選び、会話の隣で返信を判断',[(A+'brain-cs-inbox-synthetic.jpg','一覧と返信欄','合成データ'),(P+'cs-detail-1.webp','優先度・状態','合成データ抜粋'),(P+'cs-detail-2.webp','会話・返信','合成データ抜粋')]),
 'brain':('network','全体の傾向から、個票へ辿る',[(S+'brain-dashboard-mock-20261022.jpg','傾向とテーマの入口','設計モック'),(A+'brain-current-synthetic-20261221.png','個々の会話','合成データ'),(S+'brain-wireframe-diagnosis-20261116.jpg','診断の計測・個票の設計','PFワイヤー')]),
 'asklayer':('sequence','作成・回答・集計を分ける',[(A+'asklayer-dev-synthetic-response.png','回答者：一問ずつ進む','合成試験'),(A+'asklayer-current-synthetic-20261221.png','運用者：配信前確認','合成データ'),(A+'asklayer-dev-synthetic-analytics.png','集計・書き出し','合成試験')]),
 'analytics':('diagram','商品 × 時系列 × チャネル',[(P+'analytics-main.webp','改善する場所を選ぶ切り口','説明図'),(P+'analytics-source.webp','元の公開用設計図解','実画面ではない')]),
 'shiftai':('focus','制作と承認の状態が混ざらない',[(S+'broadcast-screen-recreated-20261012.png','案件と進行状況','再現・架空データ'),(P+'shiftai-detail-2.webp','日時・媒体の照合','素材抜粋'),(P+'shiftai-detail-3.webp','承認待ちの識別','素材抜粋')]),
 'sagyo-hisho':('diagram','作業記録を、再利用できるルールへ',[(P+'sagyo-hisho-main.webp','入力・ルール・人の判断','説明図'),(P+'sagyo-hisho-source.webp','元の公開用設計図解','守秘案件・実画面ではない')]),
 'ai-intro':('lesson','入口・章立て・具体例',[(G+'ai-intro-cover.png','まず不安を取る','勉強会資料'),(G+'ai-intro-agenda.png','全体を見渡す','勉強会資料'),(G+'ai-intro-content.png','身近な例から理解','勉強会資料')]),
 'yamaguchi':('event','ポスターの音・波を会場へ', [('images/yamaguchi/kv.png','キービジュアル','制作物'),('images/yamaguchi/entrance.jpg','会場入口','現地写真'),('images/yamaguchi/mosaic.jpg','展示と出会い','現地写真')]),
 'iwate':('event','写真の意匠・地図・会場の連続', [('images/iwate/kv.png','キービジュアル','制作物'),('images/iwate/map.png','会場案内','制作物'),('images/iwate/photo2.jpeg','写真と物産の展示','現地写真')]),
}
# Generated from publicly available materials only, compressed for web.
M=json.loads((R/'design-visual-assets.json').read_text()) if (R/'design-visual-assets.json').exists() else {}
def tile(a,root='',link=True,compact=False):
 src,label,status=a; out=M.get(src,{}); file=out.get('path',src); wh=f' width="{out["w"]}" height="{out["h"]}"' if out else ''
 im=f'<img src="{root}{e(file)}" alt="{e(label)}"{wh} loading="lazy" decoding="async">'
 if link: im=f'<a href="{root}{e(src)}" target="_blank" rel="noopener" aria-label="{e(label)}を拡大（別タブ）">{im}</a>'
 return f'<figure class="vis-tile"><div class="vis-image">{im}</div><figcaption><b>{e(label)}</b><small>{e(status)}</small></figcaption></figure>'
def art(slug,root='../',compact=False):
 mode,headline,tiles=V[slug]
 t=''.join(tile(a,root,link=not compact,compact=compact) for a in tiles)
 # text is a single relationship label; connectors visually distinguish sequence from parallel displays.
 return f'<div class="vis-art vis-{mode}{" vis-compact" if compact else ""}" style="--vis-color:{e(D[slug]["color"])}" data-visual-mode="{mode}">{t}</div>'
def featured():
 # deliberately distinct work types rather than leading with one app alone
 items=[('tamary','01 / 顧客体験・Figma','急ぐ操作と、選ぶ操作を分ける'),('inventory','07 / 業務設計・架空データ','数字と判断を同じ画面へ'),('yamaguchi','15 / 体験・意匠・制作物','グラフィックを空間へつなぐ')]
 cards=[]
 for slug,no,caption in items:
  mode,_,tiles=V[slug]
  # Focal detail, not an abstract generic icon: full object plus magnified decision/detail.
  if slug=='tamary': selected=[tiles[0],tiles[1],tiles[3]]
  elif slug=='inventory':selected=[tiles[0],tiles[1],tiles[2]]
  else:selected=tiles[:2]
  t=''.join(tile(a,'',link=False,compact=True) for a in selected)
  cards.append(f'<a class="feature-case feature-{slug}" href="works/{slug}.html#design-decision"><div class="feature-images">{t}</div><div class="feature-info"><span>{e(no)}</span><h3>{e(D[slug]["name"])}</h3><p>{e(caption)}</p><i aria-hidden="true">↗</i></div></a>')
 return '<section class="feature-spread" id="selected-proof" aria-label="設計判断と意匠の実績"><div class="feature-heading"><span>SELECTED DETAILS</span><span>判断が、形に現れる場所</span></div><div class="feature-grid">'+''.join(cards)+'</div></section>'
CSS='''
/* PF V2: visual first, layout responds to the medium rather than repetitive cards. */
.feature-spread{margin:2rem 0 0;border-top:1px solid var(--ink);scroll-margin-top:84px}
.feature-heading{display:flex;justify-content:space-between;gap:1rem;font-size:10px;letter-spacing:.12em;padding:.55rem 0;color:#444}
.feature-grid{display:grid;grid-template-columns:1.05fr 1.18fr 1fr;gap:1.2rem}
.feature-case{display:block;min-width:0;text-decoration:none;border-bottom:1px solid var(--ink);padding-bottom:.55rem;position:relative}
.feature-case:focus-visible{outline:2px solid var(--ink);outline-offset:4px}
.feature-images{display:grid;gap:5px;height:clamp(190px,19vw,280px);overflow:hidden;background:#fff;align-items:stretch}
.feature-images .vis-tile{min-height:0;margin:0;min-width:0}.feature-images .vis-image{height:100%;padding:0;overflow:hidden;flex:1;display:flex;align-items:center;justify-content:center}
.feature-images .vis-image img{height:100%;width:100%;object-fit:contain;display:block}.feature-images .vis-tile figcaption{display:none}
.feature-tamary .feature-images{grid-template-columns:.8fr 1fr;grid-template-rows:1fr 1fr;background:#fcf4e9}
.feature-tamary .vis-tile:first-child{grid-row:1/3}.feature-tamary .vis-tile:nth-child(2) img,.feature-tamary .vis-tile:nth-child(3) img{object-fit:contain}
.feature-inventory .feature-images{grid-template-columns:1fr 1fr;grid-template-rows:1.2fr .8fr;background:#f1f5f1}
.feature-inventory .vis-tile:first-child{grid-column:1/3}.feature-inventory .vis-tile:nth-child(2) img,.feature-inventory .vis-tile:nth-child(3) img{object-fit:contain}
.feature-yamaguchi .feature-images{grid-template-columns:.75fr 1.25fr;background:#edf0e9}.feature-yamaguchi .vis-tile:last-child img{object-fit:cover}
.feature-info{position:relative;padding-top:.45rem;padding-right:1.1rem}.feature-info span{display:block;font-size:10px;letter-spacing:.07em;color:#555;line-height:1.45}.feature-info h3{font:500 clamp(15px,1.5vw,22px)/1.3 var(--serif);margin:.28rem 0}.feature-info p{font-size:12px;line-height:1.4;margin:0;color:#333}.feature-info i{position:absolute;right:0;top:.42rem;font-style:normal;font-size:18px}
.feature-case:hover .feature-images{opacity:.91}.feature-spread + .note{margin-top:2.2rem;max-width:40em}
.vis-art{display:grid;gap:.75rem;align-items:start;margin:1.2rem 0 .3rem;background:transparent;min-width:0}
.vis-tile{margin:0;min-width:0;display:flex;flex-direction:column;align-items:stretch}
.vis-image{background:#fff;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;min-width:0;padding:8px}
.vis-image a{display:block;width:100%;min-width:0;line-height:0}.vis-image img{width:100%;height:auto;max-height:560px;object-fit:contain;display:block;margin:auto}.vis-tile figcaption{display:flex;gap:.5rem;justify-content:space-between;flex-wrap:wrap;margin:.4rem 0 .05rem;font-size:12px;line-height:1.5;color:#333;letter-spacing:0}.vis-tile figcaption b{font-weight:500}.vis-tile figcaption small{font-size:10px;color:#555}
.vis-phone{grid-template-columns:1.1fr 1fr 1fr;grid-template-rows:auto auto;align-items:stretch;background:color-mix(in srgb,var(--vis-color) 5%,white);padding:1rem}.vis-phone .vis-tile:first-child{grid-row:1/3}.vis-phone .vis-tile:first-child .vis-image{flex:1}.vis-phone .vis-tile:first-child img{max-height:550px}.vis-phone .vis-tile:nth-child(2){grid-column:2/4}.vis-phone .vis-tile:nth-child(2) img{max-height:220px}.vis-phone .vis-tile:nth-child(3) img,.vis-phone .vis-tile:nth-child(4) img{max-height:175px}
.vis-journey,.vis-sequence,.vis-gallery{grid-template-columns:repeat(3,minmax(0,1fr))}.vis-journey .vis-image,.vis-sequence .vis-image{height:clamp(160px,24vw,340px);position:relative}.vis-journey .vis-image img,.vis-sequence .vis-image img{height:100%;max-height:100%}.vis-journey .vis-tile:not(:last-child) .vis-image::after,.vis-sequence .vis-tile:not(:last-child) .vis-image::after{content:'→';position:absolute;right:-15px;top:50%;transform:translateY(-50%);background:var(--bg);color:var(--vis-color);font-size:22px;z-index:1;line-height:1.2}.vis-gallery .vis-image{border:0;padding:0;height:clamp(160px,24vw,355px)}.vis-gallery .vis-image img{height:100%;object-fit:contain}
.vis-conversation{grid-template-columns:.8fr 1.2fr;align-items:stretch}.vis-conversation .vis-tile:first-child{grid-row:1/3}.vis-conversation .vis-tile:first-child img{max-height:520px}.vis-conversation .vis-tile:nth-child(2) img{max-height:210px}.vis-conversation .vis-tile:nth-child(3) img{max-height:320px}
.vis-pair{grid-template-columns:1.15fr 1fr}.vis-pair .vis-image{height:clamp(180px,29vw,390px)}.vis-pair .vis-image img{height:100%}
.vis-focus,.vis-workspace,.vis-network,.vis-lesson{grid-template-columns:repeat(2,minmax(0,1fr))}.vis-focus .vis-tile:first-child,.vis-workspace .vis-tile:first-child,.vis-network .vis-tile:first-child,.vis-lesson .vis-tile:first-child{grid-column:1/3}.vis-focus .vis-tile:first-child img,.vis-network .vis-tile:first-child img,.vis-workspace .vis-tile:first-child img{max-height:480px}.vis-focus .vis-tile:not(:first-child) img,.vis-workspace .vis-tile:not(:first-child) img,.vis-network .vis-tile:not(:first-child) img{max-height:240px}.vis-network .vis-tile:not(:first-child) .vis-image{border-top:3px solid var(--vis-color)}.vis-lesson .vis-tile:first-child img{max-height:360px}.vis-lesson .vis-tile:not(:first-child) img{max-height:250px}
.vis-diagram{grid-template-columns:1.15fr 1fr}.vis-diagram .vis-image{height:clamp(220px,30vw,420px)}.vis-diagram .vis-image img{height:100%}
.vis-event{grid-template-columns:1fr 1.25fr;grid-template-rows:auto auto;align-items:stretch;background:color-mix(in srgb,var(--vis-color) 6%,white);padding:1rem}.vis-event .vis-tile:first-child{grid-row:1/3}.vis-event .vis-tile:first-child .vis-image{flex:1}.vis-event .vis-image{border:0;padding:0}.vis-event .vis-tile:first-child img{max-height:650px}.vis-event .vis-tile:not(:first-child) img{max-height:260px}
.visual-caption{font-size:11px;color:#555;margin:.4rem 0 1.4rem;line-height:1.6}.decision-section .decision-comparison{margin-top:1.3rem}.decision-explainer{border-top:1px solid var(--line);margin-top:1rem;padding-top:.4rem}.decision-explainer summary{font-size:13px;cursor:pointer;min-height:44px;display:list-item;align-content:center}.decision-explainer summary:hover{text-decoration:underline}.decision-explainer[open] .decision-board{margin-top:.6rem}
@media(max-width:760px){.feature-spread{margin-top:1.15rem}.feature-grid{grid-template-columns:1fr 1fr;gap:.7rem}.feature-images{height:150px}.feature-yamaguchi{grid-column:1/3;display:grid;grid-template-columns:1.25fr 1fr;gap:.7rem;align-items:center}.feature-yamaguchi .feature-images{height:124px}.feature-info h3{font-size:15px}.feature-info p{font-size:11px}.feature-info span{font-size:9px}.feature-heading{font-size:9px;letter-spacing:.02em}.feature-spread + .note{margin-top:1.5rem}.vis-art{gap:.6rem}.vis-phone{padding:.5rem;grid-template-columns:1fr 1fr}.vis-phone .vis-tile:first-child{grid-row:1/3;grid-column:1}.vis-phone .vis-tile:nth-child(2){grid-column:2}.vis-phone .vis-tile:nth-child(3){grid-column:2}.vis-phone .vis-tile:nth-child(4){grid-column:1/3}.vis-phone .vis-tile:nth-child(4) img{max-height:140px}.vis-journey,.vis-sequence{grid-template-columns:1fr}.vis-journey .vis-image,.vis-sequence .vis-image{height:215px}.vis-journey .vis-tile:not(:last-child) .vis-image::after,.vis-sequence .vis-tile:not(:last-child) .vis-image::after{display:none}.vis-gallery{grid-template-columns:repeat(2,minmax(0,1fr))}.vis-gallery .vis-tile:first-child{grid-column:1/3}.vis-gallery .vis-tile:first-child .vis-image{height:265px}.vis-conversation,.vis-pair,.vis-diagram,.vis-event{grid-template-columns:1fr;grid-template-rows:auto}.vis-conversation .vis-tile:first-child,.vis-event .vis-tile:first-child{grid-row:auto}.vis-event{padding:.5rem}.vis-event .vis-tile:first-child img{max-height:340px}.vis-pair .vis-image,.vis-diagram .vis-image{height:auto;min-height:150px}.vis-tile figcaption{font-size:11px;gap:.2rem}.vis-tile figcaption small{font-size:9px}.vis-image{padding:4px}.vis-lesson .vis-tile:not(:first-child) img{max-height:180px}}
@media(max-width:360px){.feature-images{height:125px}.feature-yamaguchi .feature-images{height:105px}.feature-info p{font-size:10px}}
'''
