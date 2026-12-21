#!/usr/bin/env python3
# 世界観: 余白を測る図面。PF自体は一枚の設計図面で、各実績は図面目録に載る一葉。
# 線・注釈・寸法は意味のあるものだけ（実際の余白、画像の実寸、画面の状態）。
# 画像は一切切り抜かない。全体を原寸比率で見せ、文字と画面の緊張は配置で作る。
import pathlib,hashlib
R=pathlib.Path(__file__).parent
# 素材はリポジトリ内の既存 assets/ images/ media/ を相対パスで指す
B="../"  # works/ の詳細ページから
ROOT=""  # トップから
CSS='''
@import url("https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600&family=Noto+Sans+JP:wght@400;500&display=swap");
:root{--bg:#FBFBFA;--ink:#050505;--line:#D7D7D7;--ease:cubic-bezier(.16,1,.3,1);
--serif:"Shippori Mincho","Hiragino Mincho ProN",serif;--sans:"Noto Sans JP",system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);line-height:1.9;font-size:15px;font-variant-numeric:tabular-nums}
::selection{background:#050505;color:#FBFBFA}
a{color:inherit;text-underline-offset:5px;touch-action:manipulation;-webkit-tap-highlight-color:rgba(5,5,5,.12)}
:focus-visible{outline:2px solid #050505;outline-offset:3px}
svg.arr{width:20px;height:12px;flex:none;transition:transform 180ms var(--ease)}
/* 操作部品は図面の言葉で：表のセル、検図の四角、見出し札。角丸・カプセル・影は使わない。
   押せるものは必ず墨の枠を持ち、触れると墨に反転する（これが唯一の合図） */
.skip{position:fixed;top:14px;left:14px;z-index:10;background:var(--bg);border:1px solid var(--ink);
padding:0 20px;min-height:48px;display:flex;align-items:center;font-size:12px;letter-spacing:.14em;
text-decoration:none;transform:translateY(-220%)}
.skip:focus{transform:none}
.ref{display:inline-flex;align-items:stretch;min-height:52px;border:1px solid var(--ink);background:var(--bg);
text-decoration:none;transition:background-color 160ms ease,color 160ms ease,transform 140ms var(--ease)}
.ref .k{display:flex;align-items:center;padding:0 14px 0 17px;border-right:1px solid var(--line);
font-size:11px;letter-spacing:.3em}
.ref .v{display:flex;align-items:center;padding:0 24px;font-family:var(--serif);font-size:17px;letter-spacing:.06em;line-height:1.4}
.ref .go{display:flex;align-items:center;padding:0 18px;border-left:1px solid var(--line)}
.ref:active{transform:scale(.98)}
/* 図面枠：ページそのものが一葉。内側の余白は飾りではなく、この設計の最初の判断 */
body::before{content:"";position:fixed;inset:14px;border:1px solid var(--ink);pointer-events:none;z-index:5}
header{position:fixed;top:14px;right:14px;z-index:6;display:flex;background:var(--bg);border-left:1px solid var(--ink);border-bottom:1px solid var(--ink)}
header a{display:flex;align-items:center;gap:11px;min-height:48px;text-decoration:none;font-size:12px;
letter-spacing:.14em;padding:0 26px;line-height:1;
transition:background-color 160ms ease,color 160ms ease,transform 140ms var(--ease)}
header a+a{border-left:1px solid var(--line)}
/* 検図欄の四角：今いる葉だけ塗る */
header a::before{content:"";width:6px;height:6px;border:1px solid currentColor;flex:none}
header a[aria-current="page"]::before{background:currentColor}
header a:active{transform:scale(.97)}
/* 話のある実績では右上Aboutがその実績の話を開く（2026-12-21歩夢）。
   Aboutの字はそのままに、行き先だけ小さく添えて押す前に読めるようにする */
header a small{font-size:10px;letter-spacing:.08em;line-height:1;white-space:nowrap;
border-left:1px solid var(--line);padding-left:11px}
/* 実績とその話は同じ切り替えを両画面で保持する（2026-12-21歩夢）。
   Works＝実績詳細、About｜この仕事の話＝話。今いる側は墨に塗って現在地を示す */
header a.sw[aria-current="page"]{background:var(--ink);color:var(--bg)}
header a.sw[aria-current="page"] small{border-left-color:rgba(251,251,250,.35)}
main{padding:0 7vw 0}
h1,h2,.dec{font-family:var(--serif);font-weight:500}
p{max-width:36em;margin:0 0 1em}
.small{font-size:11px;letter-spacing:.06em;line-height:2}
.vert{writing-mode:vertical-rl;font-family:var(--serif);letter-spacing:.42em}
/* ---- 表紙 ---- */
.cover{min-height:100svh;position:relative;padding-top:16vh}
/* 縦組みは本文の外の余白に置く。罫・表題欄に食い込ませない（高さ固定で折り返さない） */
.cover .vert{position:absolute;right:-32px;top:13vh;font-size:14px;letter-spacing:.3em;
line-height:1;margin:0;white-space:nowrap}
.cover h1{font-size:clamp(44px,8.2vw,118px);line-height:1.24;letter-spacing:.01em;margin:0}
/* 二行の間の余白。意図は残し、題字として一塊に読めるまで詰める（2026-12-21歩夢） */
.cover h1 .gap{display:block;height:.32em}
.cover h1 em{font-style:normal;border-bottom:1px solid var(--ink);padding-bottom:.06em}
.cover .note{margin-top:9vh;max-width:24em;font-size:13px}
/* 寸法線：余白そのものを測って見せる */
.dim{position:relative;border-top:1px solid var(--ink);margin:10vh 0 0;height:0}
.dim::before,.dim::after{content:"";position:absolute;top:-6px;width:1px;height:12px;background:var(--ink)}
.dim::before{left:0}.dim::after{right:0}
.dim span{position:absolute;top:-.9em;left:50%;transform:translateX(-50%);background:var(--bg);padding:0 18px;font-size:11px;letter-spacing:.2em;white-space:nowrap}
/* 表題欄：図面の右下に置く、あの表 */
.titleblock{margin:12vh 0 0 auto;width:min(430px,100%);border:1px solid var(--ink);font-size:11px}
.titleblock div{display:grid;grid-template-columns:7em 1fr;border-bottom:1px solid var(--line)}
.titleblock div:last-child{border:0}
.titleblock b{font-weight:400;letter-spacing:.3em;padding:9px 14px;border-right:1px solid var(--line)}
.titleblock span{padding:9px 14px}
/* ---- 図面目録 ---- */
.index{margin:22vh 0 0}
.index h2,.sec{font-size:13px;font-family:var(--sans);letter-spacing:.5em;font-weight:500;margin:0 0 34px}
.index a{display:grid;grid-template-columns:4em 1fr auto 64px;gap:3vw;align-items:center;
padding:0 0 0 2px;min-height:76px;border-top:1px solid var(--line);text-decoration:none;
transition:background-color 160ms ease}
.index .go{align-self:stretch;display:flex;align-items:center;justify-content:center;
border-left:1px solid var(--line);transition:background-color 160ms ease,color 160ms ease}
.index a:active .go{background:var(--ink);color:var(--bg)}
.index a:last-child{border-bottom:1px solid var(--line)}
.index .no{font-size:11px;letter-spacing:.15em}
.index .nm{font-family:var(--serif);font-size:clamp(20px,3vw,34px);line-height:1.4}
.index .st{font-size:11px;text-align:right}
/* ---- 一葉ずつ。余白のリズムは均等にしない ---- */
.sheet{position:relative;margin-top:20vh}
.sheet:nth-of-type(odd){margin-top:15vh}
.sheet .vert{position:absolute;top:0;font-size:12px;color:var(--ink)}
.sheet.l .vert{left:-4.5vw}.sheet.r .vert{right:-4.5vw}
.dec{font-size:clamp(28px,4.2vw,58px);line-height:1.5;letter-spacing:.01em;margin:0 0 8vh;max-width:13em}
.sheet.r .dec{margin-left:auto}
figure{margin:0}
img,video{display:block;width:100%;height:auto;border:1px solid var(--line);background:#fff}
figcaption{font-size:11px;letter-spacing:.05em;margin-top:12px;display:flex;gap:2em;flex-wrap:wrap}
figcaption .px{margin-left:auto;letter-spacing:.15em}
.portrait{max-width:360px}.mid{max-width:78%}.off{margin-left:22%}.off2{margin-left:12%}
.sheet .meta{display:grid;grid-template-columns:repeat(3,auto);gap:0;width:fit-content;
border:1px solid var(--ink);font-size:11px;margin-bottom:6vh}
.sheet .meta span{padding:8px 18px}.sheet .meta span+span{border-left:1px solid var(--line)}
.sheet.r .meta{margin-left:auto}
.more{margin-top:6vh;max-width:none}
/* 画面の見出し札：下の罫に食い込ませ、押せる画面であることを札で示す */
.shot{position:relative;display:block;text-decoration:none}
.shot img{transition:border-color 160ms ease}
.shot .tag{position:absolute;right:0;bottom:0;transform:translateY(50%);display:flex;align-items:stretch;
min-height:42px;border:1px solid var(--ink);background:var(--bg);font-size:11px;letter-spacing:.14em;line-height:1;
transition:background-color 160ms ease,color 160ms ease,transform 140ms var(--ease)}
.shot .tag span{display:flex;align-items:center;padding:0 16px}
.shot .tag .go{display:flex;align-items:center;padding:0 14px;border-left:1px solid var(--line)}
.shot:active .tag{transform:translateY(50%) scale(.97)}
figure.linked figcaption{margin-top:36px}
/* 部：16図を4つの束に分ける。目録も本文も同じ分け方で、数が増えても迷子にならない */
.index h3{display:flex;align-items:baseline;gap:2em;margin:9vh 0 18px;font-size:11px;letter-spacing:.3em;font-weight:500}
.index h3:first-of-type{margin-top:0}
.index h3 b{font-family:var(--serif);font-size:22px;font-weight:500;letter-spacing:.08em}
.index h3 span{margin-left:auto;letter-spacing:.15em}
.part{margin-top:30vh;border-top:1px solid var(--ink);padding-top:22px;display:flex;align-items:baseline;gap:3vw}
.part .k{font-size:11px;letter-spacing:.4em}
.part h2{font-size:clamp(26px,3.6vw,46px);margin:0;letter-spacing:.04em}
.part .n{margin-left:auto;font-size:11px;letter-spacing:.2em;white-space:nowrap}
.part+.sheet{margin-top:12vh}
/* 画像待ちの枠：無い画面を作らない。図枠と寸法線と理由だけを置く */
.wait{border:1px solid var(--ink);min-height:340px;position:relative;display:flex;flex-direction:column;
justify-content:center;padding:8vh 7vw;background:var(--bg)}
.wait::before,.wait::after{content:"";position:absolute;left:7vw;right:7vw;height:1px;background:var(--line)}
.wait::before{top:34px}.wait::after{bottom:34px}
.wait .k{font-size:11px;letter-spacing:.5em;margin:0 0 18px}
.wait .t{font-family:var(--serif);font-size:clamp(24px,3.2vw,40px);line-height:1.6;margin:0;max-width:14em}
.wait .d{font-size:12px;margin:22px 0 0;max-width:32em}
.shot .wait{transition:background-color 160ms ease}
@media(hover:hover) and (pointer:fine){.shot:hover .wait{background:#F0F0EE}}
.poster{max-width:520px}.square{max-width:500px}
/* ---- 詳細 ---- */
.lead{padding:18vh 0 6vh;position:relative}
.lead h1{font-size:clamp(34px,5.6vw,76px);line-height:1.5;margin:0;max-width:12em}
h2.sec{margin-top:20vh}
/* 設計のメモ：題字の直後に置く控えめな見出し。大きな空きは作らない */
h2.sec.memo{margin-top:0;margin-bottom:26px}
.diagram{border-top:1px solid var(--ink)}
.row{display:grid;grid-template-columns:10em 1fr 1fr;gap:4vw;padding:26px 0;border-bottom:1px solid var(--line);align-items:baseline}
.row b{font-family:var(--serif);font-weight:500;font-size:22px}
.stack figure{margin-top:14vh}.stack figure:first-child{margin-top:0}
footer{margin:26vh 0 0;padding:26px 0 60px;border-top:1px solid var(--ink);
display:flex;justify-content:space-between;gap:4vw;font-size:11px;letter-spacing:.15em}
@media(hover:hover) and (pointer:fine){
header a:hover,.ref:hover{background:var(--ink);color:var(--bg)}
.ref:hover .k,.ref:hover .go,.shot:hover .tag .go{border-color:#454543}
.ref:hover svg.arr,.index a:hover svg.arr,.shot:hover svg.arr{transform:translateX(4px)}
.ref.back:hover svg.arr{transform:translateX(-4px)}
.index a:hover{background:#F0F0EE}
.index a:hover .go{background:var(--ink);color:var(--bg)}
.index a:hover .nm{text-decoration:underline;text-underline-offset:8px;text-decoration-thickness:1px}
.shot:hover img{border-color:var(--ink)}
.shot:hover .tag{background:var(--ink);color:var(--bg)}}
/* キーボードでも触れたときと同じ反転（輪郭だけに頼らない） */
header a:focus-visible,.ref:focus-visible{background:var(--ink);color:var(--bg)}
.index a:focus-visible{background:#F0F0EE}.index a:focus-visible .go{background:var(--ink);color:var(--bg)}
.shot:focus-visible img{border-color:var(--ink)}.shot:focus-visible .tag{background:var(--ink);color:var(--bg)}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}
a,svg.arr,.shot .tag{transition:background-color 120ms ease,color 120ms ease!important}
a:hover svg.arr,a:focus-visible svg.arr{transform:none!important}
.ref:active,header a:active{transform:none}.shot:active .tag{transform:translateY(50%)}}
@media(max-width:760px){body::before{inset:8px}header{top:8px;right:8px}main{padding:0 8vw}
/* スマホは縦組みを重ねない。表紙の頭に、罫を添えた横組みの注記として置く */
.cover .vert{position:static;writing-mode:horizontal-tb;white-space:normal;font-size:12px;
letter-spacing:.14em;line-height:2.1;margin:0 0 6vh;max-width:22em;border-left:1px solid var(--ink);padding-left:14px}
/* 題字は一行が画面に収まる大きさに（9文字×9vw < 本文84vw） */
.cover h1{font-size:9vw}
.sheet .vert{display:none}.mid{max-width:100%}.off,.off2{margin-left:0}
.row{grid-template-columns:1fr;gap:2px}.index a{grid-template-columns:3em 1fr 48px;gap:4vw;min-height:68px}.index .st{display:none}
.ref .v{padding:0 18px}.ref .go{padding:0 14px}header a{padding:0 20px}
.sheet,.sheet:nth-of-type(odd){margin-top:14vh}.part{margin-top:20vh}.portrait{max-width:82%}.wait{min-height:260px;padding:7vh 8vw}}
/* ---- トップは表紙と目録だけ。案件の本文は詳細の一葉で読む ---- */
.cover{min-height:auto;padding-top:13vh}
.cover .note{margin-top:6vh}.dim{margin-top:6vh}.titleblock{margin-top:7vh}
.cover .toindex{margin-top:5vh}
.index{margin-top:14vh;scroll-margin-top:70px}
.index .how{font-size:12px;margin:-14px 0 4vh;max-width:34em}
.index h3{margin:7vh 0 0;padding-bottom:14px;border-bottom:1px solid var(--ink)}
.index h3:first-of-type{margin-top:0}
/* 目録は図面の台帳。二列の罫の中に、図番・小図・判断一行を置く。カードにはしない */
.ledger{display:grid;grid-template-columns:1fr 1fr;column-gap:4vw}
.index .ledger a{display:grid;grid-template-columns:132px 1fr 44px;gap:20px;align-items:center;
min-height:0;padding:18px 0 18px 2px;border-top:0;border-bottom:1px solid var(--line)}
.index .ledger a:last-child{border-bottom:1px solid var(--line)}
/* 小図：切り抜かない。図枠の中で全体を縮尺表示する（contain） */
.thumb{width:132px;height:96px;border:1px solid var(--line);background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden;transition:border-color 160ms ease}
.thumb img{width:100%;height:100%;object-fit:contain;border:0;background:transparent}
.thumb.waiting{background:var(--bg);border-color:var(--ink);font-size:10px;letter-spacing:.35em;text-align:center;line-height:2;padding:6px}
.index .tx{min-width:0}
.index .no{display:block;font-size:10px;letter-spacing:.18em;margin-bottom:5px}
.index .nm{display:block;font-size:19px;line-height:1.45}
.index .jd{display:block;font-size:12px;line-height:1.8;margin-top:6px}
.index .st{display:block;font-size:10px;letter-spacing:.06em;margin-top:7px;text-align:left}
.index .ledger .go{align-self:stretch;min-height:96px}
.index a:active{transform:scale(.995)}
/* 詳細の送り：前の図／目録／次の図を一枚の表に */
.pager{display:grid;grid-template-columns:1fr auto 1fr;border:1px solid var(--ink);margin-top:12vh}
.pager a{display:flex;flex-direction:column;gap:4px;padding:20px 22px;text-decoration:none;min-height:96px;justify-content:center;
transition:background-color 160ms ease,color 160ms ease,transform 140ms var(--ease)}
.pager a+a{border-left:1px solid var(--line)}
.pager .k{font-size:10px;letter-spacing:.3em}
.pager .v{font-family:var(--serif);font-size:18px;line-height:1.5}
.pager .next{text-align:right;align-items:flex-end}
.pager .home{align-items:center;text-align:center}
.pager a:active{transform:scale(.99)}
.pager .none{padding:20px 22px;min-height:96px;display:flex;align-items:center;font-size:10px;letter-spacing:.3em}
.pager .none+.home{border-left:1px solid var(--line)}
@media(hover:hover) and (pointer:fine){
.index .ledger a:hover .thumb{border-color:var(--ink)}
.pager a:hover{background:var(--ink);color:var(--bg)}}
.index .ledger a:focus-visible .thumb{border-color:var(--ink)}
.pager a:focus-visible{background:var(--ink);color:var(--bg)}
@media(max-width:900px){.ledger{grid-template-columns:1fr}}
@media(max-width:760px){
.index .ledger a{grid-template-columns:96px 1fr 40px;gap:16px;padding:16px 0 16px 2px}
.thumb{width:96px;height:76px}.index .ledger .go{min-height:76px}
.index .st{display:block}.index .nm{font-size:17px}
.pager{grid-template-columns:1fr}.pager a+a,.pager .none+.home{border-left:0;border-top:1px solid var(--line)}
.pager .next{text-align:left;align-items:flex-start}.pager a,.pager .none{min-height:72px}}

/* 遷移図：図面の配線図。画面は札、遷移は線と操作の言葉。押すと下の台に実寸で開く */
.flow{margin-top:6vh;border:1px solid var(--ink);padding:28px 28px 8px}
.flow .fnote{font-size:12px;max-width:38em;margin:0 0 26px}
.nodes{display:flex;align-items:stretch;gap:0;overflow-x:auto;padding:4px 2px 18px;scrollbar-width:thin}
.node{flex:1 0 150px;max-width:230px;background:var(--bg);border:1px solid var(--line);padding:10px;text-align:left;cursor:pointer;font-family:var(--sans);color:var(--ink);transition:border-color 160ms ease,background-color 160ms ease,transform 140ms var(--ease)}
.node img{width:100%;height:92px;object-fit:contain;border:0;background:#fff}
.node .nk{display:block;font-size:10px;letter-spacing:.25em;margin-top:10px}
.node .nv{display:block;font-family:var(--serif);font-size:16px;line-height:1.5;margin-top:2px}
.node[aria-pressed="true"]{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.node:active{transform:scale(.98)}
.edge{flex:0 0 92px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:0 4px}
.edge i{display:block;width:100%;height:1px;background:var(--ink);position:relative}
.edge i::after{content:"";position:absolute;right:0;top:-3px;border-left:7px solid var(--ink);border-top:3.5px solid transparent;border-bottom:3.5px solid transparent}
.edge.rel i{background:var(--line)}.edge.rel i::after{display:none}
.edge span{font-size:10px;letter-spacing:.04em;text-align:center;line-height:1.7}
.stage{margin-top:10px}
.stage figure{display:none}
.stage figure.on{display:block;animation:stagein 200ms var(--ease)}
@keyframes stagein{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.fnav{display:flex;gap:14px;flex-wrap:wrap;align-items:center;margin:24px 0 20px}
.fnav button{min-height:48px;border:1px solid var(--ink);background:var(--bg);padding:0 20px;font-family:var(--sans);font-size:12px;letter-spacing:.1em;cursor:pointer;transition:background-color 160ms ease,color 160ms ease,transform 140ms var(--ease)}
.fnav button:active{transform:scale(.97)}.fnav button:disabled{opacity:.35;cursor:default}
.fnav .pos{font-size:11px;letter-spacing:.2em;margin-left:auto}
@media(hover:hover) and (pointer:fine){.node:hover{border-color:var(--ink)}.fnav button:not(:disabled):hover{background:var(--ink);color:var(--bg)}}
.node:focus-visible,.fnav button:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
@media(prefers-reduced-motion:reduce){.stage figure.on{animation:none}.node:active,.fnav button:active{transform:none}}
@media(max-width:760px){.flow{padding:20px 16px 4px}.node{flex-basis:128px}.edge{flex-basis:70px}}

/* ---- この仕事の話：雑誌のクロストーク（2026-12-21歩夢、AH.H cross_talk_18参考）
   PROFILEで二人を見せ、あとは地続きの会話だけ。背景色・場面の見出し・まとめのセルは置かない
   （2026-12-21歩夢）。丸いアイコンの隣に、罫で描いた長方形の吹き出しと小さな尾。
   左の人（お店）と右の人（AN）でアイコンの位置も入れ替える。写真は会話の途中にそのまま入る ---- */
.story{max-width:760px;margin:0 auto}
.story .cast{display:grid;grid-template-columns:1fr 1fr;gap:7vw;margin:8vh 0 0}
.story .cast .k{font-size:11px;letter-spacing:.34em;margin:0 0 4vh;grid-column:1/-1}
.story .person{text-align:center}
.story .person .face{width:132px;height:132px;border-radius:50%;object-fit:cover;object-position:50% 28%;
display:block;margin:0 auto;border:1px solid var(--line)}
.story .person .plate{width:132px;height:132px;border-radius:50%;border:1px solid var(--ink);
display:flex;align-items:center;justify-content:center;margin:0 auto;font-family:var(--serif);font-size:40px}
.story .person b{display:block;font-family:var(--serif);font-weight:600;font-size:20px;letter-spacing:.12em;margin:20px 0 8px}
.story .person p{font-size:12px;line-height:2;margin:0 auto;max-width:22em}
.story .hero{margin:10vh auto 0;max-width:620px}
.story .hero img,.story .shot img,.story .shot video{width:100%;display:block}
.story .hero figcaption,.story .shot figcaption{font-size:11px;letter-spacing:.06em;margin-top:12px;
display:flex;justify-content:space-between;gap:20px}
.talkflow{margin-top:12vh}
/* 会話の間（後日…）。見出しにはせず、中央に小さく置くだけ */
.talkflow .pause{margin:9vh 0;text-align:center;font-family:var(--serif);font-size:15px;letter-spacing:.34em}
.talk{display:flex;gap:20px;margin:0 0 34px;align-items:flex-start}
.talk .av{width:72px;height:72px;flex:none;border-radius:50%;object-fit:cover;object-position:50% 28%}
.talk .av.plate{display:flex;align-items:center;justify-content:center;
font-family:var(--serif);font-size:24px;border:1px solid var(--ink);color:var(--ink)}
/* 吹き出し：背景色は使わず、角丸にしない罫の長方形。尾も同じ罫で、アイコンの中心の高さでアイコンを指す */
.talk p{position:relative;flex:1;margin:0;max-width:none;background:var(--bg);border:1px solid var(--line);padding:24px 30px;
font-size:16px;line-height:2.1;letter-spacing:.02em}
.talk p::before{content:"";position:absolute;top:30px;width:12px;height:12px;background:var(--bg);transform:rotate(45deg)}
.talk p b{font-weight:600;letter-spacing:.08em;margin-right:.4em}
/* 左の人：アイコンが左、尾は左向き。右側に間合いを残す */
.talk.client{margin-right:11%}
.talk.client p::before{left:-7px;border-left:1px solid var(--line);border-bottom:1px solid var(--line)}
/* 右の人：アイコンが右、尾は右向き。文は読みやすく左寄せのまま */
.talk.an{flex-direction:row-reverse;margin-left:11%}
.talk.an p::before{right:-7px;border-top:1px solid var(--line);border-right:1px solid var(--line)}
.story .shot{margin:7vh auto;max-width:520px}
.story .shot.portrait{max-width:380px}
.story .shot.wide{max-width:none;margin-left:calc(50% - 50vw + 7vw);margin-right:calc(50% - 50vw + 7vw)}
.story .end{margin-top:13vh;border-top:1px solid var(--ink);padding-top:18px;font-size:12px;line-height:2;text-align:center;max-width:none}
/* 動的モーション：スクロールで会話が順に立ち上がり、写真は幕が上がるように開く。
   opacity / transform / clip-path だけ、既存 --ease。JSなし・reduced-motionでは全部見える */
.js .reveal{opacity:0;transform:translateY(34px);
transition:opacity 760ms var(--ease) var(--d,0ms),transform 760ms var(--ease) var(--d,0ms)}
.js .reveal.in{opacity:1;transform:none}
.js .talk .av{transform:scale(.82);transition:transform 760ms var(--ease) var(--d,0ms)}
.js .talk.in .av{transform:none}
/* 吹き出しは話者の側から入る */
.js .talk.client.reveal{transform:translate(-26px,30px)}
.js .talk.an.reveal{transform:translate(26px,30px)}
.js .talk.reveal.in{transform:none}
/* clip-pathで全体を切り隠すとIntersectionObserverが交差を検知できず空白のまま残る（2026-12-21動画） */
.js .wipe{opacity:0;transform:translateY(44px) scale(.985);transition:opacity 900ms var(--ease) var(--d,0ms),transform 900ms var(--ease) var(--d,0ms)}
.js .wipe.in{opacity:1;transform:none}
.js .wipe img,.js .wipe video{transform:scale(1.03);transition:transform 1300ms var(--ease) var(--d,0ms)}
.js .wipe.in video{transform:none}
.js .wipe.in img{transform:none}
.story .shot:has(video){max-width:420px}
@media(prefers-reduced-motion:reduce){.js .reveal,.js .talk.client.reveal,.js .talk.an.reveal,.js .talk .av,.js .wipe,.js .wipe img,.js .wipe video{
opacity:1;transform:none;clip-path:none;transition:none}html{scroll-behavior:auto}}
@media(max-width:760px){.story .cast{gap:6vw}.story .person .face,.story .person .plate{width:96px;height:96px}
.talk{gap:14px;margin-bottom:26px}.talk .av{width:50px;height:50px;font-size:18px}
.talk p{font-size:15px;line-height:2;padding:18px 20px}.talk p::before{top:20px;width:10px;height:10px}
.talk.client p::before{left:-6px}.talk.an p::before{right:-6px}
.talk.an{margin-left:7%}.talk.client{margin-right:7%}}
/* ---- About プロフィール（2026-12-21歩夢提示の形）----
   左に題字、右に円形の顔写真と名前、下に中央寄せの肩書きと順序。
   円は図面の中で唯一の曲線。寸法線と罫はそのまま残し、影・装飾は足さない */
.profile{padding-top:15vh}
/* PCでは全幅に広げない。題字と顔写真を一つの構図として中央に置く（2026-12-21歩夢）。
   提示画像の比率：題字と写真の間は題字一行の半分ほど、写真の下端と名前は題字の下線に揃える */
.profile .head{display:grid;grid-template-columns:auto auto;justify-content:space-between;
gap:64px;align-items:end;max-width:840px;margin:0 auto}
.profile .eyebrow{font-family:var(--serif);font-size:15px;letter-spacing:.14em;border-left:1px solid var(--ink);
padding-left:16px;line-height:1.6;margin:0 0 7vh}
.profile h1{font-size:clamp(42px,5.4vw,76px);line-height:1.24;letter-spacing:.01em;margin:0}
.profile h1 .gap{display:block;height:.32em}
.profile h1 em{font-style:normal;border-bottom:1px solid var(--ink);padding-bottom:.06em}
.profile figure{margin:0;text-align:center}
.profile figure img{width:min(220px,26vw);aspect-ratio:1;object-fit:cover;border-radius:50%;
border:1px solid var(--line);display:block;object-position:50% 28%}
.profile figcaption{font-family:var(--serif);font-weight:600;font-size:22px;letter-spacing:.12em;margin-top:20px}
.profile .intro{text-align:center;margin-top:9vh}
.profile .intro p{margin:0 auto;max-width:34em}
.profile .role{font-family:var(--serif);font-size:16px;letter-spacing:.08em}
.profile .seq{font-weight:600;font-family:var(--serif);font-size:17px;letter-spacing:.04em;
margin-top:3.2vh!important;max-width:none!important}
.profile .creed{margin-top:1.2vh!important;font-size:14px;line-height:2}
@media(max-width:760px){.profile{padding-top:12vh}.profile .head{gap:5vw;max-width:none;align-items:center}
.profile .eyebrow{font-size:12px;margin-bottom:5vh;padding-left:12px}
.profile h1{font-size:7.4vw}.profile figure img{width:29vw}
.profile figcaption{font-size:16px;margin-top:12px}
.profile .intro{margin-top:7vh}.profile .seq{font-size:14px;line-height:1.9}
.profile .role{font-size:14px}}
'''
# 画像: 既存PF selected-work（最新掲載）を正とし、ファイル名の日付で新旧を判定。
# (src, 注釈, 実寸, class) / videoは ("video", src, poster, 注釈)
works=[
("tamary","Tamary","会員証を出す時間と、特典を探す時間を、同じ画面で競わせない。","スマホUI","会員証","Figma／プロトタイプ",
"会員証の提示は数秒で済ませたい。特典探しは、比べて選ぶ時間そのものに価値があります。急ぐものを上に固定し、選ぶものには下に広い面積を渡す。情報の優先順位を、機能の数ではなく、使う場面の時間で決めました。",
[("提示する","会員証","迷わず届く位置に固定する"),("探す","特典・店舗","比べられる面積を渡す"),("確認する","残高・履歴","会員証の次に置く")],
[("assets/selected-work/tamary-figma-home.png","Figma — 会員ホーム。残高、特典、履歴、会員QRへの導線","356 × 790","portrait"),
 ("video","media/selected-work/tamary-membership-prototype.mp4","assets/selected-work/tamary-poster.jpg","プロトタイプ動画 — 会員証の提示までの動作")]),
("wholesale","KicksWrap 卸受注","注文の状態ではなく、次にすべきことが見える画面にする。","業務UI","卸受注","UIモック（架空データ） 2026.10.13",
"卸の受注では、商品・数量・精算・注文の状態が絡み合います。状態を並べるだけでは、担当者は次に何をすべきか分かりません。どの画面でも「次にすること」が一つに絞れるよう、業務の流れと画面を対応させました。",
[("商品","選ぶ","在庫と単価を並べて見せる"),("カート・精算","確かめる","数量と金額を同じ画面で照合する"),("注文","処理する","状態より、次にすべきことを前に出す")],
[("assets/selected-work/wholesale-orders-mock-20261013.jpg","UIモック — 受注一覧（管理側）。絞り込みと、注文・請求・発送の状態","1265 × 712",""),
 ("assets/selected-work/wholesale-products-mock-20261013.jpg","UIモック — 商品選択（卸先）。検索とカテゴリ、価格を見て追加する","1265 × 712","mid off"),
 ("assets/selected-work/wholesale-detail-mock-20261013.jpg","UIモック — 注文詳細（管理側）。明細の確認から承認まで","1265 × 712","")]),
("diagnosis","靴の汚れ診断","商品名の前に、「これは落とせるか」から入る。","診断UI","靴のケア","本番稼働／動作動画 2026.09.04",
"靴の汚れに困る人の出発点は、商品名ではなく「これは落とせるか」です。写真から素材と状態を確かめ、理由を示してからケアの方法と用品へつなぐ。素材が布なら二つの商品を両方出し、革の部分には使わないと書く。言い切る格好よさより、靴を傷めない答え方を選びました。相談室のAI問い合わせとは別の仕事です。",
[("疑問","落とせるか","写真と素材から入る"),("判断","なぜそう言えるか","根拠を先に示す"),("処方","何を使うか","絞り切らず、注意を添える")],
[("images/kw/dr-shin-top.png","診断の入口 — 靴の写真を撮るか、ライブラリから選ぶ。商品一覧ではなく、自分の靴から始まる","385 × 735","portrait"),
 ("images/kw/dr-shin-result.png","診断結果の画面 — 汚れの度合いと、素材に合わせた洗い方（靴の写真は仮置き）","429 × 704","portrait"),
 ("images/kw/dr-shin-cart.png","おすすめケア用品 — 結果の次に、使うものと価格。まとめてカートに入れられる","429 × 415","portrait"),
 ("video","media/selected-work/drshin-shoe-diagnosis.mp4","assets/selected-work/kw-poster.jpg","本番の動作動画（2026.09.04収録） — 写真の選択から、診断の結果と推奨商品まで。現在の画面とは異なる場合があります"),
 ("assets/selected-work/brain-diagnosis-mock-20261022.jpg","実装UI — Brain内の診断の状況確認（2026.10.22・架空データ）。取得時刻と、未確定の成果を分けて示す","1425 × 950",""),
 ("assets/selected-work/brain-wireframe-diagnosis-20261116.jpg","操作設計プロトタイプ — Brain内の診断の集計（2026.11.16・架空データ・実サービス未接続）","1280 × 906","mid off")]),
("drshin","Dr.SHIN相談室","答えられる質問と、答えられない質問を、入口で分ける。","AI問い合わせ","シューケア相談","本番稼働／公開画面 2026.12.21",
"ケアの相談にAIが答える問い合わせの仕組みです。配送や注文の話は最初の画面で分けて、答えられない質問を受けさせない。裏側では相談の履歴を遡れるようにし、知識を足す改修は測って勝ったものだけを入れる。写真で判定する靴の汚れ診断とは別の仕事です。",
[("入口","何の相談か","ケアと配送・注文を分ける"),("回答","お店の説明の言葉で","勝手な説明を足さない"),("運用","どう使われたか","履歴を遡り、測ってから入れる")],
[("assets/drshin-public.jpg","公開画面 — シューケア相談室（2026.12.21撮影・質問未入力）。ケアの相談と、配送や注文の問い合わせ先を、入口で分ける","439 × 743","portrait"),
 ("assets/selected-work/brain-bot-mock-20261022.jpg","実装UI — Brain内のAI質問ボットの確認（2026.10.22・架空データ）。左の目次でも、AI質問ボットとスニーカー診断は別の項目です","1425 × 950","")]),
("cs","KicksWrap CS","AIに任せる判断と、人が持つ判断を、画面で分ける。","業務UI","問い合わせ対応","Brain内UI／架空データ 2026.12.21",
"自動化の品質は、どこまで任せるかの線引きで決まります。分類と下書きはAI、送信と例外対応は人。CSは単体の画面をやめ、知識と診断と同じBrainの中へ移しました。境目が見える受信箱にし、担当者の前には確認すべきものだけが残る形にしています。",
[("AI","分類・下書き","件数の多さを引き受ける"),("人","送信・例外対応","責任を持つ"),("画面","境目の表示","判断が要る件だけを残す")],
[("assets/brain-cs-inbox-synthetic.jpg","Brain内の受信箱（2026.12.21撮影・架空データ）。受信一覧と会話、AIの下書き、人が編集して送る欄。氏名と連絡先は伏せた架空の問い合わせです","1576 × 898",""),
 ("assets/selected-work/brain-cs-mock-20261022.jpg","実装UI — Brain内のメールCS（2026.10.22・架空データ）。件数、送信の区分、スレッドと下書きの状態。第1段階の状況確認で、返信操作の画面ではありません","1425 × 950","mid"),
 ("assets/selected-work/brain-wireframe-cs-analytics-20261116.jpg","操作設計プロトタイプ — CS対応の分析（2026.11.16・架空データ・実サービス未接続）。問い合わせの種類と、AI・人の対応状況","1280 × 906","off2 mid")]),
("brain","AI Brain","知識を貯める場所ではなく、使う場所につながる形にする。","情報設計","知識基盤","UIモック 2026.10.22／ワイヤーフレーム 2026.11.16",
"ノート、処理待ち、関係図、診断。役割ごとに画面を分けながら、情報がどこから来て、どこで使われるかを追えるようにしました。つながりが見えることが、信頼の前提です。",
[("取り込む","ノート・資料","出所を残す"),("整える","処理待ち・関係図","つながりを見せる"),("使う","診断・CS","参照元へ戻れる")],
[("assets/selected-work/brain-dashboard-mock-20261022.jpg","UIモック — 統合管理画面（2026.10.22・架空データ）","1425 × 950",""),
 ("assets/selected-work/brain-wireframe-notebook-20261116.jpg","ワイヤーフレーム — 資料・チャット・下書きの3カラム（2026.11.16）","1280 × 906","mid off"),
 ("assets/selected-work/brain-wireframe-map-20261116.jpg","ワイヤーフレーム — 画面の関係図。確認から改善までのつながり（2026.11.16）","1280 × 906","")]),
("shiftai","SHIFT AI","作る工程と、承認する工程を混ぜない。","運用UI","告知配信","再現画面（架空データ） 2026.10.12",
"告知の制作では、原稿を作る速さと、出す前の確認の正確さが衝突します。工程を分け、承認の画面では日時・宛先・リンクだけが目に入るよう、情報を絞りました。",
[("制作","原稿・画像","速さを優先する"),("確認","日時・宛先・リンク","確認項目だけを見せる"),("配信","予約・記録","配信の記録を残す")],
[("assets/selected-work/broadcast-screen-recreated-20261012.png","再現画面 — 配信管理。実装の構成をもとに作り直した説明用の画像で、企画・件数・日程は架空","1586 × 992","")]),
("storefront","KicksWrap 商品ページ改善","人にも、検索とAIにも、同じ構造で伝える。","情報設計","商品ページ","公開画面 2026.10.13／本番反映",
"商品説明、比較、FAQ。情報は足すほど伝わらなくなります。見出しの大小、比較表、質問と回答の形を整え、外部のページビルダーに頼っていた対象をShopifyの標準構成へ段階的に移しました。読む人と、読み取る機械と、更新する担当者の三方に、同じ構造で渡します。",
[("読む人","比べる・確かめる","違いを同じ表に置く"),("検索・AI","読み取る","見出しと形を整える"),("担当者","更新する","標準構成で編集できる")],
[("assets/selected-work/storefront-comparison-live-20261013.jpg","公開画面 — 商品ページの比較表（2026.10.13撮影）。特徴、サイズ、カラー、先端チップの違い","1265 × 712",""),
 ("assets/selected-work/storefront-faq-live-20261013.jpg","公開画面 — FAQ（2026.10.13撮影）。質問を選ぶと回答が開く","1265 × 712","mid off")]),
("product-photos","商品画像作成","一枚の上手さより、増えても崩れない決まりを作る。","グラフィック","商品画像","2024–／EC・Amazon両対応",
"ECの商品画像が少なく、特徴を補う画像がありませんでした。Amazonと両用できる文字主体の型を選び、文字の3階層、背景の濃さ、配色を決まりにしました。画一的な型にはせず、商品ごとに表情が出る幅を残しています。",
[("型","文字主体","撮影に頼らず伝える"),("決まり","階層・濃さ・配色","増えても破綻しない"),("幅","商品ごとの表情","画一化しない")],
[("images/kw/product-keeper.webp","商品画像 — キーパー","500 × 500","square"),
 ("images/kw/product-shoelaces.webp","商品画像 — シューレース","500 × 500","square off"),
 ("images/kw/product-eraser.webp","商品画像 — 消しゴム","500 × 500","square")]),
("inventory","KicksWrap 在庫一元管理","在庫の数より、その数がいつ・どこから来たかを見せる。","業務UI","在庫・補充","本番稼働／架空データ 2026.12.21",
"倉庫、物流、EC、卸で扱う在庫を、同じ業務の流れで捉えます。一覧の数字だけでは判断できないので、取得の時刻と出所、注文できる数、発注の判定、欠品の候補を同じ画面に置きました。古い数字は古いと分かる形にし、確認が要る例外は人が判断します。",
[("数","拠点ごとの在庫","出所と取得時刻を添える"),("判定","発注・欠品","根拠の数字と並べる"),("例外","確認が要る項目","人に判断を残す")],
[("assets/inventory-demo.png","在庫一覧 — 本番と同じ画面（2026.12.21撮影・すべて架空データ）。拠点ごとの数、販売可能数、在庫ありと要発注の状態。画面内の日付と数字も架空です","1561 × 889",""),
 ("assets/stockout-demo.png","発注シートと欠品判定 — 本番と同じ画面（2026.12.21撮影・すべて架空データ）。販売可能数と30日売上を並べ、差と判定を示す。画面内の日付と数字も架空です","1561 × 889","mid")]),
("asklayer","KicksWrap 自作AskLayer","顧客の声を、借りた仕組みの外へ出さない。","業務UI","顧客アンケート","本店配備済み・配信OFF",
"外部サービスのアンケートに代わる、オンラインストア向けの顧客アンケートです。既存の運用を引き継ぎながら、ストアの要件に合わせて直せる形にしました。作成、公開、回答、集計、書き出しまでを一続きにし、実配信は内容を確認してから入れる順番にしています。",
[("作る","設問・公開","ストアの中で完結する"),("集める","回答","配信は確認の後に入れる"),("使う","集計・書き出し","改善へ戻せる")],
[("assets/asklayer-dev-synthetic-response.png","回答プレビュー — 開発店の隔離試験（2026.12.21撮影・合成データのみ、送信OFF）。設問は1問ずつ、必須と進み具合を示し、選択肢は大きく押せる形に","1400 × 738",""),
 ("assets/asklayer-dev-synthetic-analytics.png","集計と書き出し — 同じ合成試験の回答完了1件（2026.12.21撮影）。版ごとに集計し、書き出しは1件1行。見られた回数を測っていない数字は、数字を作らず未計測と示す","1400 × 842","mid")]),
("analytics","売上分析","数字を並べるより、優先度を決められる切り口を置く。","情報設計","売上分析","図解／スプレッドシート",
"KicksWrapのShopifyの売上を、商品別・時系列・チャネル別に切って見るスプレッドシートです。41,000件の取引を対象に、売上低下の原因を特定し、改善の優先度を判断できる状態を作ることが目的でした。",
[("取り込む","Shopifyの売上","手作業を挟まない"),("切る","商品・時期・チャネル","原因の在り処を絞る"),("決める","改善の優先度","数字の次に置く")],
[("images/diagrams/dashboard.svg","図解 — 売上分析の構成。実画面の撮影ではなく、仕組みを示す図","800 × 500","")]),
("sagyo-hisho","作業秘書","作業を自動化する前に、作業の決まりを資産にする。","運用設計","告知運用","図解／守秘案件",
"週数十本の告知を、最小人数で回していました。実際の作業を記録して体系化し、ルールと流れを一つのプロジェクトとして残す。AIが初見で作業を始められ、人は最終確認だけに集中できる状態を作りました。結果の数値と運用の詳細は守秘のため出しません。",
[("記録する","実際の作業","暗黙の決まりを出す"),("束ねる","ルールと流れ","初見で始められる"),("残す","最終確認","人の判断だけを残す")],
[("images/diagrams/sagyo-hisho.svg","図解 — 作業秘書の仕組み。実画面ではなく、運用の詳細と数値は守秘","800 × 500","")]),
("ai-intro","AI導入支援","怖さを取る順番から、資料を設計する。","教育","勉強会","勉強会資料 基礎編25枚",
"AIに興味はあるが、導入の第一歩が踏めない企業向けの勉強会です。「黒い画面は怖くない」から始め、自分のPCでAIを動かせる状態まで導く。非エンジニアが業務の自動化を始めるための入門として、実演を交えた構成にしました。",
[("入口","怖さを取る","言葉の壁を先に下げる"),("実演","自分のPCで動かす","聞くより触る"),("出口","業務へ持ち帰る","次の一手を決める")],
[("images/diagrams/ai-intro-cover.png","勉強会資料 — 表紙","1280 × 910",""),
 ("images/diagrams/ai-intro-agenda.png","勉強会資料 — セクション","1280 × 910","mid"),
 ("images/diagrams/ai-intro-content.png","勉強会資料 — 内容","1280 × 910","off2 mid")]),
("yamaguchi","ふくふく山口","土地の魅力を、説明ではなく音の熱量で伝える。","場の設計","イベント","KITTE丸の内 2025／来場者6,000名超",
"フライヤーや看板の素材がばらばらに存在し、コンセプトが伝わりにくい状態でした。「音」「祭り」「波」を言葉に置き、バイブスとしての音、イベントとしての祭り、来場者同士の熱量の連鎖としての波を、一つの視覚の言語に束ねました。ブースは触れ合いが生まれる設計にしています。",
[("音","バイブス","入口の熱量を作る"),("祭り","イベント","場の性格を決める"),("波","熱量の連鎖","来場者同士へ広げる")],
[("images/yamaguchi/kv.png","キービジュアル — 波の意匠を起点に世界観を統一","2751 × 3893","poster"),
 ("images/yamaguchi/entrance.jpg","会場写真 — 入口、波の意匠","2917 × 1944",""),
 ("images/yamaguchi/sake.jpg","会場写真 — ブース、来場者同士の触れ合い","3374 × 2531","mid off"),
 ("images/yamaguchi/mosaic.jpg","会場写真 — 当日","2025 × 2700","poster")]),
("iwate","まるっと岩手","物産展に写真展を重ね、素通りされる土地に顔を作る。","場の設計","イベント","KITTE丸の内／物産展×写真展",
"KITTE丸の内での岩手県の物産展と写真展です。素通りされてきた岩手の新しい見え方を東京で発信するため、コンセプト設計からキービジュアル、会場の地図、フォトコンの進行、当日の進行までを一続きに担いました。",
[("顔","キービジュアル","素通りを止める"),("案内","会場の地図","回り方を先に示す"),("場","物産と写真","買うと見るを重ねる")],
[("images/iwate/kv.png","キービジュアル — まるっと岩手","3179 × 4494","poster"),
 ("images/iwate/map.png","会場の地図 — 回り方の設計","2000 × 1500",""),
 ("images/iwate/photo1.jpeg","会場写真","4032 × 3024","mid"),
 ("images/iwate/photo2.jpeg","会場写真","5712 × 4284","off2 mid")]),
]
ORDER=["tamary","diagnosis","drshin","storefront","product-photos","wholesale","inventory","cs","brain","asklayer","analytics","shiftai","sagyo-hisho","ai-intro","yamaguchi","iwate"]
works=sorted(works,key=lambda w:ORDER.index(w[0]))
PARTS=[("第一部","顧客の画面",5),("第二部","業務の仕組み",6),("第三部","運用と導入",3),("第四部","場の設計",2)]
assert sum(n for _,_,n in PARTS)==len(works), (PARTS,len(works))
def part_of(i):
 a=0
 for k,t,n in PARTS:
  if a<=i<a+n: return k,t,n,a
  a+=n
