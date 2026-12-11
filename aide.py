import time


''' u souligné : Shift + ctrl + u'''

print("└──────>")

plein = '█'
vide ='░'
total = 20
for i in range (total + 1) :
	
	po = int((i / total)*100)
	
	barre = (plein *i) +(vide * (total - i))
	
	
	print(f"{barre}{po}%",end="\r",flush=True)

	time.sleep(1)

'''mouf'''
