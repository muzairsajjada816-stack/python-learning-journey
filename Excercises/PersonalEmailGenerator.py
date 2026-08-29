email_name = input("Enter your email name: ")
cleaned_name = email_name.replace("."," ")
first_name = cleaned_name[:cleaned_name.find(" ")]
last_name = cleaned_name[cleaned_name.find(" ")+1:]
formatted_name = first_name[0].upper() + first_name[1:] + (" " + last_name[0].upper() + last_name[1:])
full_email_address = email_name + "@gmail.com"
email_template = f"""
Dear {formatted_name},
Your complete email address is \n{full_email_address}.
Best regards,
"""
print(email_template)