#Add User Option to Check for Specific Country
"""
  Name: Abulu Tare Jennifer
  Purpose: Write a program to read information from a file
"""
with open("CSE110/working_with_files/life-expectancy.csv") as life_data:
    header_row = life_data.readline()

    print()
    year_of_interest = int(input("Enter the year of interest: "))
    
    lowest_year = 1543

    while(year_of_interest < lowest_year):
        print(f"Invalid year, the database is from {lowest_year}")
        year_of_interest = int(input("Enter the year of interest: "))

    country_of_interest = input(f"Do you want to check for a country of interest from {year_of_interest}: ")

    

    
    countries = []
    
    country_found_for_year = False
    
    overall_max = 0
    overall_min = 200

    max_year_life = 0
    min_year_life = 200
    
    total_country = 0
    total_life_sum = 0
    total_life_sum = float(total_life_sum)

    num_of_year_interest = 0
    num_of_year_interest = float(num_of_year_interest)

    country_life = 0

    

    for info in life_data:
        data_split = info.strip().split(",")
        country = data_split[0]
        year = int(data_split[2])
        life_expectancy = float(data_split[3])

        countries.append(country.lower())
        

        total_country += 1
        
        if life_expectancy > overall_max:
            max_country = data_split[0]
            year = int(data_split[2])
            overall_max = life_expectancy
            
        if life_expectancy < overall_min:
             min_country = data_split[0]
             min_year = int(data_split[2])
             overall_min = life_expectancy

        if year_of_interest == year:
            total_life_sum += life_expectancy
            num_of_year_interest += 1
            if life_expectancy > max_year_life:
                max_year_country = data_split[0]
                max_year = data_split[2]
                max_year_life = life_expectancy
            if life_expectancy < min_year_life:
                min_year_country = data_split[0]
                min_year = data_split[2]
                min_year_life = life_expectancy
            if country_of_interest.strip().lower() == country.lower():
                country_life = life_expectancy
                country_found_for_year = True

                


    """if year_of_interest > year:  
            print(f"We have the following years {year}")
        if lowest_year == year:
            print(f"Valid lowesr year, {lowest_year}")
        if year < lowest_year:
            print(f"Lowest year is actually {year}")"""
        
    average = total_life_sum / num_of_year_interest
       
    print(f"The overall max life expectancy is: {overall_max} from {max_country} in {year} ")
    print(f"The overall min life expectancy is: {overall_min} from {min_country} in {min_year} ")
    print()  

    print(f"For the year {year_of_interest}: ")
    print(f"The average life expectancy across all countries was {average:.2f}")
    print(f"The max life expectancy was in {max_year_country} with {max_year_life}")
    print(f"The min life expectancy was in {min_year_country} with {min_year_life}")
    print()

    if country_found_for_year:
        print("Country found in data base.")
        print()
        print(f"In the year {year_of_interest}, the country {country_of_interest.capitalize()}:")
        print(f"{country_of_interest.capitalize()} had {country_life} years life expectancy")
    else:  
        print("Not data found for {country_of_interest} in the year of interest.")

    



    print()
    print(lowest_year)
    print(total_country)
    print(total_life_sum)
    print(num_of_year_interest)
    print(f"{average:.2f}")
    #print(data_split)
        #if country_of_interest.lower() == data_split[0].lower():
            #print(data_split)
        #print(data_split)