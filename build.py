#!/usr/bin/env python3
# 世界観: 余白を測る図面。PF自体は一枚の設計図面で、各実績は図面目録に載る一葉。
# 線・注釈・寸法は意味のあるものだけ（実際の余白、画像の実寸、画面の状態）。
# 画像は一切切り抜かない。全体を原寸比率で見せ、文字と画面の緊張は配置で作る。
import pathlib,hashlib
from design_decisions import CSS as DECISION_CSS, visual as decision_visual, D as DECISION_DATA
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
.ref .v{padding:0 18px}.ref .go{padding:0 14px}
/* Homeを足して三つ並び（2026-12-21歩夢）。話の画面は「About｜この仕事の話」まで入るので、スマホは枠の余白だけ詰めて一列に収める */
header a{padding:0 13px;gap:8px}header a small{padding-left:8px}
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
border:1px solid var(--line);display:block;margin:0 auto;object-position:50% 28%}
/* figcaption全般はflex（左寄せ）なので、名前は写真の中心に置き直す。字間の末尾分も補正 */
.profile figcaption{display:block;text-align:center;font-family:var(--serif);font-weight:600;font-size:22px;letter-spacing:.12em;padding-left:.12em;margin-top:20px}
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
("wholesale","KicksWrap 卸受注","注文の状態ではなく、次にすべきことが見える画面にする。","業務UI","卸受注","2026.12.21撮影／モック 2026.10.13",
"卸の受注では、商品・数量・精算・注文の状態が絡み合います。状態を並べるだけでは、担当者は次に何をすべきか分かりません。どの画面でも「次にすること」が一つに絞れるよう、業務の流れと画面を対応させました。",
[("商品","選ぶ","在庫と単価を並べて見せる"),("カート・精算","確かめる","数量と金額を同じ画面で照合する"),("注文","処理する","状態より、次にすべきことを前に出す")],
[("assets/wholesale-current-synthetic-20261221.png","受注一覧（管理側、2026.12.21撮影・合成データのみ）。受付日・卸先・注文状態で絞り込み、注文・請求・物流の状態を並べる。表示例の取引先と数字で、実際の注文ではありません","1440 × 1000",""),
 ("assets/selected-work/wholesale-products-mock-20261013.jpg","UIモック — 商品選択（卸先）。検索とカテゴリ、価格を見て追加する","1265 × 712","mid off"),
 ("assets/selected-work/wholesale-detail-mock-20261013.jpg","UIモック — 注文詳細（管理側）。明細の確認から承認まで","1265 × 712","")]),
("diagnosis","靴の汚れ診断","商品名の前に、「これは落とせるか」から入る。","診断UI","靴のケア","本番稼働／現行画面 2026.12.21",
"靴の汚れに困る人の出発点は、商品名ではなく「これは落とせるか」です。写真から素材と状態を確かめ、理由を示してからケアの方法と用品へつなぐ。素材が布なら二つの商品を両方出し、革の部分には使わないと書く。言い切る格好よさより、靴を傷めない答え方を選びました。相談室のAI問い合わせとは別の仕事です。",
[("疑問","落とせるか","写真と素材から入る"),("判断","なぜそう言えるか","根拠を先に示す"),("処方","何を使うか","絞り切らず、注意を添える")],
[("assets/diagnosis-current-20261221.png","現行の診断画面（2026.12.21撮影・写真は未送信） — 「その一足の状態を、写真で確認。」商品一覧ではなく、自分の靴の写真から始まり、結果で分かることを先に示す","860 × 1700","portrait"),
 ("assets/diagnosis-real-result-20261221.png","現行の診断結果（2026.12.21・試験診断） — Lv.4「緊急手術」。破れの大きいキャンバス靴では用品を勧める前に素材と状態の確認へ回し、洗浄できる場合だけ基本ケアへ進む。入力写真は画面内のとおり Wikimedia Commons の写真で、お客さまの写真ではありません","860 × 1960","portrait"),
 ("images/kw/dr-shin-cart.png","おすすめケア用品 — 結果の次に、使うものと価格。まとめてカートに入れられる","429 × 415","portrait"),
 ("video","media/selected-work/drshin-shoe-diagnosis.mp4","assets/selected-work/kw-poster.jpg","本番の動作動画（2026.09.04収録） — 写真の選択から、診断の結果と推奨商品まで。現在の画面とは異なる場合があります"),
 ("assets/07b-brain-diagnosis-card-grid-1440-synthetic.png","現行本番 — Brain内の診断結果（2026.12.24撮影・合成デモ表示で実顧客情報なし）。結果はカードで並び、写真・判定レベル・素材を一目で確かめる。開くと写真と取得データが読める形に広がる","1440 × 900",""),
 ("assets/selected-work/brain-wireframe-diagnosis-20261116.jpg","操作設計プロトタイプ — Brain内の診断の集計（2026.11.16・架空データ・実サービス未接続）","1280 × 906","mid off")]),
("drshin","Dr.SHIN相談室","答えられる質問と、答えられない質問を、入口で分ける。","AI問い合わせ","シューケア相談","本番稼働／公開画面 2026.12.21",
"ケアの相談にAIが答える問い合わせの仕組みです。配送や注文の話は最初の画面で分けて、答えられない質問を受けさせない。裏側では相談の履歴を遡れるようにし、知識を足す改修は測って勝ったものだけを入れる。写真で判定する靴の汚れ診断とは別の仕事です。",
[("入口","何の相談か","ケアと配送・注文を分ける"),("回答","お店の説明の言葉で","勝手な説明を足さない"),("運用","どう使われたか","履歴を遡り、測ってから入れる")],
[("assets/drshin-public.jpg","公開画面 — シューケア相談室（2026.12.21撮影・質問未入力）。ケアの相談と、配送や注文の問い合わせ先を、入口で分ける","439 × 743","portrait"),
 ("assets/selected-work/brain-bot-mock-20261022.jpg","設計資料 — Brain内のAI質問ボットの確認（2026.10.22・説明用モック・架空データ）。現行画面ではありません。左の目次でも、AI質問ボットとスニーカー診断は別の項目です","1425 × 950","")]),
("cs","KicksWrap CS","AIに任せる判断と、人が持つ判断を、画面で分ける。","業務UI","問い合わせ対応","本番画面（合成デモ表示） 2026.12.24",
"自動化の品質は、どこまで任せるかの線引きで決まります。定型対応の自動送信を運用し、例外は人が確認します。専用のCS受信箱は維持し、Brainに会話履歴と集計を接続しました。境目が見える受信箱にし、担当者の前には確認すべきものだけが残る形にしています。",
[("AI","分類・下書き","件数の多さを引き受ける"),("人","例外対応・確認","責任を持つ"),("画面","境目の表示","判断が要る件だけを残す")],
[("assets/04-brain-email-cs.png","現行本番のBrain メールCS（2026.12.24撮影・合成デモ表示で実顧客情報なし）。左の一覧から問い合わせを選び、AI下書きと人の確認を分けて返信する","1600 × 1354",""),
 ("assets/selected-work/brain-cs-mock-20261022.jpg","実装UI — Brain内のメールCS（2026.10.22・架空データ）。件数、送信の区分、スレッドと下書きの状態。第1段階の状況確認で、返信操作の画面ではありません","1425 × 950","mid"),
 ("assets/selected-work/brain-wireframe-cs-analytics-20261116.jpg","操作設計プロトタイプ — CS対応の分析（2026.11.16・架空データ・実サービス未接続）。問い合わせの種類と、AI・人の対応状況","1280 × 906","off2 mid")]),
