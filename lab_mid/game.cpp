// lets do this
// we have to use the genetic algorithm
// Population Size 500 and Generation Count 100
// • Set the appropriate probabilities for crossover and mutation.
// 1. Crossover Probability ranges from 0.6 to 0.9
// 2. Mutation Probability ranges from 0.001 to 0.1
// • Selection
// 1. Roullet wheel or Proportionate
// 2. Tournament
// initialize_population()
// fitness_function()
// roulette_selection()
// tournament_selection()
// crossover()
// mutation()
// genetic_algorithm()
#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <algorithm>

using namespace std;

class GeneticAlgorithm
{
public:
    int board_size = 8;
    int population_size = 500;
    int generation_count = 100;
    double crossover_prob = 0.7;
    double mutation_prob = 0.01;

    vector<vector<vector<int>>> population;
    vector<int> fitness_values;

    GeneticAlgorithm()
    {
        srand(time(0));
    }

    void initialize_population()
    {
        population.clear();
        fitness_values.clear();
        for (int i = 0; i < population_size; i++)
        {
            vector<vector<int>> chromosome(board_size, vector<int>(board_size, 0));
            for (int col = 0; col < board_size; col++)
            {
                int row = rand() % board_size;
                chromosome[row][col] = 1;
            }
            population.push_back(chromosome);
            fitness_values.push_back(fitness(chromosome));
        }
    }

    int fitness(const vector<vector<int>> &chromosome)
    {
        int conflicts = 0;
        int row_conflicts[8] = {0};
        int diag1[15] = {0};
        int diag2[15] = {0};
        for (int r = 0; r < board_size; r++)
        {
            for (int c = 0; c < board_size; c++)
            {
                if (chromosome[r][c] == 1)
                {
                    row_conflicts[r]++;
                    diag1[r - c + 7]++;
                    diag2[r + c]++;
                }
            }
        }
        for (int i = 0; i < board_size; i++)
            if (row_conflicts[i] > 1)
                conflicts += row_conflicts[i] - 1;
        for (int i = 0; i < 15; i++)
        {
            if (diag1[i] > 1)
                conflicts += diag1[i] - 1;
            if (diag2[i] > 1)
                conflicts += diag2[i] - 1;
        }
        return 28 - conflicts;
    }

    vector<vector<int>> roulette_selection()
    {
        int total_fitness = 0;
        for (int f : fitness_values)
            total_fitness += f;
        int r = rand() % total_fitness;
        int sum = 0;
        for (int i = 0; i < population_size; i++)
        {
            sum += fitness_values[i];
            if (sum > r)
                return population[i];
        }
        return population[population_size - 1];
    }

    vector<vector<int>> tournament_selection(int k = 3)
    {
        vector<int> indices;
        for (int i = 0; i < k; i++)
            indices.push_back(rand() % population_size);
        int best_index = indices[0];
        for (int i = 1; i < k; i++)
            if (fitness_values[indices[i]] > fitness_values[best_index])
                best_index = indices[i];
        return population[best_index];
    }

    vector<vector<int>> crossover(vector<vector<int>> &parent1, vector<vector<int>> &parent2)
    {
        vector<vector<int>> child(board_size, vector<int>(board_size, 0));
        int point = rand() % board_size;
        for (int c = 0; c < board_size; c++)
        {
            if (c < point)
                child[c] = parent1[c];
            else
                child[c] = parent2[c];
        }
        return child;
    }

    void mutate(vector<vector<int>> &chromosome)
    {
        if ((double)rand() / RAND_MAX < mutation_prob)
        {
            int col = rand() % board_size;
            for (int r = 0; r < board_size; r++)
                chromosome[r][col] = 0;
            int row = rand() % board_size;
            chromosome[row][col] = 1;
        }
    }

    void genetic_algorithm(bool use_tournament = false)
    {
        initialize_population();
        for (int gen = 0; gen < generation_count; gen++)
        {
            vector<vector<vector<int>>> new_population;
            while (new_population.size() < population_size)
            {
                vector<vector<int>> parent1 = use_tournament ? tournament_selection() : roulette_selection();
                vector<vector<int>> parent2 = use_tournament ? tournament_selection() : roulette_selection();
                vector<vector<int>> child;
                if ((double)rand() / RAND_MAX < crossover_prob)
                    child = crossover(parent1, parent2);
                else
                    child = parent1;
                mutate(child);
                new_population.push_back(child);
            }
            population = new_population;
            fitness_values.clear();
            int best_fitness = 0;
            for (auto &chrom : population)
            {
                int f = fitness(chrom);
                fitness_values.push_back(f);
                if (f > best_fitness)
                    best_fitness = f;
            }
            if (best_fitness == 28)
                break;
        }
        for (auto &chrom : population)
            if (fitness(chrom) == 28)
            {
                for (int r = 0; r < board_size; r++)
                {
                    for (int c = 0; c < board_size; c++)
                        cout << chrom[r][c] << " ";
                    cout << endl;
                }
                break;
            }
    }
};

int main()
{
    GeneticAlgorithm ga;
    ga.genetic_algorithm(false);
    return 0;
}