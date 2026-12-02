s = input()
s = s.lower()
s = "".join(ch for ch in s if ch.isalnum())
rev = s[::-1]

if s == rev:
    print("palindrome")
else:
    print("not palindrome")