("brain","AI Brain","知識を貯める場所ではなく、使う場所につながる形にする。","情報設計","知識基盤","本番画面（合成デモ表示） 2026.12.24／ワイヤーフレーム 2026.11.16",
"ノート、処理待ち、関係図、診断。役割ごとに画面を分けながら、情報がどこから来て、どこで使われるかを追えるようにしました。つながりが見えることが、信頼の前提です。",
[("取り込む","ノート・資料","出所を残す"),("整える","処理待ち・関係図","つながりを見せる"),("使う","診断・CS","参照元へ戻れる")],
[("assets/03-brain-conversation-history.png","現行本番のBrain 会話履歴（2026.12.24撮影・合成デモ表示で実顧客情報なし）。左は質問だけの一覧、選んだ会話を右に開き、内部フィードバックを記録する","1600 × 1266",""),
 ("assets/selected-work/brain-dashboard-mock-20261022.jpg","UIモック — 統合管理画面（2026.10.22・架空データ）","1425 × 950",""),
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
 ("assets/stockout-demo.png","発注シートと欠品判定 — 本番と同じ画面（2026.12.21撮影・すべて架空データ）。販売可能数と30日売上を並べ、差と判定を示す。撮影時点は社内への知らせを入れる前で画面に「発報OFF」とありますが、いまは倉庫の分から社内へ知らせる設定です。画面内の日付と数字も架空です","1561 × 889","mid")]),
