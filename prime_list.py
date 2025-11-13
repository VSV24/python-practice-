prime_list=[]
a=int(input("enter index 1:"))
b=int(input("enter index 2:"))
def prime(num):
  for i in range(num):
    if i<=1 :
      prime_list.append(i)
    if i>1:
      if i%2==0:
        continue
      else:
        prime_list.append(i)

  return prime_list

prime(100) 

question=((prime_list[a]*prime_list[b])-1)
print("multipying both index's and subtreacting 1:",question)
print(prime(100)) 