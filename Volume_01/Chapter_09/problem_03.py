# From an e-mail address, extract the username and the domain.

email = input("Enter email : ")

component = email.split("@")
username = component[0]
domain   = component[1]

print(f"Username : {username} \nDomain   : {domain}")