import genetic_algorithm
import reporting
import fitness


def main():
    print("\nSLA ACTIVITY SCHEDULING - GENETIC ALGORITHM\n")
    
    # Get population size
    while True:
        try:
            population = int(input("Population size (ex: 250): ").strip())
            if population < 250:
                print("Population size must be at least 250")
                continue
            break
        except ValueError:
            print("Please enter a valid integer")
    
    # Get mutation rate
    while True:
        try:
            mutation = float(input("Mutation rate (ex: 0.01): ").strip())
            if mutation < 0.001 or mutation > 0.1:
                print("Mutation rate must be between 0.001 and 0.1")
                continue
            break
        except ValueError:
            print("Please enter a valid number")
    
    # Get minimum generations
    while True:
        try:
            generations = int(input("Minimum generations (ex: 100): ").strip())
            if generations < 1:
                print("Generations must be at least 1")
                continue
            break
        except ValueError:
            print("Please enter a valid integer")
    
    # Improvement threshold fixed at 1%
    threshold = 0.01
    
    # Get yes/no for showing all activities
    while True:
        show_all = input("Show all activities? (No = first 6) (y/n): ").strip().lower()
        if show_all in ['y', 'yes']:
            show_all_activities = True
            break
        elif show_all in ['n', 'no']:
            show_all_activities = False
            break
        else:
            print("Please enter 'y' or 'n'")
    
    # Get order by choice
    while True:
        order_by_choice = input("Order by time or activity (t/a): ").strip().lower()
        if order_by_choice == 't':
            order_by_choice = 'time'
            break
        elif order_by_choice == 'a':
            order_by_choice = 'activity'
            break
        else:
            print("Please enter 't' or 'a'")
    
    output_file = "results.txt"
    print()
    
    # Initialize genetic algorithm
    ga = genetic_algorithm.GeneticAlgorithm(
        population_size=population,
        mutation_rate=mutation
    )
    best_schedule, best_fitness = ga.run(
        min_generations=generations,
        improvement_threshold=threshold
    )
    
    print(f"\nFinal mutation rate: {ga.mutation_rate:.6f}")
    
    print("\n" + "-" * 70)
    print("FINAL SCHEDULE")
    print("-" * 70)
    reporting.print_schedule(best_schedule, order_by=order_by_choice.lower(), show_all=show_all_activities)
    
    reporting.write_required_to_file(
        output_file,
        best_schedule,
        ga.fitness_history,
        order_by=order_by_choice.lower(),
        show_all=show_all_activities
    )
    print(f"\nResults saved to: {output_file}")
    print(f"Best Fitness: {best_fitness:.4f}")

if __name__ == "__main__":
    main()

