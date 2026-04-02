from pulp import *

prob = LpProblem("Confeitaria", LpMaximize)

x1 = LpVariable("Chocolate", 0)
x2 = LpVariable("Baunilha", 0)

prob += 20*x1 + 15*x2

prob += 2*x1 + 1*x2 <= 20
prob += 3*x1 + 3*x2 <= 36
prob += 1*x1 + 2*x2 <= 16 

prob.solve()

print("Lucro: ", value(prob.objective))