ARR='<svg class="arr" viewBox="0 0 20 12" aria-hidden="true"><path d="M0 6h18M13 1l5 5-5 5" fill="none" stroke="currentColor"/></svg>'
BACK='<svg class="arr" viewBox="0 0 20 12" aria-hidden="true"><path d="M20 6H2M7 1L2 6l5 5" fill="none" stroke="currentColor"/></svg>'
def ref(href,label,back=False):
 # 表題欄と同じ作りの参照セル。戻るときは矢印を先頭に置く
 if back: return f'<a class="ref back" href="{href}"><span class="go" style="border-left:0;border-right:1px solid var(--line)">{BACK}</span><span class="v">{label}</span></a>'
 return f'<a class="ref" href="{href}"><span class="k">参照</span><span class="v">{label}</span><span class="go">{ARR}</span></a>'
def fig(im,link=None,tag=None,label=None):
 if im[0]=="wait":
  box=f'<div class="wait"><p class="k">画 像 待 ち</p><p class="t">{im[1]}</p><p class="d">{im[2]}</p></div>'
  if link:
   box=f'<a class="shot" href="{link}" aria-label="{label or tag}">{box}<span class="tag" aria-hidden="true"><span>{tag}</span><span class="go">{ARR}</span></span></a>'
   return f'<figure class="linked">{box}<figcaption><span>画像待ち — 枠だけを示しています。画面の捏造はしていません</span></figcaption></figure>'
  return f'<figure>{box}<figcaption><span>画像待ち — 枠だけを示しています。画面の捏造はしていません</span></figcaption></figure>'
 if im[0]=="video":
  return f'<figure><video controls playsinline preload="metadata" poster="{B}{im[2]}"><source src="{B}{im[1]}" type="video/mp4"></video><figcaption><span>{im[3]}</span></figcaption></figure>'
 src,cap,px,cls=im
 img=f'<img src="{B}{src}" alt="{cap}" loading="lazy">'
 if link:
  img=f'<a class="shot" href="{link}" aria-label="{label or tag}">{img}<span class="tag" aria-hidden="true"><span>{tag}</span><span class="go">{ARR}</span></span></a>'
  cls=(cls+" linked").strip()
 return f'<figure class="{cls}">{img}<figcaption><span>{cap}</span><span class="px">{px}</span></figcaption></figure>'

