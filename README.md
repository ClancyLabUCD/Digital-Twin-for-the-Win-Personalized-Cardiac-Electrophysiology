# Large-scale synthetic data enable digital twins of human excitable cells

Usage Instructions

Step 1: Generate Data

Use createData.py to generate synthetic dataset, (line 50: number of cells)

Run the data generation script: bash runall.sh for step 1 & step 2
OR run them separately using GCC (or clang) and python (see below)

g++ python_main_ipsc_baseline.cpp -shared -fPIC -Ofast -o pycppipsc

python3 createData.py 

This will create the dataset (itotal_all.npy) needed for training in the folder.

Step 2: Train the Model

Use the training script on the generated data 

python3 DL1.py 

This trains the network and saves the trained weights/outputs in the folders: test21 and valid.

Step 3: Predict with the Model

Load the trained model and run predictions:

In the experimental folder

1.	python3 prepareData.py (line 16 -> for input experimental recording file name)
   
2.	python3 experimental_results_test.py (line159 -> for output parameter file name)
   
This call trained model (best_model.keras) in the folder test21

Requirements:

Python 3.10+, TensorFlow 2.18+, GCC compiler (or Clang)

Packages: numpy, pickle, torch, matplotlib, os, glob
