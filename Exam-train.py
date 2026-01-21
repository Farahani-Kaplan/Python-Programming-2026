def train_id_check(train_id):
 # NRLON23I
    validOperators =  ['NR', 'EU', 'MT']
    operator =  train_id[0:2]
    station = train_id[2:5]
    hour = train_id[5:7]

    if len(train_id) != 8:

        print(f"{train_id}, Incorrect length.")

    elif operator not in validOperators:

        print(f"{train_id}, Incorrect Operator.")
    
    elif not station.isalpha():
        print(f"{train_id}, Invalid station code: It should contain only alphabetic characters.")

    elif not hour.isdigit() or int(hour) not in range(0, 24):

        print(f"{train_id}, Invalid Time.")

    elif train_id[-1] not in ["I", "O"]:

        print(f"{train_id}, Invalid Direction")

    else:

        arr_dep = "departing from"
        if train_id[-1] == "I":
            arr_dep = "arriving at"

        output = operator + " Train " +  arr_dep + " Station: "+ station + " at " + hour + ":00"
        print(output)

train_id_check("EUCDG22O")  # "EuroExpress train departing from CDG at 22:00"
train_id_check("NRMAN05I")  # "National Rail train arriving at MAN at 05:00"
train_id_check("NRLON88O")  # Invalid departure hour
train_id_check("XYNYC12I")  # Invalid operator
train_id_check("MTBOS10X")  # Invalid direction
example = input("Enter a Train ID: ")
train_id_check(example)