# 遷移図のデータ。実素材から言える関係だけを線にする。
# kind: 遷移=実際に画面が移る / 関係=同じ場・同じページの区画 / 過程=ワイヤーや前段
# (見出し, 注記, [(素材番号, 札の名前, 種別)], [(線の言葉, 線の種類)])
FLOWS={
"tamary":("遷移図","会員ホームから会員証の提示まで。動作はプロトタイプ動画でそのまま確かめられます。",[(0,"会員ホーム","Figma"),(1,"会員証を提示する","動画")],[("会員QRを開く","go")]),
"diagnosis":("遷移図","写真を出す、結果を読む、用品を選ぶまでが一続きです。後ろの2枚は運用が確かめる画面で、お客さまの遷移ではありません。",[(0,"診断の入口","実画面"),(1,"診断結果","実画面"),(2,"おすすめケア用品","実画面"),(3,"写真から診断まで","本番動画・旧収録"),(4,"診断の状況確認","Brain内")],[("写真を診断する","go"),("使うものを見る","go"),("動作の記録","rel"),("運用が確かめる","rel")]),
"drshin":("画面の関係","お客さまが相談する画面と、運用が確かめる画面は別の場所にあります。線は画面遷移ではなく、相談が運用へ渡る関係です。",[(0,"シューケア相談室","公開画面"),(1,"AI質問ボットの確認","Brain内")],[("運用が確かめる","rel")]),
"storefront":("ページの区画","別の画面への遷移ではなく、同じ商品ページの中の区画です。比べる表と、質問に答える場所を並べています。",[(0,"比較表","公開画面"),(1,"FAQ","公開画面")],[("同じ商品ページ","rel")]),
"product-photos":("型の展開","画面遷移はありません。同じ決まりが商品ごとにどう展開するかを示します。",[(0,"キーパー","商品画像"),(1,"シューレース","商品画像"),(2,"消しゴム","商品画像")],[("同じ決まり","rel"),("同じ決まり","rel")]),
"wholesale":("遷移図","卸先が商品を選んで注文し、管理側の一覧に届き、詳細で承認するまで。カートと精算の画面素材は無いため、線の言葉だけで示し、画面は作っていません。",[(1,"商品一覧","卸先・モック"),(0,"受注一覧","管理側・モック"),(2,"注文詳細","管理側・モック")],[("カート・精算を経て注文が届く","go"),("一覧から開く","go")]),
"inventory":("遷移図","在庫の一覧で数と鮮度を見て、発注シートで判定の根拠を確かめる。どちらも本番と同じ画面、架空データです。",[(0,"在庫一覧","本番画面"),(1,"発注シート・欠品判定","本番画面")],[("判定を確かめる","go")]),
"cs":("画面と過程","現行の受信箱では、左の一覧で件を選び、会話を読み、AIの下書きを人が編集して送るまでが一画面で済みます。後ろの2枚は前段とプロトタイプで、現行からの遷移ではありません。",[(0,"受信箱","Brain内・現行"),(1,"メールCSの状況確認","2026.10.22"),(2,"CS対応の分析","プロトタイプ")],[("前段の画面","rel"),("分析の設計","rel")]),
"brain":("画面とワイヤー","統合管理のモックと、その後に役割を分けたワイヤーフレームです。骨組みが先にあって実画面になった順番ではないため、過程として正直に並べています。",[(0,"統合管理画面","モック"),(1,"資料・チャット・下書き","ワイヤー"),(2,"画面の関係図","ワイヤー")],[("役割を分ける","rel"),("つながりを示す","rel")]),
"asklayer":("遷移図","回答する側の画面と、集める側の集計。合成試験の回答1件が、そのまま集計に出ています。",[(0,"回答プレビュー","合成試験"),(1,"集計と書き出し","合成試験")],[("回答が完了すると","go")]),
"ai-intro":("資料の順番","画面遷移ではなく、勉強会資料の進み方です。",[(0,"表紙","資料"),(1,"セクション","資料"),(2,"内容","資料")],[("進む","go"),("進む","go")]),
"yamaguchi":("場の流れ","画面ではなく場の設計です。顔になる意匠が、入口からブースまでどう続くかを示します。",[(0,"キービジュアル","意匠"),(1,"入口","会場"),(2,"ブース","会場"),(3,"当日","会場")],[("場へ展開する","rel"),("回る","rel"),("集まる","rel")]),
"iwate":("場の流れ","画面ではなく場の設計です。顔、回り方の地図、会場の順に並べています。",[(0,"キービジュアル","意匠"),(1,"会場の地図","案内"),(2,"会場","写真"),(3,"会場","写真")],[("回り方を示す","rel"),("回る","rel"),("回る","rel")]),
}
FLOW_JS="""<script>
document.querySelectorAll(".flow").forEach(function(f){
 var nodes=[].slice.call(f.querySelectorAll(".node")),figs=[].slice.call(f.querySelectorAll(".stage figure")),
 prev=f.querySelector(".fprev"),next=f.querySelector(".fnext"),pos=f.querySelector(".pos"),i=0;
 function show(n){i=Math.max(0,Math.min(nodes.length-1,n));
  nodes.forEach(function(b,k){b.setAttribute("aria-pressed",k===i?"true":"false")});
  figs.forEach(function(g,k){g.classList.toggle("on",k===i);var v=g.querySelector("video");if(v&&k!==i)v.pause()});
  prev.disabled=i===0;next.disabled=i===nodes.length-1;pos.textContent=(i+1)+" / "+nodes.length;
  next.textContent=i<nodes.length-1?"次へ ― "+nodes[i+1].dataset.name:"最後の画面";
  prev.textContent=i>0?"戻る ― "+nodes[i-1].dataset.name:"最初の画面";}
 nodes.forEach(function(b,k){b.addEventListener("click",function(){show(k)})});
 prev.addEventListener("click",function(){show(i-1)});next.addEventListener("click",function(){show(i+1)});show(0);});
</script>"""
def flow_html(slug,imgs):
 if slug not in FLOWS: return ""
 title,note,nodes,edges=FLOWS[slug]
 parts=[]
 for k,(idx,name,kind) in enumerate(nodes):
  if k:
   lab,typ=edges[k-1]
   parts.append(f'<span class="edge{" rel" if typ=="rel" else ""}" aria-hidden="true"><span>{lab}</span><i></i></span>')
  im=imgs[idx]; src=im[2] if im[0]=="video" else im[0]
  parts.append(f'<button type="button" class="node" data-name="{name}" aria-pressed="{"true" if k==0 else "false"}" aria-label="{name}を開く"><img src="{B}{src}" alt="" loading="lazy"><span class="nk">{kind}</span><span class="nv">{name}</span></button>')
 stage=""
 for k,(idx,name,kind) in enumerate(nodes):
  h=fig(imgs[idx])
  stage+=h.replace("<figure",'<figure class="on"',1) if k==0 and 'class=' not in h.split(">")[0] else (h.replace('class="','class="on ',1) if k==0 else h)
 return f'<h2 class="sec">{title} ― 触って確かめる</h2><div class="flow"><p class="fnote">{note} 札を押すと、その画面が下に全体で開きます。矢印の線は実際に移る関係、細い線は関係や過程です。</p><div class="nodes">{"".join(parts)}</div><div class="stage">{stage}</div><div class="fnav"><button type="button" class="fprev"></button><button type="button" class="fnext"></button><span class="pos" aria-live="polite"></span></div></div>'

