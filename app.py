num = int(input("अंक टाका: "))

original = num
reverse = 0

while num > 0:
    digit = num % 10          # शेवटचा अंक काढा
    reverse = reverse * 10 + digit   # reverse मध्ये जोडा
    num = num // 10           # शेवटचा अंक काढून टाका

if original == reverse:
    print(original, "हा Palindrome आहे")
else:
    print(original, "हा Palindrome नाही")
