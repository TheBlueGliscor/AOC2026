with open("day2.txt", "r") as f:
    lines = f.read().split()
    orders = [ins[0] for ins in lines[0] ]

def findbestmoveandcolor(orders: str, ind: str):
    road = "roygbvr"
    best_move = [0,""]
    for cmd in orders:
        if cmd == ind:
            mvt = len(road) - 1
        else:
            if road.index(ind) < road.index(cmd):
                mvt = abs(road.index(cmd) - road.index(ind))
            else:
                mvt = (len(road) - 1) - abs(road.index(cmd) - road.index(ind))
        if mvt >= best_move[0]:
            best_move[0] = mvt
            best_move[1] = cmd
    return best_move

dst = 0
ind = "r"
while len(orders) > 0:
    zz = findbestmoveandcolor(orders, ind)
    dst += zz[0]
    ind = zz[1]
    orders.remove(ind)

print(dst)

# Surement un moyen de d'abord trier les les couleurs car même couleurs = meilleurs distance puis faire r*(nb de r) pusi add meilleur distance r autres coleurs * nb de la meême couleur et répété