# この仕事の話。記録にある課題と決定だけを、砕けた対談の口語に組み直す（2026-12-21歩夢）。
# 事実は変えず、記録に無い要望・日付・数字・出来事は足さない。実際の発言の引用ではない。
# ([(client/an, 台詞)], そのあとに入る素材番号 or None)。見出しもまとめも置かず、地続きに流す
STORIES={
"tamary":("会員さんの確認を、ひとつの会員証にしようと決めるまで",[
 # 冒頭は歩夢本人の記憶（2026-12-21）。言い回しは本人の原文のまま
 ([("client","歩夢くんって今なんの仕事してるの？"),
   ("an","僕はAIにコード書かせて、デザインとセキュリティチェックする感じでアプリ作ったりしてます。"),
   ("client","うちさ、ポイントアプリみたいなのやりたいんだけどそういうの作れたりしないの？"),
   ("an","ス〇〇☕️みたいなアプリですか？"),
   ("client","そうそう。"),
   ("an","初経験なんで、できるかはわかんないですけど調べてみます。"),
   ("pause","後日……"),
   ("an","ある程度、調べてみたんですけど、今使ってるレジのシステムにそもそもアプリにできる機能ありそうです。これなら作れます。")],
  None),
 ([("client","会員さんの確認とか、回数券とか、特典とか。来店のたびに、迷わず出せるようにしたいんですよね。"),
   ("an","ああ、そこですね。じゃあ機能を並べる前に、お客さんが来た瞬間に何が要るかから決めましょう。"),
   ("client","機能の前に？"),
   ("an","そうです。残高、特典、履歴、会員QR。回数券もその中に置いて、まずはこの四つを、お店で扱える一つの会員アプリにまとめます。")],
  None),
 ([("client","決済は、今のレジのままでいいの？"),
   ("an","そのままです。レジは数字の置き場にして、画面はこちらで作る。入れ替えないで、組み合わせて使う前提でいきましょう。"),
   ("client","助かります。"),
   ("an","あと、ポイントと特典の数字の正は、今のレジの側に置きます。アプリの側に別の数字を正として立てない。数字が二つあると、「で、どっちが正しいの？」って必ずなるので。")],
  None),
 ([("client","お客さんの画面だけ作れば、済みますかね。"),
   ("an","それが、済まないんですよ。"),
   ("client","えっ。"),
   ("an","来店の場面って、見せる人と確かめる人がいるじゃないですか。お客さん向けの会員画面と、スタッフ向けの確認操作。両方作って、呼び方と順番も揃えます。片側だけ整えても、店頭で言葉が合わなくなっちゃうので。")],
  "screens"),
 ([("client","会員証も特典も履歴も、全部一画面に入れたいんです。"),
   ("an","入ります。ただ、同じ重さでは置かないです。"),
   ("client","重さ？"),
   ("an","会員証を出すのは数秒で済ませたい。でも特典探しは、比べて選ぶ時間そのものが楽しいところですよね。だから急ぐものは上に固定して、選ぶものには下に広い面積を渡す。優先順位は機能の数じゃなくて、使う場面の時間で決めましょう。")],
  0),
 ([("client","画面の絵ができたら、確認は終わりですか。"),
   ("an","いや、そこからなんです。カード、チケット、履歴、メニュー。それに会員QRを上へスライドして隠して、下へ戻してまた出すところまで、実際に触る動きで追いました。"),
   ("client","隠すほうも？"),
   ("an","見せっぱなしって、ちょっと気持ち悪いじゃないですか。速く出ることと、見せたくないときにしまえること。両方までが設計だと思ってます。"),
   ("an","その一連の操作、31秒の確認動画に残してあります。下のやつです。")],
  1),
 ([("client","で、これはブラウザで見るものなんですか、アプリなんですか。"),
   ("an","どっちもです。ただ、順番があって。先にブラウザで見られるほうで確かめて、スマホに入れるアプリはあとから。"),
   ("client","一緒に作っちゃダメなんですか。"),
   ("an","画面の判断とスマホの都合が絡んじゃうんですよ。詰まったときに、どっちで詰まってるのか分からなくなる。手元で触って確かめることと、レジとのつながりを試すことも、分けて進める計画です。"),
   ("an","将来、スマホをかざす形も足せるように、段階を分けて作ります。画面と裏側とレジの担当は、それぞれ決めてあります。"),
   ("client","なるほど。順番があるんですね。"),
   ("an","そうです。一気に作るより、そのほうが結局はやいんですよ。")],
  None),
 ([("client","そのブラウザのほうとアプリって、どうつながるんですか。"),
   ("an","会員情報とチケットと、かざして読み取るところ。その受け渡しの形を、先に決めておきます。"),
   ("client","形を先に？"),
   ("an","そうです。何をどう渡すかが決まってれば、画面と裏側で呼び方がずれても、店頭で気づくんじゃなくて、作る途中で気づけるんですよ。"),
   ("an","つなぎ目の試作はできてて、作った側とは別の目でも確かめてもらいました。"),
   ("client","もう出てるんですか。"),
   ("an","いや、まだ下書きの段階です。そこは正直に。公開された話じゃなくて、つなぎ目が形になった、という記録ですね。")],
  None),
 ([("client","レジとの通信が、途中で切れたらどうなるんですか。"),
   ("an","それ、一番こわいやつです。"),
   ("client","こわい？"),
   ("an","分からないまま成功にしちゃうのが、いちばん危ないんですよ。レジからの返事が途切れたら成功とはみなさない。復旧してから、保存された結果を確かめる方針にしました。特典とか残高の数字は、楽観で進めていいものじゃないので。"),
   ("an","壊れ方をいくつか想定して、一通り試しました。"),
   ("client","そこまで試すんですね。"),
   ("an","試したのと、お店で動いたのは別ですけどね。そこは置き換えたりしません。")],
  None),
],"画面の設計と、実際に触れる試作の記録です。お店で使われ始めた記録や、入れた結果を示すものではありません。会員証や番号など、個人が分かるものは伏せています。"),
}

