// compile by typing:
// clang++ python_main_ipsc_baseline.cpp -O2 -shared -o pycppipsc
//
//
// Kernik-Clancy iPSC-CM model
//**********************************************
//Kernik DC, Morotti S, Wu H, Garg P, Duff HJ, Kurokawa J, Jalife J, Wu JC, Grandi E, Clancy CE.
//A computational model of induced pluripotent stem-cell derived cardiomyocytes
//incorporating experimental variability from multiple data sources"
//J Physiol. 2019 Jul 6. doi: 10.1113/JP277724
//**********************************************
//
//Converted to C-code by Mao-Tsuen Jeng
//Modified by Pei-Chi Yang and Mao-Tsuen Jeng
//Colleen Clancy Lab @ UC davis
//
//May-21-2019


#include <fstream>
#include <iostream>
#include <stdio.h>
#include <math.h>
#include <time.h>
// for mkdir
#include <sys/types.h>
#include <sys/stat.h>

#include "integrate_rk2.h"
#include "ipsc_function.h"


extern "C" void our_function( double * p0r, double *tp, double *vp, double * times, double * Itotal ) {
    // int main() {
    using namespace std;
    
    cout.precision(16);
    
    //% Main File to generate Baseline Model Figures 10-11
    //load ICs_baseline
    int sy0 = 23;
    double y0n[] = {-7.5596602e+01,   3.3508680e-01,   2.1919164e-04,   7.1692809e+00,   1.0474882e+02,   0.0000000e+00,   3.9492534e-04,   1.7099011e-01,   8.7779895e-01,   3.0976749e-01,   4.5057719e-01,   1.5378828e-01,   7.3954361e-01,   1.2451598e-01,   2.9754996e-02,   6.4033850e-03,   7.4680281e-01,   2.6759783e-04,   2.7019557e-04,   7.5603290e-01,   1.1312036e-02,   1.6504511e-04,   1.4215362e-02};
    
    
    //load baseline_parameter_inputs
    int sp0 = 94;//87;
    double p0[]={ 1.000000000000000000e+00,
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
        5.000000000000000104e-04
    };

    p0[22] = p0[22] * 1.5;
    p0[33] = p0[33] * 1.5;
    p0[50] = p0[50] * 2.5;

    double p0relative[sp0];
    for( int idp = 0; idp < sp0; idp++ ) {
        p0relative[idp] = 1;
    }
    int idp0r = 0;
    
    for( int idp = 16; idp < 31; idp++ ) { //IK1 (16:21) & IKr(22:30)
        
        p0relative[ idp ] = p0r[ idp0r] ; // (1 + 0.4 * (2* drand48() - 1));
        p0[idp] = p0[idp] * p0relative[ idp ];
        idp0r += 1;
        //cout << "P_init[" << idp << "] = " << p0[idp] << endl;
    }
    
    for( int idp = 33; idp < 39; idp++ ) { //IKs (33:38)
        
        
        p0relative[ idp ] = p0r[ idp0r] ; // (1 + 0.4 * (2* drand48() - 1));
        p0[idp] = p0[idp] * p0relative[ idp ];
        idp0r += 1;
        //cout << "P_init[" << idp << "] = " << p0[idp] << endl;
    }
    
    for( int idp = 50; idp < 61; idp++ ) { //IcaL(50:60)
        
        p0relative[ idp ] = p0r[ idp0r] ; // (1 + 0.4 * (2* drand48() - 1));
        
        p0[idp] = p0[idp] * p0relative[ idp ];
        idp0r += 1;
        //cout << "P_init[" << idp << "] = " << p0[idp] << endl;
    }
    
    for( int idp = 62; idp < 82; idp++ ) { //INa (62:75) & If (76:81)
        
        p0relative[ idp ] = p0r[ idp0r] ; // (1 + 0.4  * (2* drand48() - 1));
        p0[idp] = p0[idp] * p0relative[ idp ];
        idp0r += 1;
        //cout << "P_init[" << idp << "] = " << p0[idp] << endl;
    }
    
   
    p0[84] = 1; // voltage clamp!
    
    double t, dt;
    dt = 0.01;
    t = 0;
    int sc = 17;
    double currents[sc] ;
    for( int idc = 0; idc < sc; idc++ ) {
        currents[idc] = 0;
    }
    
    int ids = 0;
    double time;
    
    for( int idt = -500000; idt<650000; idt++ ) {
        t = idt * dt;
        
        time = t;
        if ( ( time > 250 && time <=255 )
            || ( time > 500 && time <=505 )
            || ( time > 750 && time <=755 )
            || ( time > 1000 && time <=1005 )
            || ( time > 1250 && time <=1255 )
            || ( time > 1500 && time <=1505 )
            || ( time > 1750 && time <=1755 )
            || ( time > 2000 && time <= 2005 )
            || ( time > 2250 && time <= 2255 )
            || ( time > 2500 && time <= 2505 )
            || ( time > 2750 && time <= 2755 )
            || ( time > 3000 && time <= 3005 )
            || ( time > 3250 && time <= 3255 )
            || ( time > 3500 && time <= 3505 )
            || ( time > 3750 && time <= 3755 )
            || ( time > 4000 && time <= 4005 )
            || ( time > 4250 && time <= 4255 )
            || ( time > 4500 && time <= 4505 )
            || ( time > 4750 && time <= 4755 )
            || ( time > 5000 && time <= 5005 )
            || ( time > 5250 && time <= 5255 )
            || ( time > 5500 && time <= 5505 )
            || ( time > 5750 && time <= 5755 )
            || ( time > 6000 && time <= 6005 )
            || ( time > 6250 && time <= 6255 )
            || ( time > 6500 && time <= 6505 )
            || ( time > 6750 && time <= 6755 )
            ) {
            if( t>0 && ((idt % 10) == 0 ) ) {
                
                times[ ids ] = t ;
                Itotal[ ids ] = currents[16];
                ids += 1;
                
            } } else if ( t>=0 && ( (idt % 100 ) == 0 ) ) {
                
               
                times[ ids ] = t; 
                Itotal[ ids ] = currents[16];
                ids += 1;
            }
       
        integrate_rk2( ipsc_function, &t, sy0, y0n, dt, p0 , currents );
    }
    cout << ids << "\t" << t << endl;
}

