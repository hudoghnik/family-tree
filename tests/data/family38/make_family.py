#!/usr/bin/env python3
"""Генерирует вымышленное семейство (38 человек) в GEDCOM 5.5.1 UTF-8 + фото-заглушки 600x800."""
import os, random, colorsys
from PIL import Image, ImageDraw, ImageFont
random.seed(42)
OUT = os.path.dirname(os.path.abspath(__file__))
PH = os.path.join(OUT, "photos"); os.makedirs(PH, exist_ok=True)
KB = "Кондратьев-Белозерский"; KBf = "Кондратьева-Белозерская"
SM = "Святополк-Мирский"; SMf = "Святополк-Мирская"
# id: (имя, отчество, фамилия, пол, рожд, смерть, место, девичья фамилия или None)
P = {
 1:("Аристарх","Феоктистович",KB,"M","12 MAR 1898","4 NOV 1972","Тверь",None),
 2:("Евпраксия","Никодимовна",KBf,"F","2 FEB 1901","19 JAN 1985","Кашин","Преображенская"),
 3:("Ипполит","Варфоломеевич","Вознесенский","M","30 AUG 1895","11 MAY 1966","Ярославль",None),
 4:("Агриппина","Мефодиевна","Вознесенская","F","7 DEC 1899","3 OCT 1979","Углич","Красносельская"),
 5:("Всеволод","Аристархович",KB,"M","14 APR 1925","22 JUN 1998","Тверь",None),
 6:("Ангелина","Аристарховна",SMf,"F","9 SEP 1928","15 FEB 2010","Тверь",KBf),
 7:("Мстислав","Аристархович",KB,"M","21 JAN 1931","8 AUG 2005","Тверь",None),
 8:("Серафима","Ипполитовна",KBf,"F","5 JUN 1927","27 MAR 2012","Ярославль","Вознесенская"),
 9:("Евграф","Ипполитович","Вознесенский","M","17 NOV 1930","2 JAN 2001","Ярославль",None),
 10:("Вячеслав","Онуфриевич",SM,"M","3 MAR 1926","30 DEC 1994","Новгород",None),
 11:("Людмила","Порфирьевна",KBf,"F","19 JUL 1933","6 MAY 1962","Ржев","Звенигородская"),
 12:("Анастасия","Елисеевна",KBf,"F","28 OCT 1940","","Торжок","Троекурова"),
 13:("Евдокия","Ферапонтовна","Вознесенская","F","1 APR 1932","9 SEP 2008","Рыбинск","Ростопчина"),
 14:("Ярослав","Всеволодович",KB,"M","25 DEC 1950","","Тверь",None),
 15:("Ксения","Всеволодовна","Ржевская-Оболенская","F","13 MAY 1953","","Тверь",KBf),
 16:("Константин","Вячеславович",SM,"M","8 FEB 1955","","Новгород",None),
 17:("Изабелла","Вячеславовна",SMf,"F","22 AUG 1958","","Новгород",None),
 18:("Ростислав","Мстиславович",KB,"M","4 JAN 1956","10 OCT 2019","Тверь",None),
 19:("Варвара","Мстиславовна",KBf,"F","16 JUN 1959","","Тверь",None),
 20:("Святослав","Мстиславович",KB,"M","11 NOV 1966","","Торжок",None),
 21:("Мирослава","Мстиславовна",KBf,"F","29 MAR 1969","","Торжок",None),
 22:("Феофан","Евграфович","Вознесенский","M","7 JUL 1958","","Рыбинск",None),
 23:("Ольга","Феликсовна",KBf,"F","18 SEP 1953","","Москва","Голенищева-Кутузова"),
 24:("Георгий","Аполлинариевич","Ржевский-Оболенский","M","2 MAY 1950","","Санкт-Петербург",None),
 25:("Елизавета","Тимофеевна",SMf,"F","14 OCT 1957","","Псков","Шереметева"),
 26:("Валентина","Ильинична",KBf,"F","6 DEC 1968","","Калинин","Нарышкина"),
 27:("Пелагея","Савельевна","Вознесенская","F","20 JAN 1960","","Кострома","Долгорукова"),
 28:("Станислав","Ярославович",KB,"M","3 FEB 1978","","Калинин",None),
 29:("Александра","Ярославовна",KBf,"F","12 AUG 1982","","Калинин",None),
 30:("Тимофей","Ярославович",KB,"M","27 APR 1985","","Вологда",None),
 31:("Василиса","Георгиевна","Шуйская-Ростовская","F","9 NOV 1980","","Ленинград","Ржевская-Оболенская"),
 32:("Платон","Константинович",SM,"M","15 MAR 1984","","Новгород",None),
 33:("Лев","Святославович",KB,"M","1 JUL 1995","","Тверь",None),
 34:("Аглая","Феофановна","Вознесенская","F","24 FEB 1987","","Рыбинск",None),
 35:("Маргарита","Эдуардовна",KBf,"F","30 JUN 1981","","Москва","Трубецкая"),
 36:("Матвей","Станиславович",KB,"M","19 SEP 2008","","Тверь",None),
 37:("Злата","Станиславовна",KBf,"F","5 DEC 2012","","Тверь",None),
 38:("Арсений","Всеволодович","Шуйский-Ростовский","M","11 JAN 1978","","Владимир",None),
}
# fam: (муж, жена, дата брака, развод/примечание, [дети])
F = {
 1:(1,2,"1923",[5,6,7]),
 2:(3,4,"1924",[8,9]),
 3:(5,8,"1949",[14,15]),
 4:(10,6,"1953",[16,17]),
 5:(7,11,"1955",[18,19]),   # первый брак Мстислава (жена умерла 1962)
 6:(7,12,"1964",[20,21]),   # второй брак
 7:(9,13,"1956",[22]),
 8:(14,23,"1976",[28,29,30]),  # 30 — приёмный
 9:(24,15,"1979",[31]),
 10:(16,25,"1982",[32]),
 11:(20,26,"1993",[33]),
 12:(22,27,"1985",[34]),
 13:(28,35,"2006",[36,37]),
 14:(38,31,"2005",[]),
}
ADOPTED = {30: 8}

