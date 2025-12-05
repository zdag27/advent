#/bin/python3
import os

read_file = open("./input.txt", "r")
lines = read_file.readlines()
currentPosition = 50
numberOfZeroes = 0
for line in lines:
    isRight = line[0] == "R"
    steps = int(line[1:])
    if isRight:
        currentPosition += steps
    else:
        currentPosition -= steps
    currentPosition = currentPosition % 100
    if currentPosition == 0:
        numberOfZeroes += 1
read_file.close()
print(numberOfZeroes)