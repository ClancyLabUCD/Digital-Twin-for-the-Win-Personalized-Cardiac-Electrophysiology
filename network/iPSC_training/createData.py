#Created by Mao-Tsuen Jeng
#Colleen Clancy Lab @ UC davis
import os
import multiprocessing as mp
import numpy as np
import ctypes
from matplotlib import pyplot as plt

    
def ToCppFunction( prc, tpc, vpc, timesc, Itotalc):
    _cell = ctypes.CDLL('./pycppipsc')
    _cell.our_function.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double)]
    stp = 22
    svp = 23
    arrtp_type = ctypes.c_double * stp
    arrvp_type = ctypes.c_double * svp
    arrp0r_type = ctypes.c_double * 52
    arrtimes_type = ctypes.c_double * 7625  # equiv. to C double[] type
    arrtp = arrtp_type( *tpc )
    arrvp = arrvp_type( *vpc )
    arrp0r = arrp0r_type( *prc )
    arrtimes = arrtimes_type( *timesc )
    arrItotal = arrtimes_type( *Itotalc )
    print("begin our function")
    _cell.our_function( arrp0r, arrtp, arrvp, arrtimes, arrItotal )  # pointer to array passed to function and modified
    print("end our function")
    return np.array( arrtimes ), np.array(arrItotal)

def init(p0r1, tp1, vp1, time1, Itotal1):
    global p0r, tp, vp, times, Itotal
    p0r = p0r1
    tp = tp1
    vp = vp1
    times = time1
    Itotal = Itotal1

def worker(i):
    print( i, os.getpid() )
    id2a = 52 * i
    id2b = 52 * (i+1)
    id5a = 7625 * i
    id5b = 7625 * (i+1)

    times[id5a:id5b], Itotal[id5a:id5b] = ToCppFunction( p0r[id2a:id2b], tp, vp, times[id5a:id5b], Itotal[id5a:id5b])

def f1( tp0, vp0 ):
    tp1 = np.array(np.append([0], tp0[0:(stp-1)]))
    tpd = tp0 - tp1
    vp1 = np.array(np.append([0], vp0[0:(svp-1)]))
    vpd = vp0 - vp1
    
    N = 1100000 #modify needed for training data size
    sp0r = 52
    stime = 7625

    p0r1 = np.ones(sp0r)
    time1 = np.zeros(stime)
    Itotal1 = np.zeros(stime)

    p0r = np.random.uniform( 0.6, 1.4, N * sp0r )
    times = mp.Array('d', N * stime * [0] )
    Itotal = mp.Array('d', N * stime * [0] )

        
    tp = tp0 + tpd * np.random.uniform(-0.1,0.1,stp)
    vp = vp0 + vpd * np.random.uniform(-0.1,0.1,svp)
        
    time1, Itotal1 = ToCppFunction( p0r1, tp, vp, time1, Itotal1)

    os.chdir('valid')
    print( os.getcwd() )
    
    fid = 0
    file1 = open( f'parameters_cell{fid+1}.txt', "w" )
    np.savetxt( file1, p0r1 )
    file1.close()
        
    file2 = open( f'itotal_cell{fid+1}.txt', "w" )
    np.savetxt( file2 , Itotal1 )
    file2.close()
        
    file3 = open( f'time_cell{fid+1}.txt', "w" )
    np.savetxt(file3, time1 )
    file3.close()
    
    os.chdir('..')
    print( os.getcwd() )
        
    p = mp.Pool(initializer=init, initargs=(p0r, tp, vp, times, Itotal))

    p.map(worker, range(N))
    
    p0rM = np.array(p0r).reshape(N, sp0r)
   
    ItotalM = np.array(Itotal).reshape(N, stime)


    idsnan = np.isnan( ItotalM[:,-1] )
    idskeep = ( idsnan==False )
    ItotalMk = ItotalM[ idskeep, :]
    p0rMk = p0rM[ idskeep, : ]

    np.save('itotal_all.npy', ItotalMk)
    np.save('parameters_all.npy', p0rMk)


if __name__ == "__main__":

    tp0 = np.array([  50.,  150.,  350.,  850.,  1050.,  1550., 1750., 2000., 2200., 2600., 3100., 3600., 4000., 5000., 5600., 6000., 7000., 7500., 8000., 8500., 9000., 9200])
       
    vp0 = np.array([ -100., -120.,  -55., -80., -40, -80.,  30., -80., 60., 0., -40.,  -100., -50., 50., -40., 40., -35.,  -125., -80., 40., -20., -80., 0])
    
    global stp
    stp = tp0.size
    global svp0
    svp = vp0.size
    
    f1( tp0, vp0 )
    