("asklayer","KicksWrap 自作AskLayer","顧客の声を、借りた仕組みの外へ出さない。","業務UI","顧客アンケート","本店配備済み・配信OFF",
"外部サービスのアンケートに代わる、オンラインストア向けの顧客アンケートです。既存の運用を引き継ぎながら、ストアの要件に合わせて直せる形にしました。作成、公開、回答、集計、書き出しまでを一続きにし、実配信は内容を確認してから入れる順番にしています。",
[("作る","設問・公開","ストアの中で完結する"),("集める","回答","配信は確認の後に入れる"),("使う","集計・書き出し","改善へ戻せる")],
[("assets/asklayer-filled-example-20261221.png","アンケート管理画面（2026.12.21撮影・合成データによる入力例）。設問と選択肢を入れた下書きと一覧。配信はアンケートごとに許可する形で、画面のとおり送信・配信はOFF、配置なし","1320 × 1020",""),
 ("assets/asklayer-dev-synthetic-response.png","回答プレビュー — 開発店の隔離試験（2026.12.21撮影・合成データのみ、送信OFF）。設問は1問ずつ、必須と進み具合を示し、選択肢は大きく押せる形に","1400 × 738",""),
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
"diagnosis":("遷移図","写真を出す、結果を読む、用品を選ぶまでが一続きです。後ろの2枚は運用が確かめる画面で、お客さまの遷移ではありません。",[(0,"写真を出す","現行画面"),(1,"診断結果","実画面"),(2,"おすすめケア用品","実画面"),(3,"写真から診断まで","本番動画・旧収録"),(4,"診断の状況確認","Brain内")],[("写真を診断する","go"),("使うものを見る","go"),("動作の記録","rel"),("運用が確かめる","rel")]),
"drshin":("画面の関係","お客さまが相談する画面と、運用が確かめる画面は別の場所にあります。線は画面遷移ではなく、相談が運用へ渡る関係です。",[(0,"シューケア相談室","公開画面"),(1,"AI質問ボットの確認","設計資料・2026.10")],[("運用が確かめる","rel")]),
"storefront":("ページの区画","別の画面への遷移ではなく、同じ商品ページの中の区画です。比べる表と、質問に答える場所を並べています。",[(0,"比較表","公開画面"),(1,"FAQ","公開画面")],[("同じ商品ページ","rel")]),
"product-photos":("型の展開","画面遷移はありません。同じ決まりが商品ごとにどう展開するかを示します。",[(0,"キーパー","商品画像"),(1,"シューレース","商品画像"),(2,"消しゴム","商品画像")],[("同じ決まり","rel"),("同じ決まり","rel")]),
"wholesale":("遷移図","卸先が商品を選んで注文し、管理側の一覧に届き、詳細で承認するまで。カートと精算の画面素材は無いため、線の言葉だけで示し、画面は作っていません。",[(1,"商品一覧","卸先・モック"),(0,"受注一覧","管理側・合成データ"),(2,"注文詳細","管理側・モック")],[("カート・精算を経て注文が届く","go"),("一覧から開く","go")]),
"inventory":("遷移図","在庫の一覧で数と鮮度を見て、発注シートで判定の根拠を確かめる。どちらも本番と同じ画面、架空データです。",[(0,"在庫一覧","本番画面"),(1,"発注シート・欠品判定","本番画面")],[("判定を確かめる","go")]),
"cs":("画面と過程","先頭が現行本番の受信箱です。全件・要対応・予約送信・失敗で分け、左の一覧から件を選びます。公開用の撮影では顧客情報を伏せ、件を選ぶ前の画面です。後ろの2枚は前段とプロトタイプで、現行からの遷移ではありません。",[(0,"受信箱","本番・顧客情報非公開"),(1,"メールCSの状況確認","2026.10.22"),(2,"CS対応の分析","プロトタイプ")],[("前段の画面","rel"),("分析の設計","rel")]),
"brain":("画面とワイヤー","先頭が現行本番の会話履歴（顧客情報は非公開）、後ろは統合管理のモックと役割を分けたワイヤーフレームです。骨組みが先にあって実画面になった順番ではないため、過程として正直に並べています。",[(0,"会話履歴","本番・顧客情報非公開"),(1,"統合管理画面","モック"),(2,"資料・チャット・下書き","ワイヤー"),(3,"画面の関係図","ワイヤー")],[("前段の見本","rel"),("役割を分ける","rel"),("つながりを示す","rel")]),
"asklayer":("遷移図","作って配信を決める管理画面と、回答する側、集める側の集計。配信はまだOFFで、後ろの2枚は合成試験です。",[(0,"作成・個別配信","合成データ・配信OFF"),(1,"回答プレビュー","合成試験"),(2,"集計と書き出し","合成試験")],[("許可してから届く","rel"),("回答が完了すると","go")]),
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
   ("an","そのままです。レジは数字の置き場にして、画面はこちらで作ります。入れ替えないで、組み合わせて使う前提でいきましょう。"),
   ("client","助かります。"),
   ("an","あと、ポイントと特典の数字の正は、今のレジの側に置きます。アプリの側に別の数字を正として立てません。数字が二つあると、「で、どっちが正しいの？」って必ずなるので。")],
  None),
 ([("client","お客さんの画面だけ作れば、済みますかね。"),
   ("an","それが、済まないんですよ。"),
   ("client","えっ。"),
   ("an","来店の場面って、見せる人と確かめる人がいるじゃないですか。お客さん向けの会員画面と、スタッフ向けの確認操作。両方作って、呼び方と順番も揃えます。片側だけ整えても、店頭で言葉が合わなくなっちゃうので。")],
  "screens"),
 ([("client","会員証も特典も履歴も、全部一画面に入れたいんです。"),
   ("an","入ります。ただ、同じ重さでは置かないです。"),
   ("client","重さ？"),
   ("an","会員証を出すのは数秒で済ませたいです。でも特典探しは、比べて選ぶ時間そのものが楽しいところですよね。だから急ぐものは上に固定して、選ぶものには下に広い面積を渡します。優先順位は機能の数じゃなくて、使う場面の時間で決めましょう。")],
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
   ("an","画面の判断とスマホの都合が絡んじゃうんですよ。詰まったときに、どっちで詰まってるのか分からなくなります。手元で触って確かめることと、レジとのつながりを試すことも、分けて進める計画です。"),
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
   ("an","分からないまま成功にしちゃうのが、いちばん危ないんですよ。レジからの返事が途切れたら成功とはみなしません。復旧してから、保存された結果を確かめる方針にしました。特典とか残高の数字は、楽観で進めていいものじゃないので。"),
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
"inventory": ("散らかった在庫を、ひとつのアプリにまとめるまで", [
 ([("client","社内で話しててさ。アプリみたいなものを作って、Amazon・クニロジ・卸の在庫管理と発送指示を全部まとめられたらいいなと思って。7月23日に、実装したいものの要件をもらうから、また相談させて。"),
   ("an","分かりました。先に1つ確認です。Amazon分の在庫の振り分けって、一度クニロジを経由して各倉庫へ配送でしたっけ？ 液体は東村山経由でクニロジへ送ってもらう形だったか、流れがしっかり思い出せずで。"),
   ("client","液体みたいに快速船便で送れないものと、日本で組み立てるものは、クニロジか東村山でやってもらってAmazonに納品してる。それ以外は中国からAmazonへ直納品。"),
   ("an","そうですよね。そこの流れを楽に管理するのが、一番ハードルの高い部分だと感じています。要件でそちらも出そろいそうなら、開発はスムーズかと。")],
  None),
 ([("client","要件のたたき台は渡したんだけど、一元化アプリって、加えたい機能が多くて複雑だから。こんがらないように、段階ごとに確認と修正をしながら進めてもらえる？"),
   ("an","進め方について、少し赤を入れさせてください。過去にやってきた発注の自動化と中国在庫の自動化は、もともと段階に分けて進めてきたものです。今回の一元化は、新規の依頼として受け取っています。"),
   ("an","特に気になるのは、東村山の在庫の把握と、別の方が作った仕組みの作り直しです。作り直しは相手のサーバーにあるので、新規開発には組み込めません。あと、運用のルールや手引きにあたる部分の棚卸しと、確定した要件が要ります。"),
   ("an","メインの機能だけのアプリならすぐ着手できます。段階ではなく、メインを先に作って、残りは更新の順番として考え直したほうがスムーズだと思います。"),
   ("client","提案どおり、メインに取り組んで、あとから追加で進めてもらって大丈夫。")],
  0),
 ([("an","アプリを作るにあたって、クニロジやAmazonからデータを取る必要があると思いますが、その点は問題ないですか、と確認いただいていましたね。クニロジは専用の窓口があるので、国立側に許可をもらえれば大丈夫かと。Amazon側は調査結果をまとめました。"),
   ("client","了解。"),
   ("an","あと、現在の在庫管理がどう動いているか、現行の仕組みベースで教えてください。15〜20分ほど、話だけ聞ければ。"),
   ("client","今日11時からでどう？"),
   ("an","可能です。")],
  None),
 ([("an","クニロジの窓口でどこまでできるか、国立側に聞いてほしい項目を選びました。在庫が取れるか、情報の新しさ、つなぎ方と費用、書き戻しができるか、の4つです。"),
   ("an","東村山の件も聞かせてください。入荷・出荷の連絡を、共通の場所へ移せそうな環境はありますか？ パソコンが置いてあるだけでも、管理や連絡の手間はだいぶ見直せます。"),
   ("client","PCは使えて、表に数を打ち込むくらいならできる。今はグループLINEでやり取りしてる。 bot用の別のグループを作って、数量変更の型を送るくらいならできそう。"),
   ("an","正直な話、今後の運用を考えるとLINEはしんどいです。ビジネス向けの道具ではないので、自動化の術があっても管理と開発の手間がかさみます。卸も東村山も、共通の場所を持つべきだと思います。今LINEでできていることのほとんどは、属人化が理由です。将来的には、アプリの中に連絡の場所を持たせるほうが良いと感じています。")],
  None),
 ([("an","調査は7割ほど進んでいて、課題に上がるのは連絡の場所の多さです。卸はアプリ完成後に含める形で、設計を分けようと思います。"),
   ("an","理想は、アプリの中に取引先ごとの連絡場所を持たせて、そこから注文できる形です。在庫の状況から一時判断を出し、個数を承認したうえで、発注できるかどうかの返信を自動で送る。以降の細かなやり取りもそこで行ってもらい、その記録を読みに行けるので、月ごとの発注判断の考え方も育てていけます。属人化は大幅に減らせると踏んでいます。"),
   ("an","もう1つは、擬似的な卸向けのお店を設ける形です。在庫があるものだけ注文できて、無いものは売り切れ表示。こちらで発注可否を判断する手間がなくなり、卸側も注文しやすくなります。")],
  1),
 ([("an","楽天出店の件です。楽天側の倉庫を使う形ではなく、注文が来たらクニロジから発送する形なら、今の設計のままで実現できます。アプリ上は、クニロジの数を楽天の在庫として数える項目を増やして、楽天で売れた分を引いた数を、クニロジ保管数の正とする形です。"),
   ("client","楽天の在庫を、クニロジの在庫に合わせて自動で更新できる？ あと、楽天で注文を受けてクニロジから発送されたら、伝票番号と発送情報を楽天へ自動で反映できる？"),
   ("an","1つ目は、販売数を2つの販路で固定することで可能です。2つ目は、現段階ではできません。楽天の仕組み上、外部から伝票番号を反映できるかどうか、公式の情報に見当たらないです。妥当なのは、アプリを作ったうえで公式の窓口に問い合わせることです。"),
   ("an","推測ですが、クニロジができないと言うのは、楽天との連携が対応外だからだと思います。楽天での運用の規模が決まっていない以上、今の計画に一緒に載せるのはリスクを感じます。"),
   ("client","ありがとう。楽天の件は別途時間を作ろう。進行中の一元アプリで進めてもらえると助かる。実際に運用して管理画面を確認してから、一元アプリに組み込むことはできるよね？"),
   ("an","承知しました。画面の参考という意味ではできます。")],
  None),
 ([("client","今の業務の流れを一回ヒアリングしてから、アプリの画面を決める感じでお願い。"),
   ("an","画面の形から決めすぎると、本当に楽になるのか、に対して遠回りになる気がしています。業務の流れを順に書き起こして全体を見てから、画面の骨格を立てる。流れの整理が先で、画面はそのあとです。"),
   ("client","モックの件ありがとう。左の在庫と発送のところはすごくいいと思う。このままで大丈夫。ただ発注のところが、どうしても分かりにくい印象が強くて。"),
   ("an","では発注の部分は、代替案を作ります。")],
  None),
],"Slackでのやり取り（2026年6月〜7月）がもとです。在庫アプリは実際に動いている仕組みです。画面は本番と同じもので、数字は架空のデータです。"),


"diagnosis": ("「落とせるか」から始まる、靴の汚れ診断", [
 ([("pause","とある分析会議の時"),
   ("an","オンラインストアで買い物してる以上、自分の靴がどれくらい汚いかなんて体感湧きにくいと思うんです。"),
   ("client","確かに、じゃあどうするの？"),
   ("an","靴の健康診断。と称して、写真だけで汚れのレベルとか、自分の靴ごとに洗い方がわかる機能とかあったらどうですか？ 僕はAIでこういうアプリ作れると思ってます。"),
   ("client","おー、めっちゃいいね。どう作るつもり？"),
   ("an","まずはアプリ開発素人なので、色々AIと壁打ちしつつ、調査から始めてみます。"),
   ("client","OK。できそうだったら依頼するから、まずは下調べよろしく。")],
  None),
 ([("pause","後日……"),
   ("an","モックできました。コスト諸々考えて、最初はGeminiを脳みそに作りたいと思います。"),
   ("client","AIって画像解析できるの？"),
   ("an","できますよ。特にGemini（当時Nano Banana 2が出た頃）は、最近画像の識別能力が高いので、靴のモデルや見た目も間違い少ないと思います。"),
   ("client","けど汚れとか素材の判定は？ うちもいろんな動画やサービスといえど、過去何百足洗ってるけど、意図した提案ってできるのかな。AIに丸ごと任せたくない。"),
   ("an","大丈夫です。まずはスコア形式で、素材と汚れ別でどのくらい酷いのか、どんな商品を勧めたいのか、判定表を作成しました。"),
   ("client","おー、それだとAIはなぞって回答する感じ？"),
   ("an","いえ、もちろんAIにも判断させる余地は残します。なのでこの判定表とは別に、ラフな条件を指定して、あとはAIに判断を委ねる。そんなイメージです。"),
   ("client","そんなことできるの？"),
   ("an","できますが、AIに判断を任せたくない、は半分裏切る形になります。まずはテスト稼働させて、データを集め、ナレッジとしてAIに覚えさせていけば、意図しない提案を減らすことができるので、そのように進めていこうと思います。"),
   ("client","とりあえずやってみて、PDCA回してくしかないね。OK、ありがとう。")],
  0),
], "診断は実際に動いている仕組みです。AIが相談に答えるDr.SHIN相談室とは別の仕事です。"),

"drshin": ("シューケアの相談に答える、AIの相談室", [
 ([("client","シューケア専用のAI検索みたいなの、オンラインに設置できないかな？ おすすめの商品を聞けたり、画像を上げたらその汚れに合う商品を紹介してくれたり、スエードの汚れの落とし方を教えてくれたり。"),
   ("an","おそらくできるかと思います。原理としては、AIの仕組みを使うのが必須になると思います。"),
   ("client","見積もりと納期、もらえる？"),
   ("an","火曜日に見積もりを共有しますね。")],
  0),
 ([("an","見積もりです。進め方は、知識を整える、裏側と相談画面を作る、試して店につなぐ、の順です。保守は他の仕組みとの兼ね合いもあるので、完成後に相談させてください。"),
   ("an","あと、納品は3月25日以降の着手になります。一部の知識は、シューケア自動診断のほうで作ったものが活かせると思います。"),
   ("client","知識を整えるっていうのは、こちらでシューケアのデータを手で教える必要があるの？ それともサイト内の情報や動画を取り込んで作る感じ？ あと、相談室のページの見た目と実装は、見積もりに入ってる？ メニューバーから行ける想定なんだけど。"),
   ("an","知識は、診断側の知識が流用できれば追加作業なしで使えます。流用できない場合は、サイトや動画から情報を集めて整えます。手で教えることもできますが、集め方をそろえたほうが効率的です。相談室ページの設計と実装、メニューバーからのリンクも、見積もりに含む想定です。")],
  None),
 ([("an","確認させてください。相談室の置き場所とリンクは、どう考えていますか？ あと、答える対象は全ブランド・全商品に広げるのか、キックスラップに絞るのか。回答の仕方が変わる部分です。"),
   ("client","相談はチャット形式で答えてくれるイメージ。メニューバーから相談室に行けるようにしたいし、トップページのバナーからも行けるようにしたい。対象は全ブランド、全商品で。"),
   ("an","質問の回数と、画像は何枚まで想定していますか？ あと、使う人の登録は要りますか？"),
   ("client","回数は無制限。画像は1枚まで。登録は要らない、アカウントもなし。"),
   ("an","画像はチャットに添付する形ですね。知識の参照範囲は、サイトの中だけですか？ 動画など外の知識も含めますか？"),
   ("client","画像はチャット添付で。参照範囲は、動画などサイト外も含めて。"),
   ("an","利用規約はどうしますか？ こちらで作ることもできますが、別途費用がかかります。あと、相談室ページそのものは作る想定で合っていますか？"),
   ("client","規約はうちで作る。相談室ページは、チャット形式のページのイメージで合ってる。")],
  1),
 ([("an","もうひとつ確認です。相談室ページと診断ページは、同じものですか？ 別ものですか？"),
   ("client","ごめん、僕の伝え方が悪かった。相談室ページと診断ページは一緒です。チャット形式で質問できるページが、相談室でもあり診断でもある。僕の言う診断ページは、全部相談室のことだと思って。"),
   ("an","分かりました。では、チャットで相談に答える1つのページとして作ります。")],
  None),
 ([("an","最後に確認です。知識の参照範囲はサイト外も含める、で合っていますね。知識をどういう形で整えるかは、決まっていますか？ あと、診断と相談室の違いはどう整理しますか。"),
   ("client","参照範囲はサイト外も含めるで合ってる。知識の整え方は、僕が作る。診断と相談室は同じもの。")],
  None),
], "Slackでのやり取り（2026年3月〜4月）がもとです。相談室は実際に動いている仕組みです。写真で判定する靴の汚れ診断とは別の仕事です。"),

"cs": ("定型対応と、人が確認する例外を分けるまで", [
 ([("client","問い合わせ、AIに任せたいけど全部はちょっと。"),
   ("an","全部はやめときましょう。分類と下書きはAI、送信と例外は人です。"),
   ("client","件数はAI、責任は人。"),
   ("an","そうです。境目が画面で見える形にします。")],
  None),
 ([("client","最初から今の受信箱じゃなかったよね。"),
   ("an","第一段階は見る画面でした。件数、送信の区分、やりとりと下書きの状態ですね。返信はできませんでした。"),
   ("client","見るだけ。"),
   ("an","何が来てるか分からないまま、送る道具だけ作るのは違いますしね。まず見渡して、それから操作です。"),
   ("client","CSだけ別アプリの話もあった。"),
   ("an","やめました。知識と診断と同じBrainの中です。離れてるとタブを行き来するだけになりますから。")],
  1),
 ([("client","今の受信箱は？"),
   ("an","左で件を選んで、会話を読んで、下書きを直して、送る欄まで一画面です。ただ実際のお客さんのメールとはまだつないでません。今は今までのやり方で人が送ってます。"),
   ("client","下書きそのまま送る人、いそう。"),
   ("an","だから編集する欄にしてあります。承認ボタンだけだと読まなくなりますし。"),
   ("client","二人同時に確認したら？"),
   ("an","架空の問い合わせの試験では、閉じる内部の記録は1件だけでした。二重に閉じたり送ったりは避けたいところです。")],
  0),
 ([("client","多いのは「届かない」系だね。"),
   ("an","あれは決まりを固定してます。まずShopifyで注文の状態と、予約商品が無いか見ます。全部の件でやります。"),
   ("client","毎回？"),
   ("an","予約が混ざってるかで答えが変わりますから。飛ばすとだいたい間違います。"),
   ("client","配送が止まってたら？"),
   ("an","担当支店が分かる件は、人が見てよければ、まず支店に保管されてないか聞いてもらう返信にします。分からないことを分かるふりはしません。"),
   ("an","発送の問い合わせを自動で調べて返すところは改修中です。実際のお店のメールとはまだつないでません。今は下書きまでが仕組みで、注文を確かめるのも送るのも人です。")],
  None),
 ([("client","予約注文の返信、何度か直したね。"),
   ("an","直しました。商品名と数量、準備ができ次第発送、発送したらメールですね。そこまでは入ってました。足りなかったのは「予約商品以外を先に送ることや、必要なものだけの発送はできない」の一文です。"),
   ("client","聞かれる前に書くやつ。"),
   ("an","次に聞かれること、だいたい決まってますからね。最初に言えば往復が一回減ります。署名を必ず付ける、長くなったら改行を入れる、その辺も一緒に固定しました。")],
  None),
 ([("client","自動で返してるのも一部あるよね。"),
   ("an","最初の返事だけ自動のものがあります。人が書く返事とは分けて、範囲は勝手に広げません。"),
   ("client","広げたくなるけど。"),
   ("an","なりますね。でも根拠なく広げるのがよくある事故ですから。"),
   ("client","返金の件は？"),
   ("an","返信だけで閉じず、返金の処理も一緒に進めます。言葉だけ先でも、お客さんからは何も起きてないのと同じですし。"),
   ("an","下は対応の分析の設計です。問い合わせの種類と、AIと人の対応状況を見る画面ですね。まだ本物につないでない試作です。")],
  2),
 ([("client","結局どこまで自動になる？"),
   ("an","今は人が送ります。決まった内容だけ先に送ってあとで見る形にするかは、試した内容と結果を見てから決めます。"),
   ("client","送信は人が持つ、と。"),
   ("an","そうです。架空の問い合わせの試験は進んでますけど、実際のお客さんへ自動では送ってません。速くするのと勝手に送るのは別の話ですから。")],
  None),
], "当時の設計記録です。2026.12.23時点では専用のCS受信箱で定型自動送信が稼働し、例外は人が確認。Brainには会話履歴・集計を接続しています。画面例は合成データで、返信品質の改善率は未計測です。"),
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
 ([("client", "診断の答えの元になる知識、あちこちにあるんだよね。直すたびにどこ直すか迷う。"),
   ("an", "それが一番まずいです。"),
   ("client", "まずい？"),
   ("an", "同じ知識が二か所だと、片方だけ直って片方古いままになります。どっちの答えが出ているか分からなくなります。"),
   ("an", "直す場所はBrainひとつです。診断とつないだらBrainを読んで答える形に決めてあります。つなぐのはまだこれからです。")],
  None),
 ([("client", "知識を足したり、引っ込めたりは？"),
   ("an", "Brain側で「使う／使わない」を切り替えるだけです。診断のほうを直しに行きません。"),
   ("client", "一か所なら迷わないか。"),
   ("an", "そうです。問い合わせ対応も同じBrainに入れます。知識と診断の状況と問い合わせ、同じ場所で見渡せます。")],
  1),
 ([("client", "お客様の写真もBrainに入るの？"),
   ("an", "入れません。そこは線を引いています。"),
   ("client", "へえ。"),
   ("an", "混ぜると、何を誰に見せていいか分からなくなります。"),
   ("an", "代わりに「どの知識の、どの版を使ったか」は診断のたび残します。答えが変なら元まで戻れます。")],
  None),
 ([("client", "Brainが読めない日は、診断も止まる？"),
   ("an", "止めない設計です。診断側に読むだけの控えを置いて、自動で写しておきます。"),
   ("client", "本家がだめなら控えで、と。"),
   ("an", "そうです、通常どおり答えます。ただ控えは読むだけです。直す場所が二つになったら、元の問題に戻りますから。")],
  None),
 ([("client", "この画面、最初からこうだったの？"),
   ("an", "いえ。先に全部を一か所で見る見本があって、そのあと役割を分けた骨組みの図です。"),
   ("client", "分けたって？"),
   ("an", "資料とチャットと下書きを三列にしています。ノート、処理待ち、関係図、診断です。分けても、情報がどこから来てどこで使われるかは追えるようにしています。"),
   ("an", "きれいな順番ではないので、そのまま並べています。")],
  2),
 ([("client", "関係図まで描くんだ。"),
   ("an", "つながりが見えないと信じられないですよね。"),
   ("client", "まあね。"),
   ("an", "取り込むときは出所、整えるときはつながり、使うときは参照元に戻れます。貯めるだけで終わらせません。")],
  3),
 ([("client", "チャットの履歴、古いのが見られないんだよね。"),
   ("an", "最新の50件で止まっていました。60日分の中で50件ずつ遡れる形に直して、実際に使うほうに入れてあります。"),
   ("client", "広がったんだ。"),
   ("an", "遡れるようになっただけです。残す期間も、誰が見られるかも変えていません。便利にするついでに権限まで広げません。")],
  0),
 ([("client", "定期分析の分類、うまくいった？"),
   ("an", "初回は20件ぜんぶ確認待ちでした。"),
   ("client", "ぜんぶ？"),
   ("an", "仕分けられたのはゼロでした。直した版で見直して20件中3件、17件は保留のままです。"),
   ("an", "無理に確定はさせません。分からないものを分かったことにすると置き場が信じられなくなります。もう一回動かして確かめるのが残っています。")],
  None),
 ([("client", "で、診断との接続は切り替わってる？"),
   ("an", "まだです。"),
   ("client", "まだか。"),
   ("an", "今動いているものと見比べるのと、記録をどこにどれだけ残すかの確認が先です。設計が決まったのと使えるのは別です。")],
  None),
], "当時の設計記録です。2026.12.23時点では会話・CS履歴、診断ログと画像を接続済み。旧診断のコメント原文や純売上など未取得の項目があり、導入効果は未計測です。掲載画面は顧客データなしの合成・設計素材です。"),

