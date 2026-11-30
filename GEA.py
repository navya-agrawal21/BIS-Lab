import random
import numpy as np
import geppy as gep
from deap import creator, base, tools

LOCATIONS = {
    0: (0, 0),
    1: (2, 3),
    2: (5, 4),
    3: (6, 1),
    4: (3, 0)
}

def distance(a, b):
    x1, y1 = LOCATIONS[a]
    x2, y2 = LOCATIONS[b]
    return np.sqrt((x2-x1)**2 + (y2-y1)**2)

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b if abs(b) > 0.0001 else 1

pset = gep.PrimitiveSet("MAIN", ["x"])
pset.add_function(add, 2)
pset.add_function(sub, 2)
pset.add_function(mul, 2)
pset.add_function(div, 2)

for i in range(1, 5):
    pset.add_constant_terminal(float(i))

creator.create("FitnessMin", base.Fitness, weights=(-1.0,))
creator.create("Individual", gep.Chromosome, fitness=creator.FitnessMin)

toolbox = gep.Toolbox()

toolbox.register(
    "gene_gen",
    gep.Gene,
    pset=pset,
    head_length=5
)

toolbox.register(
    "individual",
    creator.Individual,
    gene_gen=toolbox.gene_gen,
    n_genes=1
)

toolbox.register(
    "population",
    tools.initRepeat,
    list,
    toolbox.individual
)

toolbox.register(
    "compile",
    gep.compile_,
    pset=pset
)

def evaluate(individual):
    try:
        func = toolbox.compile(individual)

        values = [float(func(float(i))) for i in range(4)]

        customers = sorted(
            range(1, 5),
            key=lambda x: values[x-1]
        )

        route = [0] + customers + [0]

        total = sum(
            distance(route[i], route[i+1])
            for i in range(len(route)-1)
        )

        return (total,)

    except:
        return (10000.0,)

toolbox.register("evaluate", evaluate)

toolbox.register(
    "select",
    tools.selTournament,
    tournsize=3
)

toolbox.register(
    "mut_uniform",
    gep.mutate_uniform,
    pset=pset,
    ind_pb=0.05,
    pb=1
)

toolbox.register(
    "cx_one_point",
    gep.crossover_one_point,
    pb=0.8
)

def main():
    random.seed(10)

    population = toolbox.population(n=100)
    hof = tools.HallOfFame(1)

    population, log = gep.gep_simple(
        population,
        toolbox,
        n_generations=30,
        n_elites=1,
        hall_of_fame=hof,
        verbose=True
    )

    best = hof[0]
    func = toolbox.compile(best)

    values = [float(func(float(i))) for i in range(4)]

    customers = sorted(
        range(1, 5),
        key=lambda x: values[x-1]
    )

    route = [0] + customers + [0]

    total = sum(
        distance(route[i], route[i+1])
        for i in range(len(route)-1)
    )

    print("\nBest Route:", route)
    print("Total Distance:", round(total, 2))
    print("Fitness:", best.fitness.values[0])


if __name__ == "__main__":
    main()