# PFエピソード原稿 A（inventory / drshin / cs）
# 記録（MEMORY.md の KicksWrap 節、build.py の works）にある課題・決定・数字だけを
# 砕けた対談の口語に組み直したもの。実際の発言の引用ではない。
# 話者は client="KicksWrap"（実名なし）と an。img_index は build.py works の素材番号。

CAST_A = {
    "inventory": {"client_desc": "スニーカーケア用品のブランド。倉庫、Amazon、Shopify、スプレッドシートに散らばった在庫を、ひとつの画面で判断したい。"},
    "diagnosis": {"client_desc": "スニーカーケア用品のブランド。「この汚れ、落とせる？」に、商品名の前に写真と素材から答えたい。"},
    "drshin": {"client_desc": "スニーカーケア用品のブランド。ケアの相談にはAIに答えさせたいけど、配送の話まで受けさせたくない。"},
    "cs": {"client_desc": "スニーカーケア用品のブランド。問い合わせの件数はAIに引き受けさせたいが、お客さまへ送る責任は人が持つ。"},
}

STORIES_A = {
"inventory": ("在庫の数字が、どこから来たかまで見えるように", [
 ([("client","在庫って、あちこちにあるんですよ。倉庫の国ロジ、Amazon、Shopify、それに元から使ってるスプレッドシート。"),
   ("an","で、判断するときに全部開く、と。"),
   ("client","そうなんです。しかも画面ごとに数字がちょっとずつ違う。"),
   ("an","ああ、そこが一番しんどいところですね。数字が無いんじゃなくて、どれを信じていいか分からない。じゃあ一元管理って言っても、数字を一か所に集めるだけじゃ足りないです。"),
   ("an","その数が、いつ・どこから来たかまで一緒に見せないと、結局もとの画面を開き直すことになるので。")],
  None),
 ([("client","元のスプレッドシートは、もう捨てちゃいますか。"),
   ("an","いや、捨てません。あれ、長く使ってきた分、計算の決まりが全部入ってるじゃないですか。"),
   ("client","まあ、式はかなり作り込んでます。"),
   ("an","だから発注点とか発注判定の計算式の正は、元のスプレッドシートに置きます。アプリの側で勝手に新しい式を発明しない。ただ、完成した値をそのまま写すんじゃなくて、計算そのものはアプリ側でやり直します。"),
   ("an","写すだけだと、途中で古い値が残っても気づけないんですよ。数字の扱いで迷ったら元のシートの扱いに合わせる。でも計算は、その都度やる。それが線引きです。")],
  None),
 ([("client","国内の在庫って、結局どの数なんですかね。"),
   ("an","そこも先に決めましたよね。国ロジとAmazonの合算。Amazonに記録が無い商品は国ロジだけ。Amazonの欄はAmazonの在庫だけ、と。"),
   ("client","楽天は？"),
   ("an","楽天は暫定でスプレッドシートから取って、参考表示だけ。判定には混ぜません。"),
   ("an","出所の確かさが違うものを同じ重さで足すと、合計の確かさまで落ちちゃうので。見せることと、判定に使うことは、分けておきましょう。発注を決めるときは国内の数だけじゃなく、作ってる分、運んでる分まで含めて見ます。")],
  None),
 ([("client","更新は、誰がいつやるんです？"),
   ("an","平日の日中、1時間おきに回します。国ロジとAmazonから取ってきて、スプレッドシート側は向こうから送ってもらう形。Amazonからは一覧のファイルで受け取る形に固定しました。"),
   ("client","毎時って、そんなに要りますかね。"),
   ("an","在庫って、朝の数字で夕方判断すると普通にずれるじゃないですか。それに大事なのは頻度そのものより、画面に取得の時刻が出ることだと思ってます。"),
   ("an","「いつの数字か」が分かれば、人は自分で割り引いて判断できるんですよ。分からないと、数字そのものを疑い始める。下のがその一覧です。")],
  0),
 ([("client","これ、前にあったんですけど、在庫数は新しいのに、注文できる数が古いまま、みたいなことが。"),
   ("an","ありましたね。あれ、原因はシンプルで。倉庫のファイルの中で、在庫数と注文可能数って別の列なんですよ。"),
   ("an","取り込みが在庫数の列だけを採用してたので、もう片方は古いまま残る構造でした。画面は一つの表に見えるのに、列ごとに鮮度が違ってた。"),
   ("an","これがこわいんですよ。在庫数が前回と同じでも、注文可能数のほうは動いてることがある。だから「数が同じだから何もしない」じゃなくて、列ごとに採用し直す形に直して、通常の取り込みに続けて自動で反映するところまで入れました。あとは通常の回で数字を見ていくところです。"),
   ("an","在庫数を、注文できる数の代わりに使わない。当たり前なんですけど、名前が似てる数字ほど、画面の側で混ぜちゃダメなんです。")],
  None),
 ([("client","一覧に「—」って出て、数字が消えた日もありましたよね。"),
   ("an","あれは鮮度切れでした。数字が壊れたんじゃなくて、取得の時刻が古くなったので、数字を出さない側に倒れてた。"),
   ("client","じゃあ正しい動きだったんですね。"),
   ("an","動きは正しいんですけど、見てる人には理由が分からない。「—」だけだと、故障なのか在庫が無いのか区別がつかないじゃないですか。"),
   ("an","なので、鮮度が切れたときは「取得時刻が古い」と理由を出すようにしました。前回と何も変わってなかった回に、最後に確かめた時刻をどう残すかは、まだ宿題として残ってます。そこは正直に。")],
  None),
 ([("client","欠品しそうなのって、どうやって見つけるんです？"),
   ("an","基準を先に決めました。基準は両方決めました。30日売上数を下回ったら知らせる、という形です。実際に知らせ始めたのは、まず倉庫の分からです。"),
   ("client","同じ数だったら？"),
   ("an","同数は対象外です。そういう境目、先に決めておかないと、毎回「これは欠品扱い？」って人が悩むことになるので。"),
   ("client","30日売上と比べるんですね。残り何個、じゃなくて。"),
   ("an","商品によって、50個でも危ないものと、10個でも平気なものがあるじゃないですか。売れる速さと並べないと、ただの残数になっちゃう。画面でも、販売可能数と30日売上と、その差と判定を並べて出します。"),
   ("an","判定だけ出されても、人は信じられないんですよ。根拠の数字が隣にあるから、判断できる。")],
  1),
 ([("client","知らせる先は？"),
   ("an","社内だけです。お客さまに何かが行く仕組みじゃありません。"),
   ("client","新しい商品が倉庫に出てきたときは？"),
   ("an","まだ登録してない商品は、勝手に数へ混ぜません。知らないものを知ってる顔で足すのが、在庫では一番危ないので。"),
   ("client","発送の連絡も、同じ画面で見られるんでしたっけ。"),
   ("an","通知のタブに入れてあります。件数が見える折りたたみの枠で、開かなくても何件あるかは分かる。在庫を見る場所と、発送を知る場所を分けると、結局どちらかを見なくなるので。"),
   ("an","要はこの画面、数字を出す場所というより、数字を信じていい理由まで一緒に出す場所なんですよね。")],
  None),
], "実際に使っている画面を、すべて架空の数字で撮影しています。実際の在庫数・売上・商品別の数字は出していません。変わりが無かった回の確認時刻の記録など、残っている宿題もあります。"),

"diagnosis": ("「落とせるか」から始まる、靴の汚れ診断", [
 ([("client","汚れで困ってる人って、商品名から探さないんだよね。"),
   ("an","探さないね。「これは落とせるか」が先。"),
   ("client","商品一覧見せても、自分の靴に使っていいか分からないし。"),
   ("an","じゃあ入口は写真。自分の靴を出してもらって、素材と状態を見て、それから用品。")],
  0),
 ([("client","写真で何を見るの？"),
   ("an","まず素材。革か布か。ここ間違えると全部ずれる。"),
   ("an","結果の文章は商品ページの説明と地続きに。AIがその場で思いついた説明にしない。"),
   ("client","勝手なこと言わせないと。"),
   ("an","離れにくくする、くらい。言い切れるものじゃないから。")],
  1),
 ([("client","布だったら、どっちの商品出す？"),
   ("an","両方。"),
   ("client","両方？"),
   ("an","メッシュ、ナイロン、キャンバス。汚れの程度で選び方が変わるから、Deep Stain WasherとFabric Stain Remover、両方出す決まり。"),
   ("client","革が混ざってる靴は。"),
   ("an","「革の部分には使わない」って書く。スニーカーって素材混ざってるのが普通だから。判定が布でも全部が布とは限らない。"),
   ("an","一つに言い切るほうが格好いいけど、靴傷める可能性があるところは言い切らない。")],
  2),
 ([("client","動いてるところ見たい。"),
   ("an","下の動画。写真選ぶところから結果まで。9月に撮ったやつだから、今の画面とはちょっと違うけど。")],
  3),
 ([("client","ケアの知識はどこに置いてる？"),
   ("an","Brainに寄せる設計。まだ途中。直す場所を一つにして、診断はそれを読んで答える。"),
   ("client","二か所あると片方古いまま、だね。"),
   ("an","そう。写真とお客さんの情報はBrainへ渡さない。どの知識のどの版を使ったかだけ残す。"),
   ("an","Brainが読めない日用に、診断の側に読むだけの控えも設計に入れてある。まだ全部つながってるわけじゃない。そこは分けて言うね。")],
  4),
 ([("client","購入率って出る？"),
   ("an","確定した数字としては出さない。購入0件でも「0%」とは書かない決まり。"),
   ("client","なんで。"),
   ("an","測れてないのと、測って0だったのは別。0%って書くと、みんな後者だと思って判断し始めるから。")],
  5),
], "診断は実際に動いている仕組みで、動画は2026年9月の収録です。運用側の画面は架空の内容で、実際の写真や顧客情報は出していません。Brainとの知識の接続は改修の途中です。AIが相談に答えるDr.SHIN相談室とは別の仕事です。"),

"drshin": ("ケアの相談だけを受ける、相談室", [
 ([("client","ケアの相談、AIに答えさせたい。"),
   ("an","いいけど、配送の問い合わせも来るよ。"),
   ("client","来るね、絶対。"),
   ("an","だから入口で分ける。ケアの相談と、配送や注文の問い合わせ先。答えられない質問をAIに受けさせるのが一番感じ悪いから。"),
   ("an","写真で判定する診断とは別物ね。こっちは言葉で相談するほう。")],
  0),
 ([("client","過去にCSで答えた内容、知識に使えない？"),
   ("an","試した。実際に送った回答を整理して、承認済みのQ&Aにする形。元のメールは渡さず、氏名とか注文につながる文脈は外した。落とし切れない件は除外。"),
   ("client","良くなった？"),
   ("an","ならなかった。"),
   ("client","え。"),
   ("an","見たことのない24問で比べたら、聞き方を変えた9問は今のものも新しい案も拾えない。だから入れてない。"),
   ("client","作ったのに入れないんだ。"),
   ("an","知識足せば良くなるはず、で入れるのが一番危ない。測って勝ってないものは入れない。")],
  None),
 ([("client","履歴、最近のしか見えない時期あったよね。"),
   ("an","最新50件で固定されてて、前へ行けなかった。50件ずつ遡れる形に直して本番に入れた。"),
   ("client","見られる期間は？"),
   ("an","変えてない。権限もそのまま。行き方だけ直した。地味だけど、運用の画面ってこういうところで使われなくなるから。")],
  1),
 ([("client","素材の名前が分からない人は？"),
   ("an","素材と目的を選んで入る別の入口、本番と切り離して試してる。公開はまだ。"),
   ("an","相談室の本体は動いてて、裏側は育ててる途中。それが正直なところ。")],
  None),
], "相談室は実際に使われている公開画面です。運用側の画面は架空の内容で、実際の相談内容や顧客情報は出していません。知識を足す案と別入口は試験の途中で、お店の画面には入れていません。写真で判定する靴の汚れ診断とは別の仕事です。"),

"cs": ("下書きはAI、送るのは人", [
 ([("client","問い合わせ対応、AIに任せたいんですけど、全部任せるのはちょっと。"),
   ("an","全部は任せないほうがいいです。線を引くところから決めましょう。"),
   ("client","どこで引くんです？"),
   ("an","分類と下書きはAI。送信と例外の対応は人。件数の多さはAIが引き受けて、責任は人が持つ。"),
   ("client","なるほど。"),
   ("an","自動化の品質って、どこまで任せるかの線引きでほぼ決まると思ってます。画面の仕事は、その境目が見えることですね。")],
  None),
 ([("client","最初から今の受信箱だったわけじゃないですよね。"),
   ("an","第一段階は、状況を見る画面でした。件数とか、送信の区分とか、やりとりと下書きの状態。返信の操作をする画面じゃなかったんです。"),
   ("client","見るだけ。"),
   ("an","いきなり送れる画面を作ると、何が来てるのか分からないまま送る道具だけ先にできるじゃないですか。まず見渡せるようにして、それから操作を足す順番にしました。"),
   ("client","CSだけ別のアプリにする話もありましたけど。"),
   ("an","やめました。単体の画面をやめて、知識と診断と同じBrainの中へ移しています。答えるための知識と、答える場所が離れてると、結局タブを行き来することになるので。")],
  1),
 ([("client","で、今の受信箱は？"),
   ("an","左の一覧で件を選んで、会話を読んで、AIの下書きを人が直す。送る欄まで一画面に置きました。ただ、実際のお客さまのメールとはまだつないでいなくて、今は今までのやり方で人が送ってます。"),
   ("client","下書き、そのまま送る人はいるんですかね。"),
   ("an","編集する欄として置いてあるのが大事だと思ってます。承認ボタンを押すだけの画面だと、人はだんだん読まなくなるんですよ。文章に手を入れられる形だと、少なくとも目を通す。"),
   ("client","担当者が二人同時に確認したら？"),
   ("an","試験では、二人が同時に確認しても、閉じる内部の記録は1件だけになる形を確認しています。架空の問い合わせでの試験ですけど、二重に閉じたり二重に送ったりは、CSでは一番避けたいので。"),
   ("an","担当者の前に残るのが、確認すべきものだけになる。それがこの画面の目指すところです。")],
  0),
 ([("client","多いのは、やっぱり「商品が届かない」系ですね。"),
   ("an","あれは決まりを固定しました。まずShopifyで注文の状態を見て、注文した商品に予約商品が無いかを確認する。全部の件で、です。"),
   ("client","毎回？"),
   ("an","予約商品が混ざってるかどうかで、答えがまったく変わるじゃないですか。ここを飛ばして配送の話を始めると、だいたい間違えます。"),
   ("client","配送が止まってる場合は？"),
   ("an","担当の配送支店が分かる件では、人が見て、いいとなったら、まず支店に商品が保管されていないか聞いてもらう返信を送る流れにしています。お店の側で分からないことを、分かるふりをして答えない。"),
   ("an","発送の問い合わせを自動で調べて自動で返すところは、改修として作り進めてますけど、実際のお店のメールとはまだつないでいません。今も下書きまでが仕組みで、注文を確かめるのも送るのも人です。")],
  None),
 ([("client","予約注文の返信で、何度か直しましたよね。"),
   ("an","直しました。あれ、いい直しだったと思ってます。"),
   ("client","どこが足りなかったんでしたっけ。"),
   ("an","予約商品の名前と数量、準備ができ次第発送すること、発送したらメールで知らせること。そこまでは入ってたんです。足りなかったのは、「予約商品以外を先に送ることや、必要なものだけの発送はできない」という一文です。"),
   ("client","ああ、それを聞かれる前に書く。"),
   ("an","そうなんです。お客さんが次に聞くことは、だいたい決まってる。分けて送れないなら、最初の返信で言っておくほうが、往復が一回減って、お客さんも待つ心づもりができる。"),
   ("an","定型文って、丁寧さより「次に来る質問に先に答えてるか」で出来が決まりますね。末尾の署名を必ず付けるとか、長くなったら改行を入れるとか、そういう細かい決まりも一緒に固定しています。")],
  None),
 ([("client","自動で返してるものも、一部ありますよね。"),
   ("an","最初の返事だけ自動にしてるものがあります。人が書く返事とは分けて扱って、範囲を勝手に広げないことにしています。"),
   ("client","広げたくなりますけどね。"),
   ("an","なります（笑）。でも、うまくいってる範囲を根拠なく広げるのが、自動化で一番よくある事故なので。"),
   ("client","返金になる件は？"),
   ("an","メールの返信だけで閉じず、返金の処理も一緒に進める決まりです。言葉だけ先に送って処理が後になると、お客さんから見たら何も起きてないのと同じなので。"),
   ("an","下のは対応の分析の設計で、問い合わせの種類と、AIと人の対応状況を見る画面です。まだ本物にはつないでいない試作です。")],
  2),
 ([("client","結局、どこまで自動になるんです？"),
   ("an","今は人が送ります。将来、決まった内容だけ先に送ってあとで見る形にするかは、試した内容と結果を見てから決めます。"),
   ("client","でも送信は。"),
   ("an","人が持ちます。試した内容と結果を見て、いいとなってから入れる順番です。架空の問い合わせでの試験は進んでますけど、実際のお客さまへ自動で送るようにはしていません。"),
   ("an","速くすることと、勝手に送ることは、別の話なので。そこだけは順番を間違えないようにしています。")],
  None),
], "受信箱はBrain内の現行画面を、作り物の問い合わせで撮影しています。分析の画面は、まだ本物につないでいない試作です。実際のお客さまへの自動送信は入れておらず、送信は人が持っています。"),
}