"asklayer": ("借りているアンケートを、作って、まだ送っていない話", [
 ([("client", "お客様アンケート、外部のサービス借りてるんだけど。自分たちで作れない？"),
   ("an", "作りましょう。ただ、まるごとですよ。"),
   ("client", "まるごと？"),
   ("an", "今のやり方を確かめながら引き継げる形にします。仕組みをやめたら仕事のやり方まで変わった、が一番困ります。"),
   ("an", "置き場所はShopifyの管理画面の中、裏側は別です。お店の中で完結して、やりたいことに合わせて直せます。")],
  None),
 ([("client", "楽天のお客様にも送れる？"),
   ("an", "範囲には入れました。ただ送る方法がまだ確かめられていないので、楽天の分は手つかずです。条件もあります。"),
   ("client", "条件？"),
   ("an", "注文が入ったら送る相手の一覧までです。送り方は楽天が認めた方法だけです。管理画面は触らず、公式の情報だけでどこまでできるか確かめます。"),
   ("an", "あと楽天の初回は、商品のレビューではなくて「注文の体験」を聞くもので固定です。特典なし、非公開です。")],
  None),
 ([("client", "特典付けたほうが答えてもらえそうだけど。"),
   ("an", "そこは欲張らないほうがいいです。"),
   ("client", "うーん。"),
   ("an", "正式な送信と回答の経路が確認できるまでは送りません。曖昧なまま進めると約束だけ先にできます。")],
  None),
 ([("client", "回答のデータはどこに置くの？"),
   ("an", "Brainと同じです。自分たちの置き場に入れて、月額の保管サービスは契約しません。"),
   ("client", "契約しないで済むんだ。"),
   ("an", "Brainで回っているやり方に揃えます。ただ置き場ひとつだけは心配なので、控えの形も決めました。"),
   ("an", "会社のスプレッドシートに表ごとに書き出して、何かあったら元へ戻します。本物の回答ではまだ回していません。")],
  None),
 ([("client", "控えって、本当に戻せるの？"),
   ("an", "そこは、試験用の架空の回答で確かめました。"),
   ("client", "本物じゃないやつで。"),
   ("an", "試験用の場所へ戻して受付再開、同じ回答が二重にならないところまでです。あるかより、戻せたかですね。")],
  None),
 ([("client", "答える側の画面は？"),
   ("an", "設問は一問ずつです。必須かどうかと進み具合を出して、選択肢は大きく押せる形です。"),
   ("client", "一問ずつか。"),
   ("an", "全部並べると長く見えますよね。下は試験用のお店で本店と切り離して試したものです。架空の回答だけ、送信しない設定です。")],
  1),
 ([("client", "集計のほうは？"),
   ("an", "同じ試験で、完了した一件がそのまま集計に出ています。アンケートを直したら、直す前と混ぜずに集計します。"),
   ("client", "一件だけ。"),
   ("an", "一件です。でも下書き保存から回答、集計、表のファイルを書き出して読み直すまで、その一件で通してあります。"),
   ("an", "あと、見られた回数を測っていない数字は作らずに「未計測」と出します。ゼロと測っていないのは別ですから。")],
  2),
 ([("client", "じゃあ、もう本店で送れるね。"),
   ("an", "いえ、まだ送っていません。そこがこの話の題名です。"),
   ("client", "ああ、そうだった。"),
   ("an", "本店には送らない設定の版です。実画面で、お客様に紐づいたものゼロ件、送信も配信もしない、公開ゼロ、配置なしです。本物の回答の保存も配置も配信も、まだつないでいません。"),
   ("an", "配信は試した内容と結果を確かめて、いいとなってからです。作れたから送る、にはしません。")],
  0),
], "試験用のお店での試験と、本店へ送らない設定の版を入れたところまでの記録です。本物の回答の保存・配置・配信はまだつないでおらず、実際のお客様への送信は行っていません。"),

