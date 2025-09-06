

for dir in */; do
    if [[ -d "$dir" ]]; then
        # Commands to execute for each directory
        echo "Processing directory: $dir"
        cd "$dir"
        #pwd
        g++ python_main_ipsc_baseline.cpp -shared -fPIC -Ofast -o pycppipsc
        python3 createData.py
        cd test21
        #pwd
        python3 DL1.py

        rm model*.*
        cd ..


#        rm *.npy
#        rm pycppipsc
        
        cd ..
        
    fi
done