# PFエピソード原稿 B（brain / asklayer / wholesale）
# 記録にある課題と決定だけを、砕けた対談の口語に組み直したもの。実際の発言の引用ではない。
# 出典: ~/MEMORY.md（KicksWrap節: 診断・アンケートアプリ・Brain定期分析・履歴）、
#       build.py の works データと遷移図注記（卸はこの記録のみ。workspace内に他の卸記録は無かった）。
# 実名・顧客情報・秘密値・金額は入れていない。未完成のものは未完成として書いている。
# 形式は Tamary STORIES と同じ: (title, [([(who, text), ...], img_or_None), ...], end)
# img は各 works の素材番号（brain: 0=統合管理モック 1=資料・チャット・下書き 2=関係図 /
# asklayer: 0=回答プレビュー 1=集計と書き出し / wholesale: 0=受注一覧 1=商品選択 2=注文詳細）

# client は全件 "KicksWrap"。CAST_B はその紹介文（案件ごとに一文）
CAST_B = {
"brain": ("KicksWrap", "スニーカーケアのブランド。診断と問い合わせ対応の裏側にある知識を、ひとつの場所で扱いたい。"),
"asklayer": ("KicksWrap", "スニーカーケアのブランド。お客様アンケートを、借りた仕組みから自分たちの手元へ移したい。"),
"wholesale": ("KicksWrap", "スニーカーケアのブランド。卸の受注で、担当者が次に何をすべきか迷わない画面が要る。"),
}

