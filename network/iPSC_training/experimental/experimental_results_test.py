#Created by Mao-Tsuen Jeng
#Colleen Clancy Lab @ UC davis
import tensorflow as tf
import numpy as np
import tensorflow.keras as keras
from matplotlib import pyplot as plt
import pickle
import os
import glob

#import csv
from tensorflow.keras.models import Sequential, Model
#from keras.layers.core import Dense, Dropout, Activation
from tensorflow.keras.layers import Dense, Dropout, Activation, LSTM
from tensorflow.keras.optimizers import SGD, Adagrad
from tensorflow.keras import layers
from tensorflow.keras.optimizers import RMSprop
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.utils import plot_model

from tensorflow.python.client import device_lib
print(device_lib.list_local_devices())

x = np.zeros((1,7625))

filename = 'current.txt'
raw_data = open( filename, 'rt' )
data1 = np.loadtxt( raw_data, delimiter='\t')
raw_data.close()
x[0,:] = data1

tf.keras.backend.set_floatx('float64')


model = keras.models.load_model("../test21/best_model.keras")

x2 = tf.cast(x, tf.float64)

y2p = model.predict(x2)

p0 = np.array([1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.000000000000000000e+00,
        1.434041794455972463e-01,
        2.723476356545244115e-01,
        3.271975410311696475e+00,
        3.871571826270971961e+00,
        5.137390188717335882e+00,
        6.323970287412554114e+01,
        1.578743827454066884e-01,
        3.173275758356444189e-03,
        5.203559519559442847e+00,
        2.916504940498480802e-02,
        -2.280698618915462994e+00,
        9.627041548960052139e-03,
        -2.878146417824760661e+01,
        2.246911436658732342e+01,
        1.669211893572830974e+01,
        5.000000000000000000e+01,
        0.000000000000000000e+00,
        1.229825289932779710e-02,
        1.929996044580903217e-03,
        5.246547777628576296e+04,
        1.357641088031668331e-01,
        -1.860716979708650953e+01,
        3.859173189642331640e-06,
        1.178333300000000000e-01,
        5.536141800000000252e-02,
        1.168420200000000087e+01,
        3.989181100000000146e+00,
        -1.104713899999999960e+01,
        3.442309399999999870e-04,
        -1.763447199999999881e+01,
        1.867605399999999918e+02,
        8.180933899999999426e+00,
        6.967584199999999894e-01,
        1.122445800000000027e+01,
        3.350411973832357893e-01,
        2.063727478987158648e+01,
        6.727902385906842753e+00,
        7.303872890533422146e-02,
        -5.701408022180581625e+00,
        5.786902836147011456e-04,
        -3.888713406906146730e+01,
        1.722180606871884493e+03,
        5.492955809721029148e+00,
        1.127303006478910463e+00,
        9.540963103997866313e+01,
        1.849999999999999978e-01,
        2.384727256929427597e+01,
        1.145127946558245497e+02,
        1.488359243167597690e+01,
        1.275830748085888524e-03,
        -4.119459272030713493e+00,
        1.411164925717321933e-03,
        -1.436237685563893329e+01,
        9.310177375505802047e+03,
        7.234861084946347276e+00,
        3.015066012889611093e-04,
        -9.231271996696359849e+01,
        3.484158255508565394e-02,
        8.066501171965023698e-02,
        2.780383729278422811e-01,
        5.033437411970097947e-02,
        6.354720291352763103e-07,
        -1.111060995127713902e+01,
        2.051129688094682933e+04,
        1.013985852064328697e+01,
        2.598787613476374858e+01,
        0.000000000000000000e+00,
        0.000000000000000000e+00,
        0.000000000000000000e+00,
        1.754999999999999833e-04,
        1.105000000000000025e-04,
        1.250000000000000000e+01,
        6.437516799999999348e+05,
        1.849500000000000099e+01,
        2.143499999999999850e-01,
        5.571000000000000431e-04,
        2.625000000000000111e-01,
        5.000000000000000104e-04 ])

p0[22] = p0[22] * 1.5
p0[33] = p0[33] * 1.5
p0[50] = p0[50] * 2.5

p02 = np.copy( p0 )
idp = 0;
yp = np.array( y2p[0,] )

for id in range(16, 31):
    p02[ id ] = p02[ id ] * yp[ idp ]
    idp += 1

for id in range(33, 39):
    p02[ id ] = p02[ id ] * yp[ idp ]
    idp += 1

for id in range(50, 61):
    p02[ id ] = p02[ id ] * yp[ idp ]
    idp += 1

for id in range(62, 82):
    p02[ id ] = p02[ id ] * yp[ idp ]
    idp += 1
#modify output parameter file name here
filename = f'Predicted parameters_cell6.txt'
np.savetxt( filename, p02 )


