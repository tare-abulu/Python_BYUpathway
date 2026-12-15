#Open the file
with open("CSE110/working_with_files/web_traffic.csv") as web_files:
    total_time = 0
    #Read through the file line by line
    for line in web_files:
        #print(line)

        #Split the line into parts
        parts = line.split(",")
        #print(parts)

        #Store each part into a seperate variable
        page = parts[0].strip()
        time = float(parts[1].strip())
        referring_page = parts[2].strip()

        total_time += time

        #Print the result
        print(f"Page '{page}' referred by '{referring_page}' was visted for {time} seconds")
        #print()
    print(f"The total time was {total_time}.")