STORIES_B = {
"brain": ("知識の置き場を、ひとつに決めるまで", [
 ([("client", "診断の答えの元になる知識って、あちこちにあるんですよね。直すたびに、どこを直せばいいのか迷う。"),
   ("an", "ああ、それが一番まずいやつです。"),
   ("client", "まずい？"),
   ("an", "同じ知識が二か所にあると、片方だけ直って、もう片方が古いまま残るじゃないですか。で、お客様に出る答えがどっちなのか、誰にも分からなくなる。"),
   ("an", "だから直す場所はBrainひとつに決めましょう。診断とつないだら、Brainを読んで答えを組み立てる形に決めてあります。つなぐところは、まだこれからですけど。")],
  None),
 ([("client", "知識を足したり、やっぱり引っ込めたりするときは？"),
   ("an", "Brainの側で「使う／使わない」を切り替えるだけ、という形に決めてあります。診断のほうをいちいち直しに行かない。"),
   ("client", "直す場所が一か所なら、迷わないですね。"),
   ("an", "そうです。で、読む側は診断だけじゃなくて、問い合わせ対応も同じBrainの中に置きます。知識と、診断の状況と、問い合わせが、同じ場所で見渡せる。")],
  0),
 ([("client", "お客様の写真とかも、Brainに入るんですか。"),
   ("an", "入れません。そこは線を引いてます。"),
   ("client", "引いてる？"),
   ("an", "知識の置き場には、診断の写真は入れません。知識の置き場と、お客様のものの置き場を混ぜると、後で何を誰に見せていいのか分からなくなるので。"),
   ("an", "代わりに、診断のたびに「どの知識の、どの版を使ったか」は記録に残します。答えに違和感があったとき、元の知識まで戻って確かめられるように。")],
  None),
 ([("client", "Brainが読めない日は、診断も止まるんですか。"),
   ("an", "止めない設計です。診断の側に、読むだけの控えを置いて、自動で写しておく。"),
   ("client", "控えを持っておくんですね。"),
   ("an", "そうです。本家が読めないときは控えで通常どおり答える。ただし控えは読むだけ。直す場所が二つに増えたら、元の問題に戻っちゃうので。")],
  None),
 ([("client", "この画面、最初からこういう形だったんですか。"),
   ("an", "いや、順番があって。先に全部を一か所で見る見本があって、そのあと役割を分けた骨組みの図です。"),
   ("client", "分けた？"),
   ("an", "資料とチャットと下書きを三つの列に分けたり、画面同士の関係図を描いたり。ノート、処理待ち、関係図、診断。役割ごとに分けながら、情報がどこから来て、どこで使われるかは追えるように。"),
   ("an", "骨組みが先にあって実画面になった、みたいなきれいな順番じゃないので、そこはそのまま並べてます。")],
  1),
 ([("client", "関係図まで描くんですね。"),
   ("an", "つながりが見えないと、信じられないじゃないですか。"),
   ("client", "たしかに。"),
   ("an", "取り込むときは出所を残す、整えるときはつながりを見せる、使うときは参照元へ戻れる。貯める場所じゃなくて、使う場所につながる形にしたいんですよ。")],
  2),
 ([("client", "チャットの履歴、古いのが見られないんですよね。"),
   ("an", "最新の50件で止まってましたね。60日分の中で50件ずつ遡れる形に直して、実際に使うほうに入れてあります。"),
   ("client", "見られる範囲が広がったと。"),
   ("an", "遡れるようになっただけです。残す期間も、誰が見られるかも変えてません。便利にするついでに権限まで広げない、というのは決めておきたくて。")],
  None),
 ([("client", "定期分析の分類は、うまくいきましたか。"),
   ("an", "それが、初回は20件ぜんぶ確認待ちでした。"),
   ("client", "ぜんぶ（笑）。"),
   ("an", "仕分けられたものがゼロで（笑）。直した版で見直したら、20件中3件だけ仕分けられて、17件は保留のままです。"),
   ("an", "でも、無理に確定させるよりはいいと思ってます。分からないものを分かったことにして貯めると、知識の置き場そのものが信じられなくなるので。もう一度動かして確かめるのが、まだ残ってます。")],
  None),
 ([("client", "で、診断との接続はもう切り替わってるんですか。"),
   ("an", "いや、そこはまだです。"),
   ("client", "まだ？"),
   ("an", "切り替える前に、今動いているものと見比べることと、記録をどこにどれだけ残すかの確認を置いてます。設計が決まったことと、実際に使えるようになったことは別なので、そこは混ぜて言わないようにしてます。")],
  None),
], "画面は見本と骨組みの図で、中身は架空です。診断との接続の切替と、定期分析をもう一度回した分の確認はまだで、導入の効果を示すものではありません。"),

"asklayer": ("借りているアンケートを、作って、まだ送っていない話", [
 ([("client", "お客様アンケート、外部のサービスを借りてるんですけど。自分たちで作れませんかね。"),
   ("an", "作りましょう。ただ、まるごとですよ。"),
   ("client", "まるごと？"),
   ("an", "今のやり方を確かめながら、引き継げる形を目指します。借りた仕組みをやめたら仕事のやり方まで変わっちゃった、というのが一番困るので。"),
   ("an", "置き場所はShopifyの管理画面の中です。裏側は別に持つので、お店の中で完結しながら、やりたいことに合わせて直せます。")],
  None),
 ([("client", "楽天のお客様にも送れますか。"),
   ("an", "範囲には入れました。ただ、送る方法がまだ確かめられていないので、楽天の分は手つかずです。条件があって。"),
   ("client", "条件？"),
   ("an", "注文が入ったら送る相手の一覧まで、という考えです。でも送り方は、楽天が認めた方法だけです。管理画面を触りに行くような真似はしないで、楽天が公式に出している情報だけで、どこまでできるかを確かめる。"),
   ("an", "あと楽天の初回は、商品のレビューじゃなくて「注文の体験」を聞くアンケートで固定しました。特典なし、非公開です。")],
  None),
 ([("client", "特典を付けたほうが、答えてもらえそうですけど。"),
   ("an", "そこは欲張らないほうがいいと思ってます。"),
   ("client", "うーん。"),
   ("an", "正式な送信と回答の経路が確認できるまでは、そもそも送りません。送れるかどうかが曖昧なまま特典の話を進めると、約束だけ先にできちゃうので。")],
  None),
 ([("client", "回答のデータは、どこに置くんですか。"),
   ("an", "Brainと同じやり方です。自分たちで持っている置き場に入れて、月額のかかる保管サービスは契約しません。"),
   ("client", "契約しないで済むんですか。"),
   ("an", "Brainで回っているやり方に揃えます。ただ、置き場がひとつだけというのは心配なので、控えの形も決めました。"),
   ("an", "会社のスプレッドシートに表ごとに分けて書き出しておいて、何かあったら元の置き場へ戻す形です。本物の回答ではまだ回していません。")],
  None),
 ([("client", "控えって、本当に戻せるんですか。"),
   ("an", "そこ、試験用の架空の回答で確かめました。"),
   ("client", "本物じゃないやつで。"),
   ("an", "そうです。試験用の場所へ戻して、受付を再開して、同じ回答が二重にならないところまで。控えは「ある」ことじゃなくて「戻せた」ことが大事なので。")],
  None),
 ([("client", "答える側の画面は、どうなってますか。"),
   ("an", "設問は一問ずつです。必須かどうかと、進み具合を示して、選択肢は大きく押せる形に。"),
   ("client", "一問ずつか。"),
   ("an", "全部並べると、開いた瞬間に長く見えるじゃないですか。下の画面が、試験用に作ったお店で、本店と切り離して試したものです。架空の回答だけで、送信はしない設定です。")],
  0),
 ([("client", "集計のほうは？"),
   ("an", "同じ試験で、回答が完了した一件がそのまま集計に出てます。アンケートを直したら、直す前と混ぜずに集計します。"),
   ("client", "一件だけ（笑）。"),
   ("an", "一件です（笑）。でも下書きの保存から、回答、集計、表のファイルを書き出して読み直すところまで、その一件で一続きに通してます。"),
   ("an", "あと、見られた回数を測っていない数字は、数字を作らずに「未計測」って出します。ゼロと、測ってないのは、違うことなので。")],
  1),
 ([("client", "じゃあ、もう本店で送れますね。"),
   ("an", "いや、まだ送ってません。そこがこの話の題名で（笑）。"),
   ("client", "あ、はい（笑）。"),
   ("an", "本店には、送らない設定の版を入れてあります。実画面で確かめて、実際のお客様に紐づいたものはゼロ件、送信も配信もしない設定、公開もゼロ、お店の画面への配置もなし。本物の回答の保存も、配置も、配信も、まだつないでません。"),
   ("an", "配信は、試した内容と結果を確かめて、いいとなってから入れます。お客様に届くものは、作れたから送る、という順番にしない。")],
  None),
], "試験用のお店での試験と、本店へ送らない設定の版を入れたところまでの記録です。本物の回答の保存・配置・配信はまだつないでおらず、、実際のお客様への送信は行っていません。"),

"wholesale": ("状態の一覧を、次にすることの一覧に", [
 ([("client", "卸の注文って、商品と数量と精算と、状態が絡むんですよね。一覧を見ても、結局何をすればいいのか分からない。"),
   ("an", "状態が並んでるだけだと、そうなりますね。"),
   ("client", "そうなんですよ。"),
   ("an", "じゃあ画面の主語を変えましょう。注文の状態じゃなくて、次にすべきこと。どの画面でも、それが一つに絞れるようにします。")],
  None),
 ([("client", "卸先の側は、どうなりますか。"),
   ("an", "選ぶ画面です。探して、単価を見ながら選ぶ画面です。"),
   ("client", "在庫も見せる？"),
   ("an", "本当は並べたいところですね。選んでから「ありませんでした」が一番手間なので。そこはまだ画面に入ってません。")],
  1),
 ([("client", "注文が届いたら、管理の側は？"),
   ("an", "受注の一覧に届きます。絞り込みがあって、注文と請求と発送の状態が見える。"),
   ("client", "状態、見えるんですね。"),
   ("an", "見えます。ただ、状態の札を見れば次が決まる並びにしました。一覧の仕事は、眺めることじゃなくて、次の一件を決めることなので。")],
  0),
 ([("client", "一件開いたら？"),
   ("an", "注文の詳細です。明細を見て、そのまま承認へ進めます。数量と金額は同じ画面で見比べられるように。"),
   ("client", "行ったり来たりしないと。"),
   ("an", "そうです。業務の流れと画面を対応させておけば、画面を移る理由が仕事の理由と一致するので。")],
  2),
 ([("client", "カートの画面も、見られますか。"),
   ("an", "その画面の画は残ってないんです。"),
   ("client", "無い？"),
   ("an", "はい。無い画面は作ってません。"),
   ("an", "あと、これは全部、見本の画面です。中身も架空で、動いている仕組みの記録じゃありません。決めたのは、状態より次にすること、という画面の考え方のところまでですね。")],
  None),
], "見本の画面の記録で、中身は架空です。実装や導入の効果を示すものではなく、カートの画面の画はありません。"),
}

# PFエピソード原稿 C（storefront / product-photos / analytics）
# 形は build.py の STORIES（Tamary）と同じ：
#   slug: (題, [ ([(client/an, 台詞), ...], そのあとに入る素材番号 or None), ... ], 末尾の注記)
# 素材番号は build.py works の各件の画像リストの番号。見出し・まとめなし、地続き。
# 記録にある課題と決定だけを砕けた対談の口語に組み直したもので、実際の発言の引用ではない。
# 3件とも記録が薄いため短くし、効果・日付・出来事・数字は足していない。
# 出典：build.py works 本文と画像注釈、旧PF works/analytics-dashboard.html（Shopify API→GAS→タブ集計）。
# MEMORY.md／workspace記録／Notion検索では、この3件の中身を足せる記録は見つからなかった。
# 実名なし（client は "KicksWrap"）、顧客情報・金額・秘密なし。

CAST_C={
# slug: (clientの呼び名, clientのプロフィール一行)
"storefront":("KicksWrap","商品の良さはあるのに、ページで伝わりきっていない。更新も、担当者の手で回したい。"),
"product-photos":("KicksWrap","商品画像が少なく、特徴を補う画がない。ECとAmazon、どちらでも使える形が要る。"),
"analytics":("KicksWrap","売上は見えているのに、どこから直すかが決まらない。数字の切り口がほしい。"),
}

STORIES_C={
"storefront":("足すほど伝わらなくなるページを、整えるまで",[
 ([("client","商品ページ、説明も比較もFAQも、入れたいものはどんどん増えるんですよね。"),
   ("an","増えますよね（笑）。で、ここがやっかいで。"),
   ("client","やっかい？"),
   ("an","情報って、足すほど伝わらなくなるんですよ。足りないんじゃなくて、置き方の問題だったりします。")],
  None),
 ([("client","じゃあ、削るんですか。"),
   ("an","削る前に、形を整えましょう。見出しの大小、比較表、質問と回答の形。この三つです。"),
   ("an","たとえば比べたいときって、商品の説明を何ページも往復したくないじゃないですか。特徴、サイズ、カラー、先端チップ。違いは同じ表に置く。目が一回で済む形です。")],
  0),
 ([("client","FAQも、ただ並べればいいわけじゃなくて。"),
   ("an","そうです。質問を選んだら、その回答が開く。全部開きっぱなしにすると、結局どこを読めばいいか分からなくなっちゃうので。"),
   ("an","聞きたいことが決まってる人には、その答えだけを渡す。それで十分なんですよ。")],
  1),
 ([("client","見た目が整えば、それで終わりですか。"),
   ("an","いや、読んでるのは人だけじゃないんです。"),
   ("client","えっ。"),
   ("an","検索とAIも読んでます。見出しの大小とか、質問と回答の形が崩れてると、人には読めても機械には伝わらない。人にも、検索とAIにも、同じ並び方で渡す。ページを二つ作るんじゃなくて、並び方を一つに整える話です。")],
  None),
 ([("client","作り方のほうは、どうするんです。今、外部のページ作成サービスに頼ってる部分があって。"),
   ("an","そこはShopifyの標準の作りへ、段階的に移しましょう。一気に全部、じゃなくて段階的に。"),
   ("client","標準に寄せると、何がいいんですか。"),
   ("an","担当者の手で更新できるようになります。直すたびに誰か待ち、っていう状態が減るはずです。"),
   ("an","読む人と、読み取る機械と、更新する担当者。三方に同じ並び方で渡せたら、この仕事は終わりです。移すほうは、済んだ分とこれからの分がありますけど。")],
  None),
],"実際のお店に出ている画面（2026.10.13撮影）です。検索で何位になったか、売上がどう変わったかは載せていません。"),

"product-photos":("一枚の上手さより、増えても崩れない決まりを作るまで",[
 ([("client","ECの商品画像、数が少ないんですよね。特徴を補う画像もなくて。"),
   ("an","うん、そこですね。じゃあまず聞きたいんですけど、作りたいのは上手い一枚ですか、それとも増やせる形ですか。"),
   ("client","増やせる形、ですかね。商品はこれからも増えるので。"),
   ("an","じゃあ決まりから作りましょう。一枚の上手さより、増えても崩れない決まりのほうです。")],
  None),
 ([("client","ECだけじゃなくて、Amazonでも使いたいんです。"),
   ("an","じゃあ最初から、両方で使える形にします。"),
   ("an","写真に、文字で特徴を足す形にしましょう。場所が変わっても、伝えたいことは文字の側が持ってくれるので。")],
  0),
 ([("client","文字主体って、ただ大きく書けばいいんですか。"),
   ("an","大きいのは、商品の名前といちばん言いたいことまで。文字の強さは3段階に分けます。"),
   ("client","3階層。"),
   ("an","いちばん言いたいこと、補うこと、細かいこと。全部同じ強さで書くと、結局どれも読まれないんですよ。あと背景の濃さと配色も、決まりにしておきます。毎回その場で決めると、枚数が増えたときにばらばらになっちゃうので。")],
  1),
 ([("client","決まりで固めると、全部同じ顔になりませんか。"),
   ("an","なります。だから固めきらないんです。"),
   ("an","画一的な型にはしません。文字の強さと、背景の濃さと、色の組み合わせは決める。でも商品ごとに表情が出る幅は残す。キーパーとシューレースと消しゴムで、同じ顔してたら変じゃないですか。"),
   ("client","たしかに（笑）。"),
   ("an","揃えるところと、揃えないところ。そこを先に分けておけば、あとから増えても破綻しません。")],
  2),
],"2024年から続く商品画像の記録です。EC・Amazon両対応。どれだけ押されたか、売上がどう変わったかは載せていません。"),

"analytics":("数字を並べる前に、切り口を決めるまで",[
 ([("client","売上、落ちてるのは分かるんです。ただ、どこから直せばいいのかが決まらなくて。"),
   ("an","ああ、それ数字が足りないんじゃなくて、切り口が無いやつですね。"),
   ("client","切り口？"),
   ("an","合計を見ても「落ちた」しか分からないじゃないですか。知りたいのは、原因の在り処と、改善の優先度ですよね。そこが決められる状態を作りましょう。")],
  None),
 ([("client","対象はShopifyの売上です。取引でいうと41,000件くらいあって。"),
   ("an","41,000！　それは手で触る数じゃないですね（笑）。"),
   ("an","取り込みに手作業を挟まない形にします。Shopifyから数字を手で貼らなくていい形にして、スプレッドシートのタブごとに集計します。"),
   ("client","手で運ばないんですね。"),
   ("an","そうです。置き場所まで決まってるので、貼り付けのミスで結論が変わる、みたいなことは無くしたいんですよ。")],
  None),
 ([("client","で、どう切るんですか。"),
   ("an","商品別、時期別、売り場別。この三つです。"),
   ("an","商品で切れば、どの商品の話なのかが分かる。時期で切れば、いつからの話なのかが分かる。売り場で切れば、どこの話なのかが分かる。原因の在り処って、この三つでだいたい絞れるんですよ。"),
   ("client","なるほど。"),
   ("an","数字を並べるより、優先度を決められる切り口を置く。表の仕事はそこまでで、決めるのは人の側です。")],
  None),
 ([("client","で、原因は分かったんですか。"),
   ("an","ここに書くのは、原因を絞れる状態まで作ったところまでです。"),
   ("an","金額そのものも、何が原因だったかも載せません。載せるのは、どう切れるようにしたかまで。そこは正直に線を引いておきます。")],
  None),
],"表の作りの記録です。売上額や原因、改善の結果は載せていません。"),
}

STORIES.update(STORIES_A); STORIES.update(STORIES_B); STORIES.update(STORIES_C)
CAST={"tamary":("お店","店","会員証と特典を、来店のたびに迷わず扱いたい。決済は今のレジのまま。")}
for _k,_v in CAST_A.items(): CAST[_k]=("KicksWrap","KW",_v["client_desc"])
for _d in (CAST_B,CAST_C):
 for _k,(_n,_desc) in _d.items(): CAST[_k]=(_n,"KW",_desc)

