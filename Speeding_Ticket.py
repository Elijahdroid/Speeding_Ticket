file = open("speeding.in", "r")
strips = file.readline()
read = file.readlines()
r_strips = []
b_strips = []
chunk = []
num = ""
for i in range(0, len(read)):
    read[i] = read[i].strip() + " "
    for j in range(0, len(read[i])):
        if read[i][j] != " ":
            num += read[i][j]
        else:
            num = int(num)
            chunk.append(num)
            num = ""
    if i < int(strips[0]):
        r_strips.append(chunk)
    elif i < int(strips[0])+int(strips[2]):
        b_strips.append(chunk)
    chunk = []

b_list = []
r_list = []
for i in range(0, int(strips[2])):
    bspeed = b_strips[i][1]
    btimes = b_strips[i][0]
    for j in range(0, btimes):
        b_list.append(bspeed)

for i in range(0, int(strips[0])):
    rspeed = r_strips[i][1]
    rtimes = r_strips[i][0]
    for j in range(0, rtimes):
        r_list.append(rspeed)

infraction = 0
for i in range(0, 100):
    if b_list[i] > r_list[i] and b_list[i] - r_list[i] > infraction:
        infraction = b_list[i] - r_list[i]

print(infraction)

