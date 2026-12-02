# how far will the current program take it?
# robot starts at a red waypoint
# the puzzel input tells the robot the color of the waypoint to go to next
# if the robot were at a red waypoint, and instruction of o would cause it to travel a distance of 1 (to the waypoint directly infront of it, since o = orange)
# while an instructino of r would cause it to travel a distance of 6 before it found the next red waypoint

# we hypothetically start at a red waypoint of a continual loop of roygbvroygbv

distance = 0
# treat the spot as a position, repeating 0 -> 5
position = 0
r = 0
o = 1
y = 2
g = 3
b = 4
v = 5


#i did this at 1am with minimal brain power, dont ask why i did nested switch cases LMAO
# with open("input", "r", encoding="utf-8") as file:
#     content = file.read()
#     for char in content:
#         match char:
#             case "r":
#                 match position:
#                     case 0:
#                         position = r
#                         distance += 6

#                     case 1:
#                         position = r
#                         distance += 5

#                     case 2:
#                         position = r
#                         distance += 4

#                     case 3:
#                         position = r
#                         distance += 3

#                     case 4:
#                         position = r
#                         distance += 2

#                     case 5:
#                         position = r
#                         distance += 1


#             case "o":
#                 match position:
#                     case 0:
#                         position = o
#                         distance += 1

#                     case 1:
#                         position = o
#                         distance += 6

#                     case 2:
#                         position = o
#                         distance += 5

#                     case 3:
#                         position = o
#                         distance += 4

#                     case 4:
#                         position = o
#                         distance += 3

#                     case 5:
#                         position = o
#                         distance += 2              
#             case "y":
#                 match position:
#                     case 0:
#                         position = y
#                         distance += 2

#                     case 1:
#                         position = y
#                         distance += 1

#                     case 2:
#                         position = y
#                         distance += 6
#                     case 3:
#                         position = y
#                         distance += 5
#                     case 4:
#                         position = y
#                         distance += 4
#                     case 5:
#                         position = y
#                         distance += 3
#             case "g":
#                match position:
#                     case 0:
#                         position = g
#                         distance += 3
#                     case 1:
#                         position = g
#                         distance += 2
#                     case 2:
#                         position = g
#                         distance += 1
#                     case 3:
#                         position = g
#                         distance += 6
#                     case 4:
#                         position = g
#                         distance += 5
#                     case 5:
#                         position = g
#                         distance += 4
#             case "b":
#                 match position:
#                     case 0:
#                         position = b
#                         distance += 4
#                     case 1:
#                         position = b
#                         distance += 3
#                     case 2:
#                         position = b
#                         distance += 2
#                     case 3:
#                         position = b
#                         distance += 1
#                     case 4:
#                         position = b

#                         distance += 6
#                     case 5:
#                         position = b
#                         distance += 5
#             case "v":
#                 match position:
#                     case 0:
#                         position = v
#                         distance += 5
#                     case 1:
#                         position = v
#                         distance += 4
#                     case 2:
#                         position = v
#                         distance += 3
#                     case 3:
#                         position = v
#                         distance += 2
#                     case 4:
#                         position = v
#                         distance += 1
#                     case 5:
#                         position = v
#                         distance += 6
# print(distance)


#second part of the puzzle is making it so that each instruction makes the
#robot go the max possible distance. So given the program, we should simply
#re arrange the letters to be grouped as (r) (v) (b) (g) (y) (o)
# and then run the same operation as above to get the distance.

order = "rvbgyo"

# maps each character to its position in a dictionary {'r': 0, 'v': 1} etc
rank = {ch: i for i, ch in enumerate(order)}

with open("input", "r", encoding="utf-8") as file:
    cont = file.read()
    #sorted() sorts the characters by the above "rank" number, rather than alphabetical order.
    #the lambda function just returns the rank of the character we're currently on, to put the
    #"content" back together.
    content = "".join(sorted(cont, key=lambda ch: rank.get(ch, len(order))))
    
    for char in content:
        match char:
            case "r":
                match position:
                    case 0:
                        position = r
                        distance += 6

                    case 1:
                        position = r
                        distance += 5

                    case 2:
                        position = r
                        distance += 4

                    case 3:
                        position = r
                        distance += 3

                    case 4:
                        position = r
                        distance += 2

                    case 5:
                        position = r
                        distance += 1


            case "o":
                match position:
                    case 0:
                        position = o
                        distance += 1

                    case 1:
                        position = o
                        distance += 6

                    case 2:
                        position = o
                        distance += 5

                    case 3:
                        position = o
                        distance += 4

                    case 4:
                        position = o
                        distance += 3

                    case 5:
                        position = o
                        distance += 2              
            case "y":
                match position:
                    case 0:
                        position = y
                        distance += 2

                    case 1:
                        position = y
                        distance += 1

                    case 2:
                        position = y
                        distance += 6
                    case 3:
                        position = y
                        distance += 5
                    case 4:
                        position = y
                        distance += 4
                    case 5:
                        position = y
                        distance += 3
            case "g":
               match position:
                    case 0:
                        position = g
                        distance += 3
                    case 1:
                        position = g
                        distance += 2
                    case 2:
                        position = g
                        distance += 1
                    case 3:
                        position = g
                        distance += 6
                    case 4:
                        position = g
                        distance += 5
                    case 5:
                        position = g
                        distance += 4
            case "b":
                match position:
                    case 0:
                        position = b
                        distance += 4
                    case 1:
                        position = b
                        distance += 3
                    case 2:
                        position = b
                        distance += 2
                    case 3:
                        position = b
                        distance += 1
                    case 4:
                        position = b

                        distance += 6
                    case 5:
                        position = b
                        distance += 5
            case "v":
                match position:
                    case 0:
                        position = v
                        distance += 5
                    case 1:
                        position = v
                        distance += 4
                    case 2:
                        position = v
                        distance += 3
                    case 3:
                        position = v
                        distance += 2
                    case 4:
                        position = v
                        distance += 1
                    case 5:
                        position = v
                        distance += 6
print("max distance:")
print(distance)
