from werkzeug.security import generate_password_hash

password = input("Password to hash: ")
print(generate_password_hash(password, method='pbkdf2:sha256'))