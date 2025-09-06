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
from tensorflow.keras.layers import Dense, Dropout, Activation, LSTM, SimpleRNN
from tensorflow.keras.optimizers import SGD, Adagrad
from tensorflow.keras import layers
from tensorflow.keras.optimizers import RMSprop
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.utils import plot_model

from tensorflow.python.client import device_lib
print(device_lib.list_local_devices())

#from tensorflow.keras import backend as K
#K.tensorflow_backend._get_available_gpus()



idxs = np.arange(0, 7625, 1 )



l1 = np.size(idxs)

lt = l1
# This determines the number of inputs
#x = np.zeros((n, lt))
x1= np.zeros((1, lt))
# This determines the number of outputs
sy = 52
#y = np.zeros((n, sy))
y1 = np.zeros((1, sy))

foldername = '../valid'
filename = foldername + '/itotal_cell1'  + '.txt'
raw_data = open( filename, 'rt' )
data = np.loadtxt( raw_data, delimiter='\t')
raw_data.close()
id1 = 0
x1[id1, 0:l1] = data[idxs]



filename3 = foldername + '/parameters_cell1' + '.txt'
raw_data = open( filename3, 'rt' )
data3 = np.loadtxt( raw_data, delimiter='\t')
raw_data.close()
y1[id1,:] = data3[:]



x = np.load('../itotal_all.npy')
y = np.load('../parameters_all.npy')
n = x.shape[0]



n1 = 0
id2 = 0


tf.keras.backend.set_floatx('float64')

nk = 1024 # sy * 16

model = Sequential()
model.add(Dense(nk, input_shape=(lt, ), activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(nk, activation='tanh', dtype=tf.float64))
model.add(Dense(sy, activation='linear', dtype=tf.float64))


batch_size = np.round(n*0.01) #10000
n1= np.round(n*0.1).astype(int) #100000
input_size = n - 3 * n1


x_tr = tf.cast(x[0:n-n1*3,], tf.float64)


y_tr = tf.cast(y[0:n-n1*3,], tf.float64)


x_val = tf.cast(x[n-3*n1:n-2*n1,], tf.float64)

y_val = tf.cast(y[n-3*n1:n-2*n1,], tf.float64)

x_test = tf.cast(x[n-2*n1:n,], tf.float64)

y_test = tf.cast(y[n-2*n1:n,], tf.float64)


train_dataset = tf.data.Dataset.from_tensor_slices((x_tr, y_tr))
train_dataset = train_dataset.shuffle(input_size)
train_dataset = train_dataset.batch(batch_size).cache()
train_dataset = train_dataset.prefetch(tf.data.experimental.AUTOTUNE)


model_wrapper = model

initial_learning_rate = 0.0001
lr_schedule = keras.optimizers.schedules.ExponentialDecay(
                                                          initial_learning_rate,
                                                          decay_steps=100,
                                                          decay_rate=0.99,
                                                          staircase=True)

model_wrapper.compile(
                      optimizer=tf.keras.optimizers.Adam(learning_rate=lr_schedule , clipnorm=0.1 ),
                      loss=keras.losses.MeanSquaredError(),
                      
                      metrics=['accuracy'])

early_stopping = EarlyStopping(patience=1000, monitor='val_loss' )

mycallbacks = [
               early_stopping, #EarlyStopping(patience=10, monitor="loss" ),
               tf.keras.callbacks.ModelCheckpoint(
                                                  # Path where to save the model
                                                  # The two parameters below mean that we will overwrite
                                                  # the current checkpoint if and only if
                                                  # the `val_loss` score has improved.
                                                  # The saved model name will include the current epoch.
                                                  filepath="model_{epoch:04d}.keras",
                                                  save_best_only= False, #True,  # Only save a model if `val_loss` has improved.
                                                  monitor="val_loss",
                                                  verbose=1
                                                  )
               ]



history=model_wrapper.fit(train_dataset, epochs=1000, validation_data=(x_val,y_val), callbacks=mycallbacks)
model_wrapper.save("./last_model.keras")

filename = f"trainHistoryDict"

with open(filename, 'wb') as file_pi:
    pickle.dump(history.history, file_pi)



model_list = glob.glob('model*.keras')
model_list.sort()
modellength = model_list.__len__()
loss_test = np.zeros(modellength)

for id, mymodel in enumerate(model_list):
    model_wrapper = keras.models.load_model(mymodel)
    
    print("Evaluate on test data using ", mymodel )
    results = model_wrapper.evaluate(x_test, y_test, batch_size=n1)
    print("test loss, test acc:", results)
    loss_test[id] = results[0]


id = np.where(loss_test == loss_test.min())[0][0]
model_wrapper = keras.models.load_model(model_list[id])
model_wrapper.save("./best_model.keras")

y2 = model_wrapper.predict(x_test)
y2d = y2 - y_test
sy2d = np.sum(np.absolute(y2d),0)
#mdy = np.mean(np.absolute(y2d),1)

dy = np.absolute(np.array( y2d ) )
two_std = np.std(dy,0) * 2
mdy = np.mean(dy,1)
my2 = np.mean(y2,1)
sdy = np.sum(dy,0)
n = y2.shape[0]

import plotly.express as px
fig = px.box(dy)
#fig.show()
fig.write_html('error.htm')
np.savetxt('parameters_abs_errors.txt', dy )


np.savetxt('test_errors.txt', mdy )
counts, bins = np.histogram(mdy, bins = 100 )
np.savetxt('test_errors_counts.txt', counts)
np.savetxt('test_errors_bins.txt', bins )


fig0, ax0 = plt.subplots()
counts, bins = np.histogram(mdy, bins = 100)
ax0.stairs(counts, bins)
ax0.set_title('Distribution of fitting')
ax0.set_xlabel('average absolute error')
ax0.set_ylabel('amount of samples')
fig0.savefig('ErrorDistribution')
np.savetxt( 'hist_test_error.txt', counts )

fig1, ax1 = plt.subplots()
ax1.stairs(sy2d/n1/2)
ax1.set_title('average absolute test error in each parameter ')
ax1.set_xlabel('parameter #')
ax1.set_ylabel('average absolute error')
fig1.savefig('Errors.png')
np.savetxt('Parameters_mean_errors.txt', sy2d/n1/2 )

x3 = x1 - x1
y3 = model_wrapper.predict(x3)
print("\nPredict Original")
print(y3)
np.savetxt('Predict_Original.txt', y3 )

xn = np.arange(loss_test.size)+1
fig2, ax2 = plt.subplots()
ax2.plot(xn[2:], loss_test[2:])
ax2.plot(xn[2:], history.history['loss'][2:])
ax2.set_title('model loss')
ax2.set_ylabel('loss')
ax2.set_xlabel('epoch')
ax2.legend(['test_loss', 'loss' ], loc='upper left')

fig2.savefig('performance.png')
ett = np.array([xn, loss_test, history.history['loss']]).transpose()
np.savetxt( 'error_test_train.txt', ett )
