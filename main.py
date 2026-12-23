import os,re
os.chdir('/input');f,=os.listdir()
print(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read()))),file=open('/output/'+f[:-2]+'out','w'))
