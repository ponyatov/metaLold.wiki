MET = '~/metaL/wiki'
OUR = '~/Ouroboros/wiki'

import os,sys,re

def sync(cmd):
	print cmd, ; print os.system(cmd)

for i in re.findall(r'[a-zA-Z0-9\.\-]+', open(sys.argv[1]).read()):
	A = '%s/%s' % (MET,i)
	B = '%s/%s' % (OUR,i)
	sync('rsync -u %s %s' % (A,B))
	sync('rsync -u %s %s' % (B,A))

