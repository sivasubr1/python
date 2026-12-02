input = "ABCDE"
numRows = 2

output = [[' ' for _ in range(len(input))] for _ in range(len(input))]

direction = 'down'
row = col = 0

for c in input:
    output[row][col] = c
    if direction == 'down':
        row += 1
        if row >= numRows:
            direction = 'diagonal'
            row -= 2
            col += 1
            if row == 0:
                direction = 'down'
            continue

    if direction == 'diagonal':
        row -= 1
        col += 1
        if row == 0:
            direction = 'down'


outstr = ''

for row in output:
    for c in row:
        if c != ' ':
            outstr += c

print(outstr)


