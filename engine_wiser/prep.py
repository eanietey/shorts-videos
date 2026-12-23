from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
import glob,os
def mk(src,w,fam,it=False):
    f=TTFont(src); f=instancer.instantiateVariableFont(f,{'wght':w})
    for n in f['name'].names:
        if n.nameID in(1,16): n.string=fam
        if n.nameID in(2,17): n.string='Italic' if it else 'Regular'
        if n.nameID in(4,): n.string=fam
        if n.nameID==6: n.string=fam.replace(' ','')
    f['OS/2'].usWeightClass=400; f['OS/2'].fsSelection=(1 if it else 64); f['head'].macStyle=2 if it else 0
    os.makedirs('/root/.fonts',exist_ok=True); f.save('/root/.fonts/'+fam.replace(' ','')+('I' if it else '')+'.ttf')
g=sorted(glob.glob('f/*')); print(g)
mk([x for x in g if 'EBGaramond' in x][0],600,'Wise Serif')
mk([x for x in g if 'Italic' in x][0],600,'Wise Ital',False)
mk([x for x in g if 'CormorantGaramond%' in x or 'CormorantGaramond-VF' in x][0],700,'Wise Cor')
