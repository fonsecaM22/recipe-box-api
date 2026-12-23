from werkzeug.security import generate_password_hash, check_password_hash

password = "SecretPassword123" # demo password, NOT a real one

#create a hash to "store" instead of the real password
stored_hash = generate_password_hash(password, method='pbkdf2:sha256')

print("Stored hash:", stored_hash)

#pretend login: user types a password to log in
candidate_ok = "SecretPassword123" # correct password
candidate_bad = "WrongPassword456" # incorrect password 

print("\nCorrect password matches?", check_password_hash(stored_hash, candidate_ok))
print("Incorrect password matches?", check_password_hash(stored_hash, candidate_bad))