STORY_JS="""<script>
(function(){
var els=[].slice.call(document.querySelectorAll(".reveal,.wipe"));
var reduced=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
if(reduced){els.forEach(function(e){e.classList.add("in")});return}
/* 画面の端で出すと、読む位置に来る頃には動きが終わっている（2026-12-21歩夢）。
   上端が画面の82%を越えたら、その回に越えた分だけ順番に出す。
   IntersectionObserver単独に頼らず、スクロール・リサイズ・400msごとの
   位置照合でも同じ判定をするので、出てこないまま残ることはない。
   位置で判定するので、まだ下にあるものを先に全部出すこともない。 */
var ticking=false;
/* 動画は自動再生しない。ポスターと再生ボタンで出し、押した人だけが始める。
   スクロールで現れるのは器（ポスター）まで。手動で止めた動画を
   位置照合が再生し直す不具合があったため（2026-12-21）。 */
function show(e,d){e.style.setProperty("--d",d+"ms");e.classList.add("in")}
function check(){ticking=false;
 var line=window.innerHeight*0.82,batch=0,left=[];
 els.forEach(function(e){if(e.classList.contains("in"))return;
  var r=e.getBoundingClientRect();
  if(r.bottom<0){show(e,0)}                       /* 既に通り過ぎた分は即座に */
  else if(r.top<line){show(e,Math.min(batch*120,600));batch++}
  else left.push(e)});
 els=left;
 if(!els.length)clearInterval(timer)}
function ask(){if(!ticking){ticking=true;requestAnimationFrame(check)}}
window.addEventListener("scroll",ask,{passive:true});
window.addEventListener("resize",ask);
window.addEventListener("load",ask);
var timer=setInterval(check,400);   /* 保険：スクロール通知を取りこぼしても位置で拾う */
check()})();
</script>"""
def plain_story(f):
 # 話の中では作る側の言葉を出さない（歩夢 2026-12-21）。詳細ページの注記はそのまま
 for a,b in [("UIモック","見本の画面"),("ワイヤーフレーム","骨組みの図"),("プロトタイプ","試作"),("Figma／試作","設計と試作"),("Figma","画面の設計"),("合成データのみ","架空の回答のみ"),("合成試験","試験用のお店での試験"),("送信OFF","送信しない設定"),("OFF版","送らない設定の版"),("実サービス未接続","本物にはまだつないでいない"),("架空データ","架空の数字")]: f=f.replace(a,b)
 return f
def story_html(slug,w,i):
 title,scenes,end=STORIES[slug]; imgs=w[8]; out=""
 face=f'<img class="av" src="../images/ayumu-20261221.jpg" alt="" loading="lazy">'
 cname,cmark,cdesc=CAST[slug]
 plate=f'<span class="av plate" aria-hidden="true">{cmark}</span>'
 for msgs,im in scenes:
  m=""
  for j,(who,t) in enumerate(msgs):
   if who=="pause": m+=f'<p class="pause reveal">{t}</p>'; continue
   av=face if who=="an" else plate; nm="AN" if who=="an" else cname
   m+=f'<div class="talk {who} reveal" style="--d:{min(j,4)*70}ms">{av}<p><b>{nm}：</b>{t}</p></div>'
  if im=="screens":
   f='<figure class="shot wide wipe"><img src="../assets/selected-work/tamary-figma-screens.png" alt="Figma — カード、チケット、履歴、メニュー、スタッフ確認までの一連の画面" loading="lazy"><figcaption><span>Figma ― お客さまの画面から、スタッフの確認まで</span><span>1024 × 158</span></figcaption></figure>'
  elif im is not None:
   f=fig(imgs[im]).replace("<figure",'<figure class="shot wipe"',1) if 'class=' not in fig(imgs[im]).split(">")[0] else fig(imgs[im]).replace('class="','class="shot wipe ',1)
  else: f=""
  out+=m+plain_story(f)
 cast=f'''<div class="cast reveal"><p class="k">P R O F I L E</p>
 <div class="person"><span class="plate" aria-hidden="true">{cmark}</span><b>{cname}</b><p>{cdesc}</p></div>
 <div class="person"><img class="face" src="../images/ayumu-20261221.jpg" alt="中島 歩夢"><b>中島 歩夢</b><p>横浜を拠点とするデザイナー／開発者。余白を、設計する。</p></div></div>'''
 if slug=="tamary": cast=cast; cast+=plain_story('<figure class="hero wipe"><img src="../assets/selected-work/tamary-poster.jpg" alt="会員証のプロトタイプ。カード、チケット、履歴"><figcaption><span>Tamary ― 会員体験のプロトタイプ</span><span>Figma／プロトタイプ</span></figcaption></figure>')
 return f"""<script>document.documentElement.classList.add("js")</script><div class="lead"><p class="meta" style="display:flex;gap:0;border:1px solid var(--ink);width:fit-content;font-size:11px;margin-bottom:7vh"><span style="padding:8px 18px">図 {i+1}</span><span style="padding:8px 18px;border-left:1px solid var(--line)">{w[1]}</span><span style="padding:8px 18px;border-left:1px solid var(--line)">この仕事の話</span></p>
 <h1>{title}</h1></div>
 <div class="story">{cast}
 <div class="talkflow">{out}</div>
 <p class="end">{end}</p>
 <p class="more">{ref(slug+".html","図 "+str(i+1)+"　"+w[1]+"の画面へ戻る",back=True)}</p></div>{STORY_JS}"""

def page(title,body,root="",current="works",story=None):
 # story=(実績詳細のhref, 話のhref, 実績名, "works"|"story")。
 # 話のある実績は詳細と話の両画面で同じ切り替えを保持する：Works＝詳細、About｜この仕事の話＝話。
 # ただし詳細を開いている時にWorks（現在地）をもう一回押したらホーム（目録）へ戻る（2026-12-21歩夢）。
 # 話の画面ではWorks＝詳細のまま。トップ・About・話の無い実績は通常のWorks（目録）／About（プロフィール）
 if story:
  d,s,n,cur=story
  wh, wl = (root+"index.html","Works ― 図面目録へ戻る") if cur=="works" else (d,f"Works ― {n}の実績")
  nav=(f'<a class="sw" href="{wh}" aria-label="{wl}"{" aria-current=\"page\"" if cur=="works" else ""}>Works</a>'
       f'<a class="sw" href="{s}" aria-label="About ― {n}のこの仕事の話"{" aria-current=\"page\"" if cur=="story" else ""}>About<small>この仕事の話</small></a>')
 else:
  nav=(f'<a href="{root}index.html"{" aria-current=\"page\"" if current=="works" else ""}>Works</a>'
       f'<a href="{root}about.html"{" aria-current=\"page\"" if current=="about" else ""}>About</a>')
 return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="{root}style.css?v={hashlib.md5(CSS.encode()).hexdigest()[:8]}"></head><body>
<a class="skip" href="#main">本文へ</a>
<header><nav aria-label="主要" style="display:contents">{nav}</nav></header>
<main id="main">{body}<footer><span>余白は、空きではない</span><span>縮尺 ― 実寸</span></footer></main></body></html>'''
(R/"style.css").write_text(CSS)
# 表紙＋目録＋一葉ずつ
def thumb(im):
 # 小図も切り抜かない。図枠の中で全体を縮尺表示。画像待ちは枠と文字だけ
 if im[0]=="wait": return '<span class="thumb waiting" aria-hidden="true">画 像<br>待 ち</span>'
 if im[0]=="video": return f'<span class="thumb"><img src="{ROOT}{im[2]}" alt="" loading="lazy"></span>'
 return f'<span class="thumb"><img src="{ROOT}{im[0]}" alt="" loading="lazy"></span>'
idx=""
for i,w in enumerate(works):
 k,t,n,a=part_of(i)
 if i==a:
  if i: idx+="</div>"
  idx+=f'<h3><span style="margin:0">{k}</span><b>{t}</b><span>図 {a+1} ― {a+n}</span></h3><div class="ledger">'
 idx+=f'''<a href="works/{w[0]}.html" aria-label="図 {i+1} {w[1]}の詳細を見る">{thumb(w[8][0])}<span class="tx"><span class="no">図 {i+1}　{w[3]}／{w[4]}</span><span class="nm">{w[1]}</span><span class="jd">{w[2]}</span><span class="st">{w[5]}</span></span><span class="go">{ARR}</span></a>'''
idx+="</div>"
cover=f'''<div class="cover"><p class="vert">余白は、空きではない。要素同士をどう接続するかの、判断そのもの。</p>
<h1>何を置くかより、<span class="gap"></span><em>何を、置かないか。</em></h1>
<p class="note">画面の良し悪しは、置いたものの数ではなく、何を先に判断したかで決まります。ここに置いたのは完成品の一覧ではなく、十六の判断です。画のあるものと、本番で動いているものだけを載せています。</p>
<div class="dim"><span>余 白</span></div>
<div class="titleblock"><div><b>図名</b><span>設計判断 十六図 ― 四部</span></div>
<div><b>対象</b><span>顧客の画面／業務の仕組み／運用と導入／場の設計</span></div>
<div><b>縮尺</b><span>実寸 ― 画面は切り抜かず、全体を示す</span></div>
<div><b>色</b><span>図面は墨一色。色は作品に委ねる</span></div><div><b>備考</b><span>構想・設計段階で画の無いものは載せない。架空データは注釈に明記する</span></div></div>
<p class="toindex">{ref("#index","図面目録")}</p></div>
<section class="index" id="index"><h2>図 面 目 録</h2><p class="how">十六図はここで一望できます。判断の一行と小図で選び、本文と画面の全体は各図の一葉で読んでください。小図も切り抜かず、図枠の中で全体を示しています。</p>{idx}</section>
<p class="more">{ref("about.html","About")}</p>'''
(R/"index.html").write_text(page("Works",cover))
for i,(s,n,dec,c1,c2,st,why,rows,imgs) in enumerate(works):
 d="".join(f'<div class="row"><b>{a}</b><span>{b}</span><span>{c}</span></div>' for a,b,c in rows)
 pv=works[i-1] if i>0 else None; nx=works[i+1] if i+1<len(works) else None
 left=(f'<a href="{pv[0]}.html" rel="prev"><span class="k">前の図　図 {i}</span><span class="v">{pv[1]}</span></a>' if pv else '<span class="none">図 1 ― 最初の図</span>')
 right=(f'<a class="next" href="{nx[0]}.html" rel="next"><span class="k">次の図　図 {i+2}</span><span class="v">{nx[1]}</span></a>' if nx else '<span class="none" style="justify-content:flex-end">図 16 ― 最後の図</span>')
 pager=f'<nav class="pager" aria-label="図の移動">{left}<a class="home" href="../index.html#index"><span class="k">目 録</span><span class="v">図面目録</span></a>{right}</nav>'
 body=f'''<div class="lead"><p class="meta" style="display:flex;gap:0;border:1px solid var(--ink);width:fit-content;font-size:11px;margin-bottom:7vh"><span style="padding:8px 18px">図 {i+1}</span><span style="padding:8px 18px;border-left:1px solid var(--line)">{n}</span><span style="padding:8px 18px;border-left:1px solid var(--line)">{st}</span></p>
 <h1>{dec}</h1></div>
 <h2 class="sec memo">設 計 の メ モ</h2><p style="font-size:16px">{why}</p><div class="diagram" style="margin-top:6vh">{d}</div>
 {f'<p class="more">{ref(s+"-story.html","この仕事の話 ― 会話で追う")}</p>' if s in STORIES else ""}
 {flow_html(s,imgs)}
 <h2 class="sec">{"画 像 ― 待 ち" if all(x[0]=="wait" for x in imgs) else "画 面 ― 全 体"}</h2><div class="stack">{"".join(fig(x) for x in imgs)}</div>
 <p class="small" style="margin-top:8vh">画面と写真は切り抜かず、全体を示しています。実装UI・操作設計プロトタイプ・モック・再現画面・図解・架空データは、注釈にその旨を明記しています。</p>
 {pager}
 <p class="more">{ref("../about.html","About")}</p>{FLOW_JS if s in FLOWS else ""}'''
 (R/"works"/f"{s}.html").write_text(page(n,body,"../",story=(s+".html",s+"-story.html",n,"works") if s in STORIES else None))
about='''<div class="profile"><div class="head"><div>
<p class="eyebrow">Design the Margin</p>
<h1>余白を、<span class="gap"></span><em>設計する。</em></h1></div>
<figure><img src="images/ayumu-20261221.jpg" alt="中島 歩夢" width="591" height="591">
<figcaption>中島 歩夢</figcaption></figure></div>
<div class="intro"><p class="role">横浜を拠点とするデザイナー／開発者</p>
<p class="seq">Subject → Question → Structure → Margin → Action</p>
<p class="creed">AIと実装は、デザインの判断を速くするための手段とし、AIにおけるデザイナーの価値を日々模索している。</p></div>
<div class="dim"><span>余 白</span></div></div>
<h2 class="sec">経 歴</h2><div class="diagram">
<div class="row"><b>2019–2021</b><span>ABC-MART</span><span></span></div>
<div class="row"><b>2021–2022</b><span>GORIDE</span><span>並行して 2021– youthfull</span></div>
<div class="row"><b>2022–2023</b><span>SODA メディア部門</span><span></span></div>
<div class="row"><b>2023</b><span>エニグモ</span><span></span></div>
<div class="row"><b>2024–</b><span>KicksWrap</span><span></span></div>
<div class="row"><b>2025.12–</b><span>デザイン×AIコーディング</span><span></span></div></div>'''
for i,w in enumerate(works):
 if w[0] in STORIES: (R/"works"/f"{w[0]}-story.html").write_text(page(w[1]+" ― この仕事の話",story_html(w[0],w,i),"../",story=(w[0]+".html",w[0]+"-story.html",w[1],"story")))
stories="".join(f'<p class="more">{ref("works/"+w[0]+"-story.html","図 "+str(i+1)+"　"+w[1]+" ― この仕事の話")}</p>' for i,w in enumerate(works) if w[0] in STORIES)
about+=f'<h2 class="sec">仕 事 の 話</h2><p>実績ごとに、課題がどう決まっていったかを会話の形で読めます。</p>{stories}'
(R/"about.html").write_text(page("About",about,current="about"))
print("pages",2+len(works)+len(STORIES))
