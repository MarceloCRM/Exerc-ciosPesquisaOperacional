from pulp import *

prob = LpProblem("producaoMoveis", LpMaximize)

x1 = LpVariable("Armarios", 0)
x2 = LpVariable("Estantes", 0)
x3 = LpVariable("Gaveteiros", 0)

prob += 150*x1 + 100*x2 + 80*x3

prob += 10*x1 + 5*x2 + 4*x3 <= 200
prob += 6*x1 + 3*x2 + 2*x3 <= 120
prob += 1*x1 >= 5
prob += 1*x2 >= 5
prob += 1*x3 >= 5
prob += 1*x1 <= 15
prob += 1*x2 + 1*x3 <= 30

prob.solve()

print("Lucro: ", value(prob.objective))
