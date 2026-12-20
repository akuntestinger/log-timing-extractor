import os,re
f,=os.listdir(p:='/input/');open(f'/output/{f[:-2]}out','w').write(str(sum(map(int,re.findall('took=([0-9]{1,30})ms',open(p+f).read())))))
