# ==========================================
#       Password Strength Checker
#       Made by: Hamja
#       Level : Beginner (Cybersecurity)
# ==========================================

def check_common_password(password):
    common_passwords = [
        "123456", "password", "12345678", "qwerty", "123456789",
        "12345", "1234", "111111", "1234567", "dragon",
        "123123", "baseball", "abc123", "football", "monkey",
        "letmein", "shadow", "master", "666666", "qwertyuiop",
        "123321", "mustang", "1234567890", "michael", "654321",
        "superman", "1qaz2wsx", "7777777", "121212", "000000",
        "qazwsx", "123qwe", "killer", "trustno1", "jordan",
        "jennifer", "zxcvbnm", "asdfgh", "hunter", "buster",
        "soccer", "harley", "batman", "andrew", "tigger",
        "sunshine", "iloveyou", "2000", "charlie", "robert"
    ]
    return password.lower() in common_passwords


def analyze_password(password):
    length = len(password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(not char.isalnum() for char in password)

    score = 0
    if length >= 8:
        score += 1
    if length >= 12:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1

    return {
        "length": length,
        "has_upper": has_upper,
        "has_lower": has_lower,
        "has_digit": has_digit,
        "has_special": has_special,
        "score": score
    }


def get_strength(score):
    if score <= 2:
        return "WEAK ⚠️"
    elif score <= 4:
        return "MEDIUM ⚡"
    else:
        return "STRONG 💪"


def give_suggestions(result):
    suggestions = []

    if result["length"] < 8:
        suggestions.append("→ পাসওয়ার্ড কমপক্ষে ৮ অক্ষরের হতে হবে")
    if result["length"] < 12:
        suggestions.append("→ আরও ভালো হয় যদি ১২ বা তার বেশি অক্ষর হয়")
    if not result["has_upper"]:
        suggestions.append("→ কমপক্ষে ১টা বড় হাতের অক্ষর (A-Z) যোগ করো")
    if not result["has_lower"]:
        suggestions.append("→ কমপক্ষে ১টা ছোট হাতের অক্ষর (a-z) যোগ করো")
    if not result["has_digit"]:
        suggestions.append("→ কমপক্ষে ১টা সংখ্যা (0-9) যোগ করো")
    if not result["has_special"]:
        suggestions.append("→ কমপক্ষে ১টা স্পেশাল ক্যারেক্টার (!@#$%^&*) যোগ করো")

    return suggestions


# ========== Main Program ==========
print("=" * 45)
print("      Password Strength Checker")
print("           by Hamja")
print("=" * 45)

password = input("\nতোমার পাসওয়ার্ড লিখো: ")

# Common password চেক
if check_common_password(password):
    print("\n⚠️  সতর্কতা: এটা খুব কমন পাসওয়ার্ড!")
    print("   এটা খুব সহজে হ্যাক হয়ে যেতে পারে।\n")

# পাসওয়ার্ড এনালাইসিস
result = analyze_password(password)
strength = get_strength(result["score"])

print("\n---------- বিশ্লেষণ ----------")
print(f"দৈর্ঘ্য           : {result['length']} অক্ষর")
print(f"বড় হাতের অক্ষর   : {'✓ আছে' if result['has_upper'] else '✗ নেই'}")
print(f"ছোট হাতের অক্ষর  : {'✓ আছে' if result['has_lower'] else '✗ নেই'}")
print(f"সংখ্যা            : {'✓ আছে' if result['has_digit'] else '✗ নেই'}")
print(f"স্পেশাল ক্যারেক্টার: {'✓ আছে' if result['has_special'] else '✗ নেই'}")

print("\n---------- ফলাফল ----------")
print(f"পাসওয়ার্ডের শক্তি : {strength}")
print(f"স্কোর             : {result['score']}/6")

# সাজেশন
suggestions = give_suggestions(result)
if suggestions:
    print("\n---------- উন্নতির পরামর্শ ----------")
    for s in suggestions:
        print(s)
else:
    print("\n✅ অসাধারণ! তোমার পাসওয়ার্ড খুবই শক্তিশালী।")

print("\n" + "=" * 45)
