from pulp import *

prob = LpProblem("oficinaBicicletas", LpMaximize)

x1 = LpVariable("Montanha", 0)
x2 = LpVariable("Passeio", 0)

prob += 80*x1 + 60*x2

prob += 2*x1 + 1*x2 <= 20
prob += 3*x1 + 3*x2 <= 45
prob += 1*x1 + 1*x2 <= 12

prob.solve()

print("Lucro: ", value(prob.objective))
