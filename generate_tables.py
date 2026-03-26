import os,shutil

# delete the tables folder if it already exists
if os.path.exists("tables"):
    shutil.rmtree("tables")

# create a new tables folder
os.makedirs("tables")
def generatetable(n):
    tablestring = ""
    for i in range(1,11):
        tablestring+=f'{n}x{i}={n*i}\n'
    with open(f'tables/table{n}.txt','w') as f:
        f.write(tablestring)
        
n=int(input("Enter the number of tables you want to generate: "))
for i in range(1,n+1):
    generatetable(i)

