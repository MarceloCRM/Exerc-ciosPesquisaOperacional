from pulp import *

prob = LpProblem("dietaGado", LpMinimize)

x1 = LpVariable("Milho", 0)
x2 = LpVariable("Soja", 0)
x3 = LpVariable("Suplemento", 0)

prob += 2*x1 + 5*x2 + 12*x3

prob += 5*x1 + 20*x2 + 10*x3 >= 400
prob += 30*x1 + 10*x2 + 5*x3 >= 600
prob += 1*x1 + 1*x2 + 1*x3 <= 100
prob += 1*x3 <= 0.1*(x1 + x2 + x3)
prob += 1*x1 >= 2*x2

prob.solve()

print("Custo: ", value(prob.objective))
