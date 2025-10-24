"""



"""


def main():
	
	encoded_word = "WBLARF8TTS"
	#encoded_word = "L8KAOUL"
	#encoded_word = "E8N8N8"
	#encoded_word = "8TRA8DY T8LA"
	#encoded_word = "8TT LHA TILLTA LIMAS"	
	#encoded_word = "LHA GRAAN FIATD GTA8MS IN LHA W8RM SUNEABMS"
	#encoded_word = "TONG T8E T8CKS L8SLY L8CO LIMA 8L TA8SL T8LATY"
	
	
	
	#encoded_word = "UUHO"  		#Used for Bonus
	#encoded_word = "EOUUUUOUU" 	#Used for Bonus
	
	print(DecodeWord(encoded_word))






def DecodeWord(encoded_word):
	decoded_word = ""
	#Your code goes here.
	for letter in encoded_word:
		if letter=="T":
			decoded_word+="L"
		elif letter=="L":
			decoded_word+="T"
		elif letter=="A":
			decoded_word+="3"
		elif letter=="A":
			decoded_word+="Q"
		elif letter=="E":
			decoded_word+="A"
		elif letter=="B":
			decoded_word+="V"
		else:
			decoded_word+=letter 
	return decoded_word



#This code triggers the main to run
#we'll talk about this more in chapters 6,7, & 8.	
if __name__ == "__main__":
	main()
