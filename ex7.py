from pulp import *

prob = LpProblem("uniformes", LpMaximize)

x1 = LpVariable("Futebol", 0)
x2 = LpVariable("Basquete", 0)

prob += 40*x1 + 30*x2

prob += 3*x1 + 2*x2 <= 30
prob += 2*x1 + 3*x2 <= 24
prob += 1*x1 >= 2
prob += 1*x1 + 1*x2 <= 10
prob += 1*x2 <= 6

prob.solve()

print("Lucro: ", value(prob.objective))
