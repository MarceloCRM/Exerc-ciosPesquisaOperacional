from pulp import *

prob = LpProblem("tintasResidenciais", LpMaximize)

x1 = LpVariable("Fachadas", 0)
x2 = LpVariable("Interiores", 0)

prob += 10*x1 + 8*x2

prob += 6*x1 + 4*x2 <= 24
prob += 1*x1 + 2*x2 <= 6
prob += 1*x2 - 1*x1 <= 1
prob += 1*x1 + 1*x2 <= 5

prob.solve()

print("Lucro: ", value(prob.objective))
