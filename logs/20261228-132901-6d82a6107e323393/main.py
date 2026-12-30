import ast
x = ast.literal_eval(input())
chan = [i for i in x if i%2==0]
le = [j for j in x if j%2!=0]
chan.sort()
le.sort(reverse=True)
print(chan+le)