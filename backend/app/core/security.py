from pwdlib import PasswordHash


passwords_hash = PasswordHash.recommended() #ARGON2 hashing 

def hash_password(password:str) -> str:
    return passwords_hash.hash(password)


