import sys

verfuegbar=[1.6,4,5] #Liste der verfügbaren Balken (Einfachnennung, z.B. [3,5,7])
ziel=[3.5,1.6,1.6,1.6,1.6] #Liste der gewollten Längen (Mehrfachnennung, z.B. [4,4,4,3,3])

beste_option=None
optionen=[]

#Überprüfen, dass auch der längste Balken gekauft werden kann
if max(ziel)>max(verfuegbar):
	print("Das ist nicht möglich.")
	sys.exit()

"""
Finden aller Kaufoptionen, die lang genug, aber nicht völlig übertrieben sind
Die Anzahl der zu kaufenden Balken, ist auf keinen Fall größer als die der zu verwendenden
"""
def optionen_finden(opt):
	if sum(opt)>=sum(ziel) and max(opt)>=max(ziel):
		optionen.append(opt.copy())

	#das zweite Argument, kommt mir etwas komisch vor
	if len(opt)<len(ziel) and sum(opt)<sum(ziel):
		for v in verfuegbar:
			opt.append(v)
			optionen_finden(opt)
			opt.pop()

#bestimmt den minimalen verschnitt, für eine option
def verschnitt(ziel, option):
	min_verschnitt=999_999_999

	if len(ziel)==0:
		vs=sum(option)
		if vs<min_verschnitt:
			min_verschnitt=vs
		#print(verschnitt)

	for i in range(len(option)):
		if len(ziel)>0:
			if option[i]>=ziel[0]:
				option[i]-=ziel[0]
				v=verschnitt(ziel[1:],option)
				if v<min_verschnitt:
					min_verschnitt=v
				option[i]+=ziel[0]

	return min_verschnitt


optionen_finden([])
print("Alle möglichen Optionen wurden gefunden")
#print("Es gibt",len(optionen),"Optionen.")
#print()
#print(optionen)
print()

print("Berechne Verschnitt für jede Option...")

mvs=999_999_999
for o in optionen:
	if sum(o)<=sum(ziel)+mvs:
		v=verschnitt(ziel,o)
		if v<mvs:
			mvs=v
			beste_option=o

print()
print("Beste Option:",beste_option,"mit Verschnitt:",mvs,".")


