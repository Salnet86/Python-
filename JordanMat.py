#Guss Jordan

n = len(d)

for i in range(n):
    p = d[i][i]
    for j in range(n):
        d[i][j] = d[i][j] / p

    for k in range(n):
        if k < i or k > i:  # qui avevo fatto la modifica
            fat = d[k][i]
            for col in range(n):
                d[k][col] = d[k][col] - fat * d[i][col]
                
