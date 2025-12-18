import hashlib


def crack_sha1_hash(hash, use_salts=False):
    # Load password list
    try:
        with open("top-10000-passwords.txt", "r") as f:
            passwords = [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return "PASSWORD NOT IN DATABASE"

    salts = [""]

    # Load salts if enabled
    if use_salts:
        try:
            with open("known-salts.txt", "r") as f:
                salts = [line.strip() for line in f.readlines()]
        except FileNotFoundError:
            return "PASSWORD NOT IN DATABASE"

    # Try cracking
    for password in passwords:
        if not use_salts:
            hashed = hashlib.sha1(password.encode()).hexdigest()
            if hashed == hash:
                return password
        else:
            for salt in salts:
                # prepend salt
                hashed = hashlib.sha1((salt + password).encode()).hexdigest()
                if hashed == hash:
                    return password

                # append salt
                hashed = hashlib.sha1((password + salt).encode()).hexdigest()
                if hashed == hash:
                    return password

    return "PASSWORD NOT IN DATABASE"