font_big = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def photo(i, given, surname, sex):
    h = random.random()
    r,g,b = colorsys.hls_to_rgb(h, 0.55, 0.45)
    bg = (int(r*255),int(g*255),int(b*255))
    im = Image.new("RGB",(600,800),bg); d = ImageDraw.Draw(im)
    # градиент
    for y in range(800):
        k = y/800*0.35
        d.line([(0,y),(600,y)], fill=tuple(int(c*(1-k)) for c in bg))
    sil = (40,40,50)
    d.ellipse([200,140,400,370], fill=sil)               # голова
    d.ellipse([90,390,510,900], fill=sil)                 # плечи
    if sex=="F":
        d.ellipse([170,120,430,300], fill=sil); d.rectangle([175,220,425,480], fill=sil)
        d.ellipse([200,140,400,370], fill=sil)
    ini = given[0]+surname[0]
    f = ImageFont.truetype(font_big, 150)
    w = d.textlength(ini, font=f)
    d.text(((600-w)/2, 560), ini, font=f, fill=(255,255,255))
    f2 = ImageFont.truetype(font_big, 34)
    t = f"I{i:02d}"; d.text((20,20), t, font=f2, fill=(255,255,255))
    path = os.path.join(PH, f"I{i:02d}.jpg"); im.save(path, quality=90, dpi=(300,300))
    return f"photos/I{i:02d}.jpg"

L = ["0 HEAD","1 SOUR GENEALOGY_TEST","2 NAME make_family.py","2 VERS 1.0","1 DEST ANY",
     "1 DATE 18 OCT 2026","1 SUBM @SUB1@","1 GEDC","2 VERS 5.5.1","2 FORM LINEAGE-LINKED","1 CHAR UTF-8","1 LANG Russian",
     "0 @SUB1@ SUBM","1 NAME Тест"]
famc = {}; fams = {}
for f,(h,w,_,ch) in F.items():
    fams.setdefault(h,[]).append(f); fams.setdefault(w,[]).append(f)
    for c in ch: famc[c]=f
objs = []
for i,(g,pat,sur,sex,b,dd,pl,maiden) in P.items():
    L.append(f"0 @I{i}@ INDI")
    L += [f"1 NAME {g} {pat} /{sur}/", f"2 GIVN {g} {pat}", f"2 SURN {sur}"]
    if maiden and maiden!=sur:
        L += [f"1 NAME {g} {pat} /{maiden}/", "2 TYPE maiden", f"2 GIVN {g} {pat}", f"2 SURN {maiden}"]
    L.append(f"1 SEX {sex}")
    L += ["1 BIRT", f"2 DATE {b}", f"2 PLAC {pl}"]
    if dd: L += ["1 DEAT", f"2 DATE {dd}"]
    if i in ADOPTED:
        L += ["1 ADOP","2 DATE 1986",f"2 FAMC @F{ADOPTED[i]}@","3 ADOP BOTH"]
    if i in famc:
        L.append(f"1 FAMC @F{famc[i]}@")
        if i in ADOPTED: L.append("2 PEDI adopted")
        else: L.append("2 PEDI birth")
    for f in fams.get(i,[]): L.append(f"1 FAMS @F{f}@")
    rel = photo(i,g,sur,sex)
    L.append(f"1 OBJE @M{i}@")
    objs += [f"0 @M{i}@ OBJE", f"1 FILE {rel}", "2 FORM jpg", f"3 TYPE photo", f"2 TITL Фото {g} {sur}"]
for f,(h,w,dm,ch) in F.items():
    L += [f"0 @F{f}@ FAM", f"1 HUSB @I{h}@", f"1 WIFE @I{w}@", "1 MARR", f"2 DATE {dm}"]
    for c in ch: L.append(f"1 CHIL @I{c}@")
L += objs + ["0 TRLR"]
open(os.path.join(OUT,"family.ged"),"w",encoding="utf-8").write("\n".join(L)+"\n")
# Вариант с абсолютными путями (Linux) и с Windows-путями для Wine
open(os.path.join(OUT,"family_abs.ged"),"w",encoding="utf-8").write(
    "\n".join(x.replace("1 FILE photos/", f"1 FILE {PH}/") for x in L)+"\n")
print("persons", len(P), "families", len(F))
