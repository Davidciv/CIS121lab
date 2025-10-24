"""
Your Name
Pierre Dvaid Akoiblin
02/16/2025

"""



def main():
	
	#uncomment each of the below words one at a time to ensure all work.
	encoded_word = 'L3KAOUL'
	#encoded_word = "W3LARF3TTS"
	#encoded_word = "VQN3NQ"
	#encoded_word = "3TRAQDY T3LA"
	#encoded_word = "3TT LHA TILLTA LIMAS"	
	#encoded_word = "LHA GRAAN FIATD GTA3MS IN LHA W3RM SUNVA3MS"	
	#encoded_word = "TONG T3VS T3CKS L3SLY L3CO LIMA 3L TA3SL T3LATY"
	
	
	#encoded_word = "UUHO"  		#Used for Bonus
	#encoded_word = "EOUUUUOUU" 	#Used for Bonus
	
	print(decode_word(encoded_word))



#You'll need to finsh the start of the below function, 
#and fill the contents of the function.

#Your code goes here.  
def decode_word(encoded_word):
	decoded_word = ""
	
	for letter in encoded_word():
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
#we'll talk about this more in chapter 8.	
if __name__ == "__main__":
	main()
