# #Find the closet points  from the lists
#  #"""list= [{"1": {"x": 0.0, "y": 0.0}},
#   #     {"2": {"x": 3.0, "y": 4.0}},
#    #    {"3": {"x": 3.0, "y": 0.0}},
#     #   {"4": {"x": 5.0, "y": 5.0}}] """


# numbers = [1, 2, 3, 4, 5]
# doubled = list(map(lambda x: x * 2, numbers))
# print(doubled)

def process_numbers(items):
    processed_list =[]
    for i in items:
        try:
            j = int(i) *2
            processed_list.append(j)

        except:
            print("error message")
    return processed_list


print(process_numbers([2, "4", "abc", 6, None]))