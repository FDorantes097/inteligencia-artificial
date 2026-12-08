# Algoritmos genéticos con PyGAD

Tarea final de Ingeniería de Software (UNACAR).

## Resumen de conceptos teóricos

Un algoritmo genético es una técnica de optimización inspirada en la evolución natural: una población de soluciones mejora generación tras generación mediante selección, cruce y mutación.

| Concepto | Descripción | En el código |
|---|---|---|
| Población | Conjunto de soluciones candidatas que coexisten en una generación | `sol_per_pop=10` |
| Individuo / cromosoma | Una solución candidata completa (vector de 6 pesos) | `solution` |
| Gen | Cada variable del individuo (un peso wi) | `num_genes=6` |
| Alelo | Valor concreto de un gen (ej. w1 = 2.3) | rango inicial -2 a 5 |
| Generación | Una iteración completa del ciclo evolutivo | `num_generations=100` |
| Fitness | Medida numérica de qué tan buena es una solución | `fitness_func` |
| Selección natural | Mayor fitness, mayor probabilidad de reproducirse | `parent_selection_type="sss"` |
| Herencia | Los hijos reciben características de los padres | `crossover_type="single_point"` |
| Variación | Cruce y mutación introducen diversidad | `mutation_type="random"` |

## Problema

Encontrar 6 pesos w1…w6 tales que `4·w1 - 2·w2 + 3.5·w3 + 5·w4 - 11·w5 - 4.7·w6 = 44`.

## Resultado

Mejores pesos: `[0.6218, 5.6157, 2.8344, 2.3084, -2.3928, -1.0562]`, salida predicha 44.0034, error absoluto 0.0034.

## Archivos

- `Algoritmos_geneticos_PyGAD.pptx`: presentación
- `algoritmo_genetico_pygad.py`: código

