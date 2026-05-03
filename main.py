from zxcvbn import zxcvbn
def password_check(password):
    pas = zxcvbn(password)
    guess = pas['guesses']
    if guess:
        print(f'\nAttempts to crack: {guess}')
    warn = pas['feedback']['warning']
    if warn:
        print(f"Warning: {warn}")
    suggestions = pas['feedback']['suggestions']
    if suggestions:
        print(f"Suggestions: {suggestions}")
    password = pas['password']
    if password:
        print(f"Password: {password}")
    limit_web = pas['crack_times_seconds']['online_throttling_100_per_hour'] #web which ratelimit
    if limit_web:
        print(f"Slow Site (rate limited): {int(limit_web)} seconds")
    nolimit_web =pas['crack_times_display']['online_no_throttling_10_per_second']
    if nolimit_web:
        print(f"Normal Site (no rate limit): {nolimit_web}")
    weak_pc = pas['crack_times_display']['offline_slow_hashing_1e4_per_second']
    if weak_pc:
        print(f"Normal PC (slow attempts): {weak_pc}")

    strong_pc = pas['crack_times_display']['offline_fast_hashing_1e10_per_second']
    if strong_pc:
        print(f"Good PC (fast attempts): {strong_pc}")
    return {
        'guess': guess,
        'warn': pas['feedback'].get('warning', None),
        'suggestions': pas['feedback'].get('suggestions', None),
        'password': pas['password'],
        'limit_web': int(limit_web),
        'nolimit_web': nolimit_web,
        'weak_pc': weak_pc,
        'strong_pc': strong_pc,
    }
#USAGE -> JUST CALL THE FUNCTION WITH PASSWORD PARAMETER AND THATS IT!: 
#password_check('general usage stuff') no need to print cuzz the function already contain print statements.