"wholesale": ("壊れた卸ツールを、自作アプリで置き換えるまで", [
 ([("client", "ごめん、卸向けで使ってたツールが壊れちゃって。昔の外注さんのミスらしいけど、保守料でまたコストかかるみたいなんだ。自作アプリ作ったら解決できない？"),
   ("an", "どんな不具合ですか？ 場合によっては、こっちでも直せないか検討したいです。"),
   ("client", "向こうのサーバーの問題みたい。これって治せる？"),
   ("pause", "（当時の状況）外注先管理のサーバーは直接保守できず、自社で運用できる構成への見直しを検討した。"),
   ("client", "それってどれくらいで作れる？ 結構急ぎたい。"),
   ("an", "であれば、7日間で最大見繕って納品します。"),
   ("client", "助かる。")],
  None),
 ([("pause", "3日後……"),
   ("an", "細かいところは使いながら修正と追加で！ まずはこれで、卸の受注を再開してください。"),
   ("client", "ありがとう。今後こういう機能も欲しい……"),
   ("an", "了解しました！"),
   ("client", "どうやって最短で作ったの？"),
   ("an", "オーダーの中に、汎用のUIでいいってご指定がありましたよね。"),
   ("client", "うん。"),
   ("an", "まずは要件と機能を整理。その後、何も装飾を施してない、テキストと四角枠の図解ラフを描いて、AIに読み込ませるんです。"),
   ("client", "ほうほう。"),
   ("an", "HTMLで骨格を作らせて、四角いブロックの積み重なりなんで、A1とか呼称を付けたんです。"),
   ("client", "それで？"),
   ("an", "あとは簡単で、直したいパーツを名指しで、「〜して」と感覚的に伝えました。"),
   ("client", "だから時間かからずにできたのか。"),
   ("an", "ですです。僕自身もUIを考える時、汎用って聞くと、人それぞれ違いはありますが、Google慣れしてる人たちなら、そういうアプリの配置とかサイドバーとか、見慣れたパーツや配置から大きくブレなければいいと思ったので。今回、時間かかる要素が少なく済んだのは、コンサルしてて良かった点でした。")],
  0),
], "卸受注は実際に動いている仕組みです。受注一覧は合成データの画面で、実際の注文情報は出していません。")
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
"storefront":("商品ページの見出しを、ひとつの並びに整えるまで",[
 ([("client","ごめん、言葉足らずだったんだけど。商品ページにH3タグとか余分なタグが入ってて、SEO的にマイナスを受ける可能性があって。余分なタグを削除したいって話。"),
   ("an","商品ページの構成を変える依頼ですね。おそらく今の仕組みに依存している見た目なので、思い切った変更になります。例えるなら、今のデザインの器をいじると、ページ構成が壊れる恐れがあります。"),
   ("client","現状だと、商品名も価格も特徴も、全部見出しタグで並んでるんだよね。改善後は、商品名が一番大きくて、特徴・比較表・お役立ち情報がその下に並ぶ、シンプルな形にしたい。"),
   ("an","分かりました。テーマのコードを確認して、各見出しタグがどのファイルから来ているか調べながら修正していきます。")],
  None),
 ([("an","調査の結果です。見出しが太っている原因は、大きく二つに分かれます。ボタン等の共通部分は一括で直せますが、ページ作成アプリやレビューアプリに依存する部分は一括では直せません。"),
   ("client","アプリ側が原因なのか。"),
   ("an","はい。現在使っている54商品に共通する部分は、アプリ側の編集で解決する見込みです。比較表は表の形なので、見出し指定されている箇所の特定と修正が少し細かくなります。いずれも手作業になります。"),
   ("client","見積もりは？"),
   ("an","まずは確認と調査から進めます。実装は別で、54商品分を手作業で直す形です。"),
   ("client","了解、それでよろしく。")],
  0),
 ([("client","今回の依頼で、今後発売する新商品も、最初から最適化済みで出せるようになる？ それとも毎回依頼し続けないと難しい？"),
   ("an","今回はコードを商品ごとに書き換える形なので、随時書く必要があります。簡単にできる仕組みは、別で新たに考える必要があります。最もシンプルなのは、AIに手順を覚えさせて、決まった形で作らせることだと思います。"),
   ("client","構築は別で見積もり？"),
   ("an","別で用意させていただきます。"),
   ("client","SEOチームからも、見積もりと合わせて進めてほしいと依頼を受けてるので、修正で進めてもらうようによろしく。"),
   ("an","承知しました。納期は着手から約2週間で進めさせていただきます。"),
   ("client","了解。")],
  None),
 ([("client","他のページも気になってて。ショップリスト、FAQ、使い方のページも、見栄えのいい並びにするために見出しタグが大量に入ってる。これを標準の仕様で再現できればと思ってる。"),
   ("an","3ページの改装も足せます。特にショップリストは、検索の観点でも優先度が高いと思います。"),
   ("client","確認中なので、もう少し待ってもらえると助かる。"),
   ("an","では一旦、商品ページの整理だけ優先して取り組みますか？ 他のページは別途、慎重に考えて進めるのも良いかと思います。")],
  1),
 ([("client","商品ページは、特徴の部分は標準のカラム、動画は標準の動画、みたいに置き換えられるものがいくつかあると思ってて。比較表だけ、別のやり方への置き換えが必要かなって感じ。本質から逃げてるか確認なんだけど、標準の備え付けの機能を使えば解決できる問題ってことだよね？"),
   ("an","ご認識の方向性は合っています。ただ、標準の機能は複数商品で共有されるため、商品ごとに変えたい部分は、商品別に作り直しが必要になります。完全に置き換えはできない、が正直なところです。"),
   ("client","なるほど。"),
   ("an","あと、標準の側にも一部、コードの乱れは見られます。最小の手間で組み立てても、結局コードの書き換えが必要な箇所は出てきます。すごく簡単にまとめると、公式のブロックとそうでないブロックで一緒に建てようとしている状態です。後から公式のものだけ抜き取る、となると特定と抜き出しが大変で、中長期では最善ではないです。"),
   ("client","想定でもいいんだけど、ページ作成アプリは完全に使わないで、現在の構成の並びで表現できるって認識で良いのかな？")],
  None),
],"Slackでのやり取り（2026年7月〜8月）がもとです。実際のお店に出ている画面（2026.10.13撮影）で、検索で何位になったか、売上がどう変わったかは載せていません。"),

