n = int(input())

nominals = [64, 32, 16, 8, 4, 2, 1]

for note in nominals:
    count = n // note
    
    if count > 0:
        print(f"{count} ({note})")
        
        n = n % note

        