#To chose the version of the algorithm change the import in AIProject_DPLL or AIProject_DPLLvariant
#Comment like #f are used to track lines used only for graphs, remove if necessary

from AIProject_DPLLvariant import * # <-to change version
import  matplotlib.pyplot as plt

def run_benchmark(folder_path,expectedsat):
    print("Folder Analisis :", {folder_path})
    files=[f for f in os.listdir(folder_path) if f.endswith('.cnf')] #create a list of files to read

    totaltime=0
    count=0 #number of checked files
    correct_results = 0
    #times = []#f
    #filenames = []#f

    for filename in sorted(files):
        filepath=os.path.join(folder_path, filename)
        symbols, clauses = Dimacs_reader(filepath) #create formules and compute time to process
        formule = Formule(symbols, clauses)
        start = time.perf_counter()
        result = DPLL_Satisfiable(formule)
        end = time.perf_counter()
        elapsed = end - start
        totaltime += elapsed
        count += 1
        if result == expectedsat: #check, needs to be 100%
            correct_results += 1
        if count % 50 == 0:
            print(f"Processed: {count}/{len(files)} files...") # N.B fstring to compute in line
        #times.append(end-start)#f




    accuracy = (correct_results / count) * 100 if count > 0 else 0
    avg_time = totaltime / count if count > 0 else 0
    print(f"Final Results of {folder_path}:")
    print(f"Total time: {totaltime:.2f} s")
    print(f"Average Time for istance: {avg_time:.4f} s")
    print(f"Accuracy: {accuracy:.1f}%")

    #return times #f

def main():

    #plt.figure(figsize=(10,6))#f

    folders=[
        (r"C:\Users\gabri\OneDrive\Desktop\AIProject\uf20-91",True),
        (r"C:\Users\gabri\OneDrive\Desktop\AIProject\uf50-218",True),
        (r"C:\Users\gabri\OneDrive\Desktop\AIProject\uuf50-218",False)
        ] #To replicate insert the correct folder path and the sat/unsat of the set
    for folder, expected in folders:
        if os.path.exists(folder):
            folder_times=run_benchmark(folder, expected) #f: remove the return so the variable folder_times
            #plt.plot(folder_times, label=f'Dataset: {os.path.basename(folder)}') #f
        else:
            print("Folder not found.")

    #plt.title('DPLL Performance ') #f
    #plt.xlabel('Instance Index') #f
    #plt.ylabel('Time (seconds)') #f
    #plt.legend() #f
    #plt.grid(True, which='both', linestyle='--', linewidth=0.5) #f

    #plot_filename = "dpll_comparison_results.png" #f
    #plt.savefig(plot_filename, dpi=300) #f
    #print(f"Comparison plot saved as {plot_filename}") #f

    #plt.show()#f

if __name__ == "__main__":
    main()