"product-photos":("一枚の上手さより、増えても崩れない決まりを作るまで",[
 ([("client","ECの商品画像、少ないんだよね。特徴を補う画像もなくて。"),
   ("an","作りたいのは上手い一枚ですか？　それとも増やせる形ですか？"),
   ("client","増やせる形かな。商品はこれからも増えるし。"),
   ("an","じゃあ決まりからですね。一枚の上手さより、増えても崩れない決まりを作ります。")],
  None),
 ([("client","ECだけじゃなくて、Amazonでも使いたい。"),
   ("an","最初から両方で使える形にしましょう。写真に文字で特徴を足します。"),
   ("client","文字？"),
   ("an","場所が変わっても、伝えたいことは文字が持ちます。")],
  0),
 ([("client","文字は大きく書けばいいの？"),
   ("an","大きいのは名前といちばん言いたいことまでです。強さは3段階にします。"),
   ("client","3段階。"),
   ("an","いちばん言いたいこと、補うこと、細かいこと。全部同じ強さだと、どれも読まれません。背景の濃さと配色も決めます。毎回決めると、増えたときにばらばらになりますので。")],
  1),
 ([("client","決まりで固めると、全部同じ顔にならない？"),
   ("an","なりますね。だから固めきりません。"),
   ("client","どこまで決めるの？"),
   ("an","文字の強さと、背景の濃さと、色の組み合わせまでです。商品ごとに表情が出る幅は残します。キーパーとシューレースと消しゴムが同じ顔してたら変ですし。"),
   ("client","まあそうなるね。"),
   ("an","揃えるところと、揃えないところ。先に分けておけば、増えても破綻しません。")],
  2),
],"2024年から続く商品画像の記録です。EC・Amazon両対応。どれだけ押されたか、売上がどう変わったかは載せていません。"),

"analytics":("数字を並べる前に、切り口を決めるまで",[
 ([("client","売上、落ちてるのは分かる。ただ、どこから直せばいいのかが決まらなくて。"),
   ("an","数字が足りないんじゃなくて、切り口が無いやつですね。"),
   ("client","切り口？"),
   ("an","合計じゃ「落ちた」しか分からないんですよ。知りたいのは、原因の在り処と、改善の優先度ですよね。")],
  None),
 ([("client","対象はShopifyの売上。取引でいうと41,000件くらいある。"),
   ("an","41,000ですか。手で触る数じゃないですね。"),
   ("an","取り込みに手作業は挟みません。手で貼らなくていい形にして、スプレッドシートのタブごとに集計します。"),
   ("client","手で運ばないんだ。"),
   ("an","置き場所まで決まってますから。貼り付けのミスで結論が変わるのは無くしたいです。")],
  None),
 ([("client","で、どう切るの？"),
   ("an","商品別、時期別、売り場別。この三つです。"),
   ("client","それで分かる？"),
   ("an","どの商品か、いつからか、どこか。原因の在り処はだいたい絞れます。"),
   ("client","決めるのはこっちか。"),
   ("an","そうです。表は、優先度を決められる切り口を置くところまでです。")],
  None),
 ([("client","で、原因は分かったの？"),
   ("an","ここに書くのは、原因を絞れる状態まで作ったところまでです。"),
   ("client","金額は？"),
   ("an","金額も、何が原因だったかも載せません。どう切れるようにしたかまでです。")],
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
 <div class="person"><a href="../about.html" aria-label="About"><img class="face" src="../images/ayumu-20261221.jpg" alt="中島 歩夢"><b>中島 歩夢</b></a><p>横浜を拠点とするプロダクトデザイナー。担当領域：UX/UIデザイン。</p></div></div>'''
 if slug=="tamary": cast=cast; cast+=plain_story('<figure class="hero wipe"><img src="../assets/selected-work/tamary-poster.jpg" alt="会員証のプロトタイプ。カード、チケット、履歴"><figcaption><span>Tamary ― 会員体験のプロトタイプ</span><span>Figma／プロトタイプ</span></figcaption></figure>')
 return f"""<script>document.documentElement.classList.add("js")</script><div class="lead"><p class="meta" style="display:flex;gap:0;border:1px solid var(--ink);width:fit-content;font-size:11px;margin-bottom:7vh"><span style="padding:8px 18px">図 {i+1}</span><span style="padding:8px 18px;border-left:1px solid var(--line)">{w[1]}</span><span style="padding:8px 18px;border-left:1px solid var(--line)">この仕事の話</span></p>
 <h1>{title}</h1></div>
 <div class="story">{cast}
 <p class="story-context">{DECISION_DATA[slug]["context"]["boundary"]}</p><p class="story-context">設計の記録　/　当時の会話・再構成を含みます。現在の稼働状況は実績詳細を参照してください。</p><div class="talkflow">{out}</div>
 <p class="end">{end}</p>
 <p class="more">{ref(slug+".html","図 "+str(i+1)+"　"+w[1]+"の画面へ戻る",back=True)}</p></div>{STORY_JS}"""

def page(title,body,root="",current="works",story=None):
 # story=(実績詳細のhref, 話のhref, 実績名, "works"|"story")。
 # 話のある実績は詳細と話の両画面で同じ切り替えを保持する：Works＝詳細、About｜この仕事の話＝話。
 # ただし詳細を開いている時にWorks（現在地）をもう一回押したらホーム（目録）へ戻る（2026-12-21歩夢）。
 # 話の画面ではWorks＝詳細のまま。トップ・About・話の無い実績は通常のWorks（目録）／About（プロフィール）
 # Worksの左隣にHome（2026-12-21歩夢）。Home＝表紙と全案件スクロールのbetween.html、Worksの行き先は今までどおり
 home=f'<a href="{root}between.html">Home</a>'
 active_attr=' aria-current="page"'
 if story:
  d,s,n,cur=story
  wh, wl = (root+"index.html","Works ― 図面目録へ戻る") if cur=="works" else (d,f"Works ― {n}の実績")
  nav=(home+f'<a class="sw" href="{wh}" aria-label="{wl}"{active_attr if cur=="works" else ""}>Works</a>'
       f'<a class="sw" href="{s}" aria-label="About ― {n}のこの仕事の話"{active_attr if cur=="story" else ""}>About<small>この仕事の話</small></a>')
 else:
  nav=(home+f'<a href="{root}index.html"{active_attr if current=="works" else ""}>Works</a>'
       f'<a href="{root}about.html"{active_attr if current=="about" else ""}>About</a>')
 return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="{root}style.css?v={hashlib.md5(CSS.encode()).hexdigest()[:8]}"></head><body>
<a class="skip" href="#main">本文へ</a>
<header><nav aria-label="主要" style="display:contents">{nav}</nav></header>
<main id="main">{body}<footer><span>余白は、空きではない</span><span>縮尺 ― 実寸</span></footer></main></body></html>'''
CSS += DECISION_CSS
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
 idx+=f'''<a href="works/{w[0]}.html" aria-label="図 {i+1} {w[1]}の詳細を見る">{thumb(w[8][0])}<span class="tx"><span class="no">図 {i+1}　{DECISION_DATA[w[0]]["context"]["area"]}</span><span class="nm">{w[1]}</span><span class="jd">{w[2]}</span><span class="st">{w[5]}</span></span><span class="go">{ARR}</span></a>'''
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
 {decision_visual(s)}
 <h2 class="sec memo">設 計 の メ モ</h2><p style="font-size:16px">{DECISION_DATA[s]["ux_note"]}</p><div class="diagram" style="margin-top:6vh">{d}</div>
 {f'<p class="more">{ref(s+"-story.html","この仕事の話 ― 会話で追う")}</p>' if s in STORIES else ""}
 {flow_html(s,imgs)}
 <h2 class="sec">{"画 像 ― 待 ち" if all(x[0]=="wait" for x in imgs) else "画 面 ― 全 体"}</h2><div class="stack">{"".join(fig(x) for x in imgs)}</div>
 <p class="small" style="margin-top:8vh">画面と写真は切り抜かず、全体を示しています。実装UI・操作設計プロトタイプ・モック・再現画面・図解・架空データは、注釈にその旨を明記しています。</p>
 {pager}
 <p class="more">{ref("../about.html","About")}</p>{FLOW_JS if s in FLOWS else ""}'''
 (R/"works"/f"{s}.html").write_text(page(n,body,"../",story=(s+".html",s+"-story.html",n,"works") if s in STORIES else None))
about='''<div class="profile"><div class="head"><div>
<p class="eyebrow">Design the Margin</p>
<h1>夢と人の、<span class="gap"></span><em>間に立つ。</em></h1></div>
<figure><img src="images/ayumu-20261221.jpg" alt="中島 歩夢" width="591" height="591">
<figcaption>中島 歩夢</figcaption></figure></div>
<div class="intro"><p class="role">プロダクトデザイナー</p><p class="profile-domain">担当領域　UX/UIデザイン</p><div class="profile-practice"><span>課題・利用場面</span><span>体験・情報設計</span><span>画面・意匠</span><span>検証・改善</span></div>
<p class="creed" style="margin-top:3.2vh!important">使う人が迷う瞬間を捉え、体験と情報の優先順位を決める。<br>AIは、その判断を試作・実装・改善へつなぐ手段です。</p></div>
<div class="dim"><span>余 白</span></div></div>
<h2 class="sec">余 白 の こ と</h2>
<p>余白は空白ではない。何かが立ち上がるよう設計された「間」のこと。</p>
<p>余った場所でも、要らないものを捨てた跡でもありません。最初から、空けておくと決めた場所です。ただ空いていれば余白になるわけではなく、誰の話なのか、何を問うているのか、どこまでが境界で、その先に何とつながりうるのか、次に何が動くのかが見えてはじめて、余白になります。それらが欠けていれば、余白ではなく曖昧さです。</p>
<p>両側に意味のあるものがあってはじめて、間は橋になります。近すぎると考える余地がなく、遠すぎると接続できない。ちょうどいい距離を置いたときに、離れていたものがつながります。余白は、接続のためにあります。</p>
<p>だから、答えに急ぐ前に、問いを置きます。価値も、始める前に決め切って閉じません。作るものに価値を押し込むのではなく、意図的に開いた間の中で問いと価値が出会い、新しい気づきが立ち上がる条件を作る。思考が動ける間を設計すること。それが Design the Margin です。</p>
<p>AIの登場で、デザイナーの市場価値は大きく変わりました。人に任せることとAIに任せることの境界線が大事だと言われますが、現場ではもっと詳細な線引きが必要です。人は考えて判断する時間に従事し、AIには仕事を走らせる。それがあるべき姿だと思っています。</p>
<p>では、現場の先に何があるのか。目指したいゴールです。それは夢や希望で、希望や夢を掲げているのは会社であり、一人の人間です。人が掲げたゴールと人の間に立って線を結び、まだ見えないものを形にしていくことができるのは、デザイナーの仕事だと思っています。間に立って、線を結び、形にする。余白思考の真髄は、そこにあります。</p>
<h2 class="sec">経 歴</h2><div class="diagram">
<div class="row"><b>2019–2021</b><span>ABC-MART</span><span></span></div>
<div class="row"><b>2021–2022</b><span>GORIDE</span><span>並行して 2021– youthfull</span></div>
<div class="row"><b>2022–2023</b><span>SODA メディア部門</span><span></span></div>
<div class="row"><b>2023</b><span>エニグモ</span><span></span></div>
<div class="row"><b>2024–</b><span>KicksWrap</span><span></span></div>
<div class="row"><b>2025.12–</b><span>デザイン×AIコーディング</span><span></span></div></div>
<h2 class="sec">使 え る ツ ー ル</h2><div class="diagram">
<div class="row"><b>デザイン</b><span>Adobe Photoshop<br>Adobe Illustrator<br>Adobe XD</span><span>Adobe InCopy<br>Adobe Lightroom<br>Figma</span></div>
<div class="row"><b>AI・実装</b><span>Codex<br>Claude Code<br>Gemini</span><span>Antigravity<br>Cursor</span></div></div>'''
for i,w in enumerate(works):
 if w[0] in STORIES: (R/"works"/f"{w[0]}-story.html").write_text(page(w[1]+" ― この仕事の話",story_html(w[0],w,i),"../",story=(w[0]+".html",w[0]+"-story.html",w[1],"story")))
stories="".join(f'<p class="more">{ref("works/"+w[0]+"-story.html","図 "+str(i+1)+"　"+w[1]+" ― この仕事の話")}</p>' for i,w in enumerate(works) if w[0] in STORIES)
about+=f'<h2 class="sec">仕 事 の 話</h2><p>実績ごとに、課題がどう決まっていったかを会話の形で読めます。</p>{stories}'
about+='<h2 class="sec">ご 相 談</h2><p>プロダクトのUX/UIデザイン、情報設計、体験の改善について。</p>'+f'<p class="more">{ref("mailto:tea.815.room@gmail.com","プロダクトデザインのご相談")}</p>'
(R/"about.html").write_text(page("About",about,current="about"))
print("pages",2+len(works)+len(STORIES))
