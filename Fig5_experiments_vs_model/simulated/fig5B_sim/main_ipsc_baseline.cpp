// Kernik-Clancy iPSC-CM model
//**********************************************
//Kernik DC, Morotti S, Wu H, Garg P, Duff HJ, Kurokawa J, Jalife J, Wu JC, Grandi E, Clancy CE.
//A computational model of induced pluripotent stem-cell derived cardiomyocytes
//incorporating experimental variability from multiple data sources"
//J Physiol. 2019 Jul 6. doi: 10.1113/JP277724
//**********************************************
//
//Converted to C-code by Mao-Tsuen Jeng
//Modified by Pei-Chi Yang 5/10/2022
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



int main() {
    using namespace std;
    
    cout.precision(16);
    
    char datasample[100];
    cout << "Enter data sample :" ;
    cout << " training or test or validation ";
    cout << " Thanks! " << endl;
    cin >> datasample;
    
    
    char OutputFolder[890] ; // = "OutputFolder";
    
    sprintf( OutputFolder, "%s" ,  datasample );
    
    mkdir( OutputFolder, 0777 );
    
    time_t startTime;
    time_t previousTime;
    
    
    startTime = time(NULL);
    previousTime = startTime;
    
    srand48(startTime);
    
    for (int subjectCell = 1; subjectCell < 2; subjectCell += 1 )  {
        
        
        
        
        //% Main File to generate Baseline Model Figures 10-11
        //load ICs_baseline
        int sy0 = 23;
        double y0[sy0], y0n[sy0];
        
        
        FILE *fp1, *fp2;
        fp1 = fopen( "ICs_baseline.txt", "r" );
        for( int idy = 0; idy < sy0; idy++ ) {
            fscanf( fp1, "%lf", &y0[idy] );
            y0n[idy] = y0[idy];
            cout << "Y_init[" << idy << "] = " << y0[idy] << endl;
        }
        fclose( fp1 );
        
        //load baseline_parameter_inputs
        int sp0 = 85;
        double p0[sp0];
        fp2 = fopen( "Predicted_parametersfig5B_cell4.txt", "r" );
        
        for( int idp = 0; idp < sp0; idp++ ) {
            fscanf( fp2, "%lf", &p0[idp] );
            cout << "P_init[" << idp << "] = " << p0[idp] << endl;
        }
        fclose( fp2 );
        
        
        double t, dt;
        dt = 1./128;
        t = 0;
        int sc = 17;
        double currents[sc] ;
        for( int idc = 0; idc < sc; idc++ ) {
            currents[idc] = 0;
        }
        
        
        char filename[1000];
        
        FILE *fp_currents, *fp_ap, *fp_ca;
        sprintf( filename,  "%s/ap_cell%d.txt", OutputFolder,  subjectCell);
        fp_ap =  fopen( filename, "w");
        
        sprintf( filename,  "%s/ca_cell%d.txt", OutputFolder, subjectCell);
        fp_ca =  fopen( filename, "w");
        
        sprintf( filename,  "%s/icaL_cell%d.txt", OutputFolder, subjectCell);
        fp_currents = fopen( filename, "w");
        
        for( t = 0; t < 4.6e3; t+=dt ) {
            //%% Run iPSC_function
           
            
            
            if( fmod( t*16, 1. ) == 0 && t >0e3 ) {
                
                fprintf( fp_ap, "%10.3f\t%16.14e\n", t, y0n[0]  ); //Vm
                
                fprintf( fp_ca, "%10.3f\t%16.14e\n", t, y0n[2]  ); //Cai
                
                fprintf( fp_currents, "%10.3f\t%16.14e\t%16.14e\t%16.14e\t%16.14e\t%16.14e\t%16.14e\t%16.14e\n", t,  currents[0], currents[2], currents[3], currents[4], currents[7],  currents[10], currents[16]); //all currents + total
                
             
            }
            
            integrate_rk2( ipsc_function, &t, sy0, y0n, dt, p0 , currents );
            
            
        }
        
        
        fclose( fp_ap );
        fclose( fp_ca );
        fclose( fp_currents );
        
        FILE *fp_p0;
        sprintf( filename,  "%s/parameters_cell%d.txt", OutputFolder, subjectCell);
        fp_p0 =  fopen( filename, "w");

        for( int idp = 16; idp < 31; idp++ ) {
            fprintf( fp_p0, "%8.14e\n", p0[idp] );
            
        }
        
        for( int idp = 33; idp < 39; idp++ ) {
            fprintf( fp_p0, "%8.14e\n", p0[idp] );
            
        }
        for( int idp = 50; idp < 61; idp++ ) {
            fprintf( fp_p0, "%8.14e\n", p0[idp] );
            
        }
        
        for( int idp = 62; idp < 82; idp++ ) {
            fprintf( fp_p0, "%8.14e\n", p0[idp] );
            
        }
        
        
        fclose( fp_p0 );
    }
    cout << "The " << datasample  << " sample finished!" << endl;
}

