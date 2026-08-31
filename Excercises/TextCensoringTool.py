text = input("Enter the text: ")
censor_word = input("Enter word to censor: ")


censored_word = censor_word[0] + "*" * (len(censor_word)-1)

start_index = text.find(censor_word)
end_index = len(censor_word)



new_text = text[:start_index] + censored_word + text[start_index + end_index:]

print("Censored text: ", new_text)
