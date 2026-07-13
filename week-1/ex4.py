logs = [ 
'auth: User alice logged in', 
'db: Query executed in 12ms', 
'auth: ERROR invalid token for user bob', 
'api: GET /orders 200 OK', 
'db: ERROR connection timeout', 
'api: POST /checkout 201 Created', 
'auth: User carol logged in', 
'api: GET /products 200 OK', 
] 

# 1. Print the last 5 log lines (simulate 'tail -5').
ultimele_5 = logs[-5:]
print(ultimele_5)

# 2. Print every other log line starting from the first (simulate sampling).
print("\nFiecare a doua linie:")
print(logs[::2])

# 3. Reverse the list in-place so the newest entry is first, then print it. 
logs.reverse()
print("\nLista inversata:")
print(logs)
print("\n")

# 4. Extract all lines that contain the word 'ERROR' into a separate list.
lista_noua = []
for x in logs:
    if "ERROR" in x:
        lista_noua.append(x)

print(lista_noua)

# 5. Count how many lines came from each source (the word before the first colon on each line). 
count = {}

for log in logs:
    source = log.split(":")[0]
    if source in count:
        count[source] += 1
    else:
        count[source] = 1

print("\nNumar de linii pe surse:")
print(count)
