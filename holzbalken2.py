#Hier oben die nötigen Zahlenwerte eingeben
optionen=[4,5,31] #zur Verfügung stehende Balkenlängen (Einfachnennung!)
ziel=[6,17,1,1,1,1,5] #gewünschte Balken (Mehrfachnennung, falls mehrere gewünscht sind)

#Globale Variablen
kleinster_verschnitt=1_000_000 #kleinster Verschnitt ist noch nicht gefunden und deshalb erstmal sehr pessimistisch gesehen 
beste_option=None #eine gute Option hat man auch noch nicht gefunden

"""
Erklärung der folgenden rekursiven Funktion:
ziel=Balken, die noch herzustellen sind; am Anfang: ziel von oben
rest=Reststücke, die man herumliegen hat; am Anfang: [] (leer)
o=Balken, die man bisher eingekauft hat; am Anfang: [] (leer)
Pro Durchlauf, wird ein Balken aus ziel entfernt (zugeschnitten).
Das bedeutet, dass irgendein Rest entsteht und man womöglich etwas nachkaufen muss.
Dann wird die Funktion, mit dem verkleinerten ziel array erneut durchgeführt, bis ziel leer ist,
und man am Ende des Baumdiagramms angekommen ist.
"""
def verschnitt(ziel, rest, o):
	global kleinster_verschnitt #importieren globaler Variablen
	global beste_option
	global optionen
	global optimum

	if len(ziel)==0: #wenn man am Boden der Rekursion angekommen ist
		if sum(rest)<kleinster_verschnitt and len(o)>0: #das was übrig geblieben ist, ist kleiner als das bisherige Optimum
			kleinster_verschnitt=sum(rest)
			beste_option=o.copy() #Speichern der Einkaufslist in globaler Variable, um danach noch Zugriff zu haben
	elif kleinster_verschnitt != 0: #es sind noch Balken zu schneiden, und noch keine optimale Lösug wurde gefunden
		for i in range(len(rest)): #zuerst schauen was im Rest ist
			if rest[i]>=ziel[0]: #wenn da was längeres ist
				restc=rest.copy()
				restc[i]-=ziel[0] #das entsprechende Stück abschneiden
				verschnitt(ziel[1:],restc,o) #weiter gehts, mit einem zu schneidenden Balken weniger
		for i in range(len(optionen)): #danach noch testen, ob man vielleicht doch einen neuen Balken kaufen sollte
			if optionen[i]>=ziel[0]: #wenn da was längeres ist
				o.append(optionen[i]) #den zur Liste der Kaufoptionen hinzufügen
				restc=rest.copy()
				restc.append(optionen[i]-ziel[0]) #das entsprechende Stück abschneiden
				verschnitt(ziel[1:],restc,o) #weiter gehts
				o.pop() #für den nächsten Durchlauf der Schleife, den hinzugefügten Balken wieder von den Kaufoptionen entfernen

verschnitt(ziel,[],[]) #am Anfang hat man noch keinen Rest und auch noch nichts eingekauft

#Ausgabe der Ergebnisse
if beste_option==None:
	print("Es wurde keine Lösung gefunden.")
	print("Bitte überprüfen Sie Ihre Eingaben auf Umsetzbarkeit.")
else:
	print("Diese Balken sollten gekauft werden:",beste_option)
	print("Das bedeutet einen Verschnitt von",kleinster_verschnitt)