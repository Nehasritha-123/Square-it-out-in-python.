start = int(input("Enter start number: "))
end = int(input("Enter end number: "))
if start > end:
    start, end = end, start

even_squares = []
odd_squares = []

for num in range(start, end + 1):
    square = num * num
    
    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)

print("Even squares:", even_squares)
print("Odd squares:", odd_squares)