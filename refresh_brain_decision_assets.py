"""Rebuild only Brain/CS decision boards from 2026-12-24 synthetic captures.
No access to the live app. Requires Pillow (and a Japanese-capable system font).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).parent
A=R/'assets'; D=A/'design-decisions'
BG='#f9f8f6'
fontpath='/System/Library/Fonts/Supplemental/Arial Unicode.ttf'
def font(n): return ImageFont.truetype(fontpath,n)
def load(name): return Image.open(A/name).convert('RGB')
def save(im,name): im.save(D/name,format='WEBP',quality=92,method=6)
def badge(draw,xy):
 x,y=xy; draw.rounded_rectangle((x,y,x+196,y+21),radius=4,fill='#17352e')
 draw.text((x+6,y+3),'DEMO / 合成データ · 2026.12.24',font=font(11),fill='white')
def board(name,source,color,boxes):
 im=load(source); im.thumbnail((843,548),Image.Resampling.LANCZOS)
 can=Image.new('RGB',(865,605),BG); dr=ImageDraw.Draw(can)
 dr.text((12,8),'主画面・画面構成',font=font(14),fill='#585752')
 x=(865-im.width)//2; y=36+(548-im.height)//2
 can.paste(im,(x,y)); dr.rectangle((x-1,y-1,x+im.width,y+im.height),outline='#d8d8d3')
 original=load(source); sx=im.width/original.width; sy=im.height/original.height
 for n,(a,b,c,d) in enumerate(boxes,1):
  a,b,c,d=(x+round(a*sx),y+round(b*sy),x+round(c*sx),y+round(d*sy))
  dr.rounded_rectangle((a,b,c,d),radius=2,outline=color,width=3)
  dr.ellipse((a-8,b-10,a+12,b+10),fill=color)
  dr.text((a+2,b-2),str(n),font=font(12),fill='white',anchor='mm')
 badge(dr,(657,8))
 save(can,name)
def detail(name,source,box,size):
 im=load(source).crop(box); w,h=size
 can=Image.new('RGB',size,BG); dr=ImageDraw.Draw(can); badge(dr,(8,5))
 im.thumbnail((w-12,h-36),Image.Resampling.LANCZOS)
 can.paste(im,((w-im.width)//2,31+(h-36-im.height)//2))
 save(can,name)
board('brain-main.webp','03-brain-conversation-history.png','#4e765b',[(249,285,555,1199)])
board('cs-main.webp','04-brain-email-cs.png','#385c86',[(249,375,552,1286),(552,375,1567,1286)])
detail('brain-detail-1.webp','03-brain-conversation-history.png',(248,286,553,973),(408,650))
detail('brain-detail-2.webp','01-brain-dashboard.png',(286,404,1533,1224),(900,605))
detail('brain-detail-3.webp','06-brain-knowledge.png',(247,282,1568,1105),(900,637))
detail('cs-detail-1.webp','04-brain-email-cs.png',(248,374,553,1017),(447,650))
detail('cs-detail-2.webp','04-brain-email-cs.png',(553,373,1568,1290),(900,780))
detail('cs-detail-3.webp','design-decisions/cs-analytics-source-20261224.png',(250,285,1568,1032),(900,550))
