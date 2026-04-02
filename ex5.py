from pulp import *

prob = LpProblem("producaoSucos", LpMaximize)

x1 = LpVariable("Laranja", 0)
x2 = LpVariable("Melancia", 0)

prob += 8*x1 + 6*x2

prob += 10*x1 + 2*x2 <= 100
prob += 5*x1 + 10*x2 <= 120
prob += 1*x1 + 1*x2 <= 20

prob.solve()

print("Lucro: ", value(prob.objective))
