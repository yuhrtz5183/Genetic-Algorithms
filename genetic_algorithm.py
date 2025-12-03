# Genetic Algorithm
import random
import copy
import numpy as np
from scipy.special import softmax
import data
import fitness


class GeneticAlgorithm:
    def __init__(self, population_size=250, mutation_rate=0.01):
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.activities = list(data.ACTIVITIES.keys())
        self.rooms = list(data.ROOMS.keys())
        self.times = data.TIME_SLOTS
        self.facilitators = data.FACILITATORS
        
        # PCG random number generator
        try:
            self.rng = np.random.Generator(np.random.PCG64DXSM())
        except AttributeError:
            self.rng = np.random.default_rng()
        
        self.generation = 0
        self.fitness_history = []

    # Create initial random population
    def initialize_population(self):
        population = []
        for _ in range(self.population_size):
            schedule = self._create_random_schedule()
            population.append(schedule)
        return population
    
    # Create a random schedule
    def _create_random_schedule(self):
        schedule = {}
        for activity in self.activities:
            room = self.rng.choice(self.rooms)
            time = self.rng.choice(self.times)
            facilitator = self.rng.choice(self.facilitators)
            schedule[activity] = (room, time, facilitator)
        return schedule
    
    # Calculate fitness for all individuals in population
    def evaluate_population(self, population):
        fitness_scores = []
        for individual in population:
            score = fitness.calculate_fitness(individual)
            fitness_scores.append(score)
        return np.array(fitness_scores)
    
    # Select parents using softmax normalization
    def select_parents(self, population, fitness_scores):
        probabilities = softmax(fitness_scores)
        
        parent_pairs = []
        num_pairs = self.population_size // 2
        
        # Select two distinct parents
        for _ in range(num_pairs):
            parent1_idx = self.rng.choice(len(population), p=probabilities)
            parent2_idx = self.rng.choice(len(population), p=probabilities)
            
            while parent2_idx == parent1_idx:
                parent2_idx = self.rng.choice(len(population), p=probabilities)
            
            parent_pairs.append((population[parent1_idx], population[parent2_idx]))
        
        return parent_pairs
    
    def crossover(self, parent1, parent2):
        offspring1 = {}
        offspring2 = {}
        
        for activity in self.activities:
            if self.rng.random() < 0.5:
                offspring1[activity] = parent1[activity]
                offspring2[activity] = parent2[activity]
            else:
                offspring1[activity] = parent2[activity]
                offspring2[activity] = parent1[activity]
        
        return offspring1, offspring2
    
    # Mutate an individual with probability mutation_rate
    def mutate(self, individual):
        for activity in self.activities:
            if self.rng.random() < self.mutation_rate:
                # Mutate this activity's assignment
                # Randomly choose which attribute to mutate
                mutation_type = self.rng.choice(['room', 'time', 'facilitator'])
                
                if mutation_type == 'room':
                    individual[activity] = (
                        self.rng.choice(self.rooms),
                        individual[activity][1],
                        individual[activity][2]
                    )
                elif mutation_type == 'time':
                    individual[activity] = (
                        individual[activity][0],
                        self.rng.choice(self.times),
                        individual[activity][2]
                    )
                else:
                    individual[activity] = (
                        individual[activity][0],
                        individual[activity][1],
                        self.rng.choice(self.facilitators)
                    )
    
    def evolve(self, population, fitness_scores):
        # Evolve the population for one generation
        # Select parents
        parent_pairs = self.select_parents(population, fitness_scores)
        
        # Create next generation
        next_generation = []
        
        for parent1, parent2 in parent_pairs:
            # Create offspring
            offspring1, offspring2 = self.crossover(parent1, parent2)
            next_generation.append(offspring1)
            next_generation.append(offspring2)
        
        # Ensure population size is maintained
        while len(next_generation) < self.population_size:
            # Add random individual if needed
            next_generation.append(self._create_random_schedule())
        
        # Trim to exact population size
        next_generation = next_generation[:self.population_size]
        
        # Mutate all individuals in next generation
        for individual in next_generation:
            self.mutate(individual)
        
        return next_generation
    
    def run(self, min_generations=100, improvement_threshold=0.01):
        # Run the genetic algorithm
        # Initialize population
        population = self.initialize_population()
        fitness_scores = self.evaluate_population(population)
        
        best_fitness = np.max(fitness_scores)
        best_individual = copy.deepcopy(population[np.argmax(fitness_scores)])
        
        self.fitness_history.append({
            'generation': 0,
            'best': best_fitness,
            'average': np.mean(fitness_scores),
            'worst': np.min(fitness_scores),
            'improvement': 0.0
        })
        
        prev_avg_fitness = np.mean(fitness_scores)
        stagnant_count = 0
        
        # Evolution loop
        generation = 1
        while True:
            self.generation = generation
            
            # Evolve
            population = self.evolve(population, fitness_scores)
            fitness_scores = self.evaluate_population(population)
            
            # Track best
            current_best = np.max(fitness_scores)
            if current_best > best_fitness:
                best_fitness = current_best
                best_individual = copy.deepcopy(population[np.argmax(fitness_scores)])
            
            # Calculate improvement
            current_avg = np.mean(fitness_scores)
            improvement = ((current_avg - prev_avg_fitness) / abs(prev_avg_fitness)) * 100 if prev_avg_fitness != 0 else 0
            
            # Record history
            self.fitness_history.append({
                'generation': generation,
                'best': current_best,
                'average': current_avg,
                'worst': np.min(fitness_scores),
                'improvement': improvement
            })
            
            # Mutation rate adjustment
            if abs(improvement) < 1.0:
                stagnant_count += 1
            else:
                stagnant_count = 0
            
            if stagnant_count >= 10:
                old_rate = self.mutation_rate
                self.mutation_rate *= 0.5
                print(f"\nGeneration {generation}: Mutation rate: {old_rate:.6f} to {self.mutation_rate:.6f}")
                stagnant_count = 0
                
                if self.mutation_rate < 0.0001:
                    self.mutation_rate = 0.0001
                    print(f"Mutation rate minimum reached: {self.mutation_rate:.6f}")

            if generation >= min_generations and abs(improvement) < (improvement_threshold * 100):
                break
            
            if generation >= 500:
                print(f"\nReached maximum generation limit (500)")
                break
            
            prev_avg_fitness = current_avg
            generation += 1
        
        return best_individual, best_fitness
    
    def adjust_mutation_rate(self, factor=0.5):
        # Adjust mutation rate by a factor (default: halve it)
        self.mutation_rate *= factor
        print(f"Mutation rate = {self.mutation_rate:.6f}")

