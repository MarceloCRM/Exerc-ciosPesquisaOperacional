from pulp import *

prob = LpProblem("fabricaBrinquedos", LpMaximize)

x1 = LpVariable("Carrinhos", 0)
x2 = LpVariable("Bonecas", 0)

prob += 12*x1 + 10*x2

prob += 3*x1 + 2*x2 <= 60
prob += 2*x1 + 1*x2 <= 40
prob += 1*x1 + 1*x2 <= 30

prob.solve()

print("Lucro: ", value(prob.objective))
