from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
titles=['AI自動化で作ったもの全部','CSVレポート自動生成','定型メール一括生成']
for i,t in enumerate(titles,1):
    im=Image.new('RGB',(1280,720),(58,50,44)); d=ImageDraw.Draw(im)
    d.text((70,300),t,font=ImageFont.truetype(F,54),fill=(245,240,232))
    d.line([(70,390),(1210,390)],fill=(201,168,106),width=2)
    im.save(f'thumbnail-{i}.jpg',quality=92)
print('thumbnails done')
