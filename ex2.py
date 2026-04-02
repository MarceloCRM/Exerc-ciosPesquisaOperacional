from pulp import *

prob = LpProblem("marcenariaArtesanal", LpMaximize)

x1 = LpVariable("Mesas", 0)
x2 = LpVariable("Cadeiras", 0)

prob += 50*x1 + 30*x2

prob += 5*x1 + 2*x2 <= 100
prob += 4*x1 + 2*x2 <= 60
prob += 1*x1 + 1*x2 <= 25

prob.solve()

print("Lucro: ", value(prob.objective))
