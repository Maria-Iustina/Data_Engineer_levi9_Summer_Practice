students = [('Alice',92),('Bob',88),('Carol',74),('Dave',55),('Eve',61),('Frank',95),('Grace',48)] 

# 1. Print the list sorted by score, highest first.
sorted_students=sorted(students, key = lambda x: x[1], reverse=True)
print("Studenti ordonati crescator dupa scor:")
for nume, scor in sorted_students:
    print(nume, scor)

# 2. Print only students who scored 60 or above (passing grade).
print("Studentii care au trecut:")
for nume, scor in sorted_students:
    if scor > 60:
        print(nume, scor)

# 3. Find the highest and lowest score without using max() or min(), use sorted() instead. 
scor=sorted(students, key = lambda x: x[1])
print(f"\nScorul cel mai mic: {scor[0]}")
print(f"Scorul cel mai mare: {scor[-1]}")

# 4. Print the class average rounded to 1 decimal place. 
suma = 0
for nume, pct in scor:
    suma = suma + pct

media = suma / len(students)
print(f"\nMedia scorurilor este: {round(media,1)}")

# 5. Print ranked list
print("\n5. Ranked List:")

def rank_suffix(n):
    if n == 1:
        return "st"
    elif n == 2:
        return "nd"
    elif n == 3:
        return "rd"
    else:
        return "th"

for i, (name, score) in enumerate(sorted_students, start=1):
    print(f"{i}{rank_suffix(i)}  {name}  {score}")