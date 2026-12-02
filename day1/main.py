# i could use a map to push each newly encountered number (key) into, if the value is already in the map, add 1 to its value
import heapq

scores = {}

with open("input", "r", encoding="utf-8") as file:
    for line in file:
        number = int(line)
        #scores[line]
        clean_line = line.rstrip("\n")
        if number in scores:
            value = scores.get(number)
            scores[number] = value + 1
        else:
            scores[number] = 1

#print(scores)

top_n = heapq.nlargest(3, scores, key=scores.get)
small_n = heapq.nsmallest(3, scores, key=scores.get)
print(top_n)
print(top_n[0] * top_n[1] * top_n[2])
print((small_n[0] * small_n[1] * small_n[2]))
#print(top_n[0] * top_n[1] * top_n[2])
