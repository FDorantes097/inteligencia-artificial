import pygad, numpy, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
function_inputs=[4,-2,3.5,5,-11,-4.7]; desired_output=44
def fitness_func(ga_instance, solution, solution_idx):
    output=numpy.sum(solution*function_inputs)
    return 1.0/(numpy.abs(output-desired_output)+0.000001)
def on_generation(ga_instance):
    if ga_instance.generations_completed%10==0:
        s,f,_=ga_instance.best_solution()
        print(f"Generación {ga_instance.generations_completed:3d} | Mejor fitness: {f:.6f} | Salida: {numpy.sum(s*function_inputs):.4f}")
ga=pygad.GA(num_generations=100,num_parents_mating=4,fitness_func=fitness_func,sol_per_pop=10,num_genes=len(function_inputs),init_range_low=-2,init_range_high=5,parent_selection_type="sss",keep_parents=1,crossover_type="single_point",mutation_type="random",mutation_percent_genes=15,on_generation=on_generation,random_seed=42)
ga.run()
s,f,_=ga.best_solution()
p=numpy.sum(numpy.array(function_inputs)*s)
print("Mejores pesos:",numpy.round(s,4)); print("Fitness:",f); print("Salida predicha:",round(p,4)); print("Error absoluto:",abs(p-desired_output))
fig=ga.plot_fitness(title="Evolución del Fitness",linewidth=2,save_dir="fitness.png")
