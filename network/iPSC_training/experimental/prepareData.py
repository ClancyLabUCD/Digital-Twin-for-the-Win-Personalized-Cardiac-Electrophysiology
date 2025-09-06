#Created by Mao-Tsuen Jeng
#Colleen Clancy Lab @ UC davis
import numpy as np
from matplotlib import pyplot as plt



filename = 'time.txt'
raw_data = open( filename, 'rt' )
data = np.loadtxt( raw_data, delimiter='\t')
raw_data.close()
t10 = np.round( np.array(data)*10 )

t1 = np.arange(0,65000)
idxs = np.isin( t1, t10 )

#modify input total current file name here
filename = 'fig7A_cell6_itot' + '.txt'
raw_data = open( filename, 'rt' )
data = np.loadtxt( raw_data, delimiter='\t')
raw_data.close()

xf = data[idxs]

filename = f'current.txt'
np.savetxt( filename, xf )

plt.plot(t10, xf)
plt.savefig('fig1.pdf')
