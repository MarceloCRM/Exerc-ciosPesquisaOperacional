from pulp import *

prob = LpProblem("producaoDispositivos", LpMaximize)

x1 = LpVariable("Tablets", 0)
x2 = LpVariable("Smartphones", 0)

prob += 100*x1 + 120*x2

prob += 4*x1 + 2*x2 <= 40
prob += 1*x1 + 2*x2 <= 16
prob += 1*x2 <= 2*x1
prob += 1*x1 <= 8
prob += 1*x1 + 1*x2 >= 5

prob.solve()

print("Lucro: ", value(prob.objective))
