with open("day2.txt", "r") as f:
    lines = f.read().split()
    order = [ins[0] for ins in lines[0] ]
# obbvb
# 13615
road = "roygbvr"
ind = road[0]
mvt = 0
print(order)

for cmd in order:
    if cmd == ind:
        mvt += len(road) - 1
    else:
        if road.index(ind) < road.index(cmd):
            mvt += abs(road.index(cmd) - road.index(ind))
        else:
            mvt += (len(road) - 1) - abs(road.index(cmd) - road.index(ind))    
    ind = cmd

print(mvt)