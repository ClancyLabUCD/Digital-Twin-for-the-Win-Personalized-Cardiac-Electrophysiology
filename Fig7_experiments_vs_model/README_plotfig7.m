%Experimental data used in this project is stored in the experiments/ folder. 
%This directory contains  processed datasets collected from laboratory measurements.

%imulated data and the code for generating it are located in the simulated/ folder. 
%This includes source code to run simulations and produce synthetic datasets
%from experimental inputs
%1. Figure 7A
% g++ main
close all;
clear all;

figure(1);

load simulated/fig7A_sim/outputs/ap_cell1.txt
plot(ap_cell1(:,1)-960e3,ap_cell1(:,2));

hold on;

load experiments/iPSC_expAPs_fig7A.txt
plot(iPSC_expAPs_fig7A(:,1),iPSC_expAPs_fig7A(:,2));



 figure(2);
 
 load simulated/fig7B_sim/outputs/ap_cell1.txt
 plot(ap_cell1(:,1)-800,ap_cell1(:,2));
 
 hold on;
 
 load experiments/iPSC_expAPs_fig7B.txt
 plot(iPSC_expAPs_fig7B(:,1),iPSC_expAPs_fig7B(:,2));
