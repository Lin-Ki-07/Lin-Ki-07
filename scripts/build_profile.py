from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse
import shutil

parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1])
root = parser.parse_args().output
assets = root / 'assets'
assets.mkdir(exist_ok=True)
font_path = 'C:/Windows/Fonts/consola.ttf'
def font(size): return ImageFont.truetype(font_path, size)
BG = '#101010'
FG = '#f2f2ed'
GRAY = '#999995'

def robot(draw, x, y, s, blink=False):
    def box(a,b,c,d,color=FG):
        draw.rectangle((x+a*s,y+b*s,x+c*s-1,y+d*s-1),fill=color)
    box(10,0,12,2); box(10,2,11,4)
    box(3,4,19,5); box(2,5,20,14); box(3,14,19,15)
    box(0,7,2,12); box(20,7,22,12)
    box(4,6,18,13,BG)
    if blink:
        box(6,9,9,10); box(13,9,16,10)
    else:
        box(6,8,9,11); box(13,8,16,11)
    box(9,12,13,13)
    box(9,15,13,17); box(5,17,17,24)
    box(7,18,15,22,BG); box(9,19,11,21)
    box(2,17,4,23); box(18,17,20,23)
    box(5,25,9,28); box(13,25,17,28)

glyphs = {
'L':['10000','10000','10000','10000','10000','10000','11111'],
'I':['111','010','010','010','010','010','111'],
'N':['10001','11001','11001','10101','10011','10011','10001'],
'K':['10001','10010','10100','11000','10100','10010','10001'],
'0':['01110','10001','10011','10101','11001','10001','01110'],
'7':['11111','00001','00010','00100','00100','00100','00100'],
'-':['000','000','000','111','000','000','000']}
def pixel_text(draw,text,x,y,s):
    for c in text:
        rows = glyphs[c]
        for yy,row in enumerate(rows):
            for xx,bit in enumerate(row):
                if bit == '1': draw.rectangle((x+xx*s,y+yy*s,x+(xx+1)*s-2,y+(yy+1)*s-2),fill=FG)
        x += (len(rows[0])+1)*s

frames=[]
for i in range(12):
    im=Image.new('RGB',(1280,440),BG); d=ImageDraw.Draw(im)
    d.rectangle((1,1,1278,438),outline='#444442',width=2)
    d.line((32,62,1248,62),fill='#444442',width=1)
    d.text((36,24),'LK / PERSONAL LAB',font=font(19),fill=FG)
    d.text((1035,24),'SYSTEM / 001',font=font(18),fill=GRAY)
    for xx in range(850,1230,24):
        for yy in range(90,360,24): d.rectangle((xx,yy,xx+1,yy+1),fill='#3b3b39')
    pixel_text(d,'LIN-KI-07',42,118,12)
    d.text((42,232),'IDEAS INTO WORKING THINGS.',font=font(25),fill=FG)
    d.text((42,277),'AI AGENTS  /  DEV TOOLS  /  ...',font=font(19),fill=GRAY)
    d.text((42,342),'> building, learning, iterating',font=font(18),fill=FG)
    if i<7: d.rectangle((399,345,408,362),fill=FG)
    robot(d,969,109,7,blink=i==9)
    d.text((966,323),'HELLO, HUMAN.',font=font(18),fill=FG)
    d.line((32,389,1248,389),fill='#444442')
    d.text((36,408),'01001100 01001011',font=font(13),fill=GRAY)
    d.text((1054,408),'LIN-KI-07 / LAB',font=font(13),fill=GRAY)
    frames.append(im)
frames[0].save(assets/'header.png')
frames[0].save(assets/'header.gif',save_all=True,append_images=frames[1:],duration=220,loop=0,optimize=True,disposal=2)
avatar=Image.new('RGB',(512,512),BG)
robot(ImageDraw.Draw(avatar),124,88,12)
avatar.save(assets/'robot-avatar.png')

readme='''<p align="center">
  <img src="assets/header.gif" width="100%" alt="Lin-Ki-07 — 黑白像素机器人个人实验室。探索 AI Agent、开发工具与网页作品。" />
</p>

<h1 align="center">Hey, I'm LK.</h1>

<p align="center">
  把想法做成可以使用的作品。<br />
  探索 AI Agent、AI 协作开发，以及有趣的个人网页。
</p>

<p align="center">
  <code>AI AGENTS</code> &nbsp; / &nbsp; <code>DEV TOOLS</code> &nbsp; / &nbsp; <code>WEB EXPERIMENTS</code>
</p>

---

### `01 / SELECTED PROJECTS`

#### [↗ Travel Agent Lab](https://github.com/Lin-Ki-07/travel-agent-lab)

本地运行的 AI 旅行规划 Agent。结合地点、天气与网页资料生成行程，支持地图展示、对话调整与手机离线查看。

`Python` · `AI Agent` · `Travel Planning`

#### [↗ Project Management Skills](https://github.com/Lin-Ki-07/project-management-skills)

面向个人开发者与 AI 协作的中文 Skills 库，覆盖需求梳理、项目规划、小步开发与验收交接。

`Skills` · `AI Collaboration` · `Developer Workflow`

#### [↗ Personal Board Template](https://github.com/Lin-Ki-07/personal-board-template)

一面可以逛的软木板：用于展示作品、随笔与留言的双语个人网站模板。

`Personal Website` · `Template` · `Bilingual`

---

### `02 / CURRENT FOCUS`

- 探索 AI Agent 在真实场景中的应用。
- 整理可以复用的 AI 协作开发方法。
- 打磨个人网站的视觉与交互体验。

```text
> small steps. working things.
> _
```
'''
(root/'README.md').write_text(readme,encoding='utf-8')
(root/'DESIGN.md').write_text('''# 主页维护说明

- README.md：GitHub 个人主页内容；项目名称和链接可以直接编辑。
- assets/header.gif：黑白像素机器人横幅，包含眨眼和光标闪烁。
- assets/header.png：同一横幅的静态版本；不需要动画时替换 README 图片路径即可。
- assets/robot-avatar.png：512 × 512 头像备选，可在 GitHub Settings → Public profile 上传。
- scripts/build_profile.py：素材及初始文案生成脚本，需要 Python 和 Pillow；重新运行会覆盖 README.md，请先保存手工修改。

横幅使用本仓库素材，无第三方图片 API、访问计数器或定时任务。正文沿用 GitHub 默认主题，兼容深色与浅色模式。原生置顶仓库和账号头像需在 GitHub 页面中单独设置；本仓库不会自动修改它们。
''',encoding='utf-8')
scripts = root / 'scripts'
scripts.mkdir(exist_ok=True)
destination = scripts / 'build_profile.py'
if Path(__file__).resolve() != destination.resolve():
    shutil.copyfile(__file__, destination)
print('Created README, design notes, animated/static banners and robot avatar.')
