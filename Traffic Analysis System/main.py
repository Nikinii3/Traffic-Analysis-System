#Author:M.M.N.Mihisarani
#Date:28.11.2024
#Student ID:20232393 / w2121916

import tkinter as tk
from tkinter import Canvas


# Task A: Input Validation

def leap_year(year): #if the year is a leap year 
    return (year % 4 == 0 and year % 100 !=0) or (year % 400 ==0)

def validate_date_input():
    
    #get days of the month in a year, inside a dictionary
    days_of_month = {
        1:31 , 2:28 ,3:31, 4:30 ,5:31, 6:30, 7:31 , 8:31, 9:30, 10:31, 11:30, 12:31
            }
    #call while true with exceptional handling to get the formatted date with ranges
    while True:
        try:
            day = int(input("Please entet the day of the survey in the format DD:"))
            if 1 <= day <= 31 :
                break
            else:
                print("Out of range - value must be in the range 1 and 31.")
        except ValueError:
            print("Integer required!")


    #call while true with exceptional handling to get the formatted month with ranges
    while True:
        try:
            month = int(input("Please enter the month of the survey in the format MM:"))
            if 1 <= month <= 12:
                break
            else:
                print("Out of range - value must be in the range 1 and 12.")
        except ValueError:
            print("Integer required!")

    #call while true with exceptional handling to get the formatted year with ranges
    
    while True:
        try:
            year = int(input("Please enter the year of the survey in the format YYYY:"))
            if  2000 <= year <= 2024:
                break
            else:
                print("Out of range - value must be in the range 2000 and 2024.")
        except ValueError:
            print("Integer required!")
    
    #if february ends with 29 (when its a leap year)
    if month == 2 and leap_year(year):
        days_of_month[2] = 29
    
    #if user input a date in a month, outof range
    if day > days_of_month[month]:
        print(f" The date {day:02d}{month:02d}{year}is not valid for the given month.") #Display a meessage
        return validate_date_input()
            
    return f"traffic_data{day:02d}{month:02d}{year}.csv"

          

def validate_continue_input():
    """
    Prompts the user to decide whether to load another dataset:
    - Validates "Y" or "N" input
    """
    while True:
        user_input = input("Do you want to select another data file for a different date?(Y/N) >").upper() #Getting user input to select another file after entering a file name by using dd:mm:yyyy format
        if user_input in ["Y", "N"]:
            return user_input
        print("Invalid input. Please enter 'Y' or 'N'.") # print invalid  adn return again to the user input, if user input irrelevent input


# Task B: Processed Outcomes
def process_csv_data(file_path):
    """
    Processes the CSV data for the selected date and extracts outcomes.
    """
    outcomes = {
        "selected_file": file_path,
        "total_vehicles": 0,
        "total_trucks": 0,
        "total_electric_vehicles": 0,
        "two_wheeled_vehicles": 0,
        "northbound_buses": 0,
        "no_turns": 0,
        "percentage_trucks": 0,
        "average_bicycles_per_hour": 0,
        "over_speed_limit": 0,
        "elm_vehicles": 0,
        "hanley_vehicles": 0,
        "scooter_percentage": 0,
        "peak_hour": "",
        "peak_hour_count": 0,
        "rain_hours": 0,
    }

    hourly_counts = {} #ditctionay to count vehicles hourly 
    scooter_count = 0 #to get the scooter count seperately
    bike_count = 0 #to get the bike count seperately
    bike_hours = set() #to track the bike hours
    rain_hour_tracker = set() # to track the rain hours
    
    hourly_counts_elm = {} #dictionary to track the vehicle counts per hour passing the elm junction
    hourly_counts_hanley = {} #dictionary to track the vehicle counts per hour passing the hanley junction

    try:
        with open(file_path, "r") as file: #use open file to open respective csv file 
            # Read the headers
            headers = file.readline().strip().split(",")

        
            for line in file:
                values = line.strip().split(",")
                row = dict(zip(headers, values))

                #logic to get the total vehicles
                hour = row["timeOfDay"].split(":")[0].strip()
                outcomes["total_vehicles"] += 1

                #logic to get the total trucks
                if row["VehicleType"].strip().lower() == "truck":
                    outcomes["total_trucks"] += 1

                #logic to get the electri vehicles
                if row["elctricHybrid"].strip().lower() == "true":
                    outcomes["total_electric_vehicles"] += 1

                # logic to get the 2 wheeled vehicles
                vehicle_type = row["VehicleType"].strip().lower()
                if vehicle_type in {"bicycle", "motorcycle", "scooter"}:
                    outcomes["two_wheeled_vehicles"] += 1

                #logic to get scooter hours
                if vehicle_type == "bicycle":
                    bike_count += 1
                    hour = row["timeOfDay"].split(":")[0].strip()
                    if hour.isdigit():
                        bike_hours.add(hour)

                #logic to get the northbound busses of Elm avenue
                if row["JunctionName"].strip() == "Elm Avenue/Rabbit Road":
                    if row["VehicleType"].strip().lower() == "buss" and row["travel_Direction_out"].strip().upper() == "N":
                        outcomes["northbound_buses"] += 1

                #Logic to get the vehicles with no turns
                if row["travel_Direction_in"] == row["travel_Direction_out"]:
                    outcomes["no_turns"] += 1

                #logic to get the over speed vehicles
                if int(row["VehicleSpeed"]) > int(row["JunctionSpeedLimit"]):
                    outcomes["over_speed_limit"] += 1

                #logic to get the vehicle passed Elm Avenue
                if row["JunctionName"].strip() == "Elm Avenue/Rabbit Road":
                    outcomes["elm_vehicles"] += 1
                    if vehicle_type == "scooter": #logic to count the scooter passing the Elm avenue
                        scooter_count += 1

                
                if row["JunctionName"].strip() == "Hanley Highway/Westway":
                    outcomes["hanley_vehicles"] += 1
                    hour = row["timeOfDay"].split(":")[0]
                    hourly_counts[hour] = hourly_counts.get(hour, 0) + 1

                #logic to get the rain hours
                weather = row["Weather_Conditions"].strip().lower()
                if weather in {"rain", "heavy rain", "light rain"}:
                    hour = row["timeOfDay"].split(":")[0]
                    rain_hour_tracker.add(hour)
                    
                
                #Logic to get the hourly counts for histogram
                if row ["JunctionName"].strip() == "Elm Avenue/Rabbit Road":
                    hourly_counts_elm[hour] = hourly_counts_elm.get(hour,0) +1
                    
                if row ["JunctionName"].strip() == "Hanley Highway/Westway":
                    hourly_counts_hanley[hour] = hourly_counts_hanley.get(hour,0) +1

            
            #Logics to get percentages and averages
                    
            #logic to get the avg of trucks
            if outcomes["total_vehicles"] > 0:
                outcomes["percentage_trucks"] = round(
                    (outcomes["total_trucks"] / outcomes["total_vehicles"]) * 100
                )

            #logic to get scooter percentage 
            if outcomes["elm_vehicles"] > 0:
                outcomes["scooter_percentage"] = round(
                    (scooter_count / outcomes["elm_vehicles"]) * 100, 2
                )

            #logic to get the avg of bicycles(bikes-in the specification)
            if bike_hours:
                outcomes["average_bicycles_per_hour"] = round(bike_count / len(bike_hours))

            #logics to get the peak hour and busiest hours for the specific date
            if hourly_counts:
                peak_count = max(hourly_counts.values())
                outcomes["peak_hour_count"] = peak_count
                outcomes["peak_hour"] = ", ".join(
                    f"Between {hour}:00 and {int(hour) + 1}:00"
                    for hour, count in hourly_counts.items()
                    if count == peak_count
                )

            #get the rain hrs
            outcomes["rain_hours"] = len(rain_hour_tracker)


    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return None, None, None  #return None if enterd file is not foun
    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None, None  #return None if any other error occured

    return outcomes, hourly_counts_elm, hourly_counts_hanley



def display_outcomes(outcomes):
    
    print(format_outcomes(outcomes)) #display outcomes


# Task C: Save Results to Text File
def save_results_to_file(outcomes, file_name="results.txt"): # to save outcomes in a text file 

    try:
        formatted_results = format_outcomes(outcomes)
        with open(file_name, mode='a') as file: #open file in append mode 
            file.write(formatted_results + "\n\n") #do write the formatted results to the file
        print(f"Results successfully saved to {file_name}.") #if wrote successfully, print a message
    except Exception as e:
        print(f"Error saving results to file: {e}") #else, print an error message


#function to get 
def format_outcomes(outcomes):
    formatted = [
        "*****************************************",
        "\n",
        f"The name of the selected CSV file: {outcomes['selected_file']}",
        "\n",
        "****************************************",
        "\n",
        f"The total number of vehicles passing through all junctions for the selected date: {outcomes['total_vehicles']}",
        f"The total number of trucks passing through all junctions for the selected date: {outcomes['total_trucks']}",
        f"The total number of electric vehicles passing through all junctions for the selected date: {outcomes['total_electric_vehicles']}",
        f"The number of 'two wheeled' vehicles through all junctions for the date: {outcomes['two_wheeled_vehicles']}",
        f"The total number of buses leaving Elm Avenue/Rabbit Road junction heading north: {outcomes['northbound_buses']}",
        f"The total number of vehicles passing through both junctions without turning left or right: {outcomes['no_turns']}",
        f"The percentage of all vehicles recorded that are Trucks for the selected date: {outcomes['percentage_trucks']}%",
        f"The average number of bicycles per hour for the selected date: {outcomes['average_bicycles_per_hour']}",
        f"The total number of vehicles recorded as over the speed limit for the selected date: {outcomes['over_speed_limit']}",
        f"The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date: {outcomes['elm_vehicles']}",
        f"The total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date: {outcomes['hanley_vehicles']}",
        f"{int(outcomes['scooter_percentage'])}%  percentage of vehicles through Elm Avenue/Rabbit Road that are scooters ",
        f"The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway: {outcomes['peak_hour_count']}",
        f"The time or times of the peak (busiest) traffic hour on Hanley Highway/Westway: {outcomes['peak_hour']}",
        f"The total number of hours of rain on the selected date: {outcomes['rain_hours']}",
        "\n",
        "****************************************",
        "\n"
    ]
    return "\n".join(formatted)

# Task D: Histogram Display

class HistogramApp:
    def __init__(self, hourly_counts_elm , hourly_counts_hanley, date):
        
        #iniatize data for the histogram App with tkinter.
        self.hourly_counts_elm = hourly_counts_elm # Dictionay for hourly counts for Elm Avenue
        self.hourly_counts_hanley = hourly_counts_hanley #Dictionay for hourly counts Hanley Avenue
        self.date = date
        self.root = tk.Tk()
        self.root.title = ("Histogram")
        self.canvas = tk.Canvas(self.root, width= 1200, height = 800, bg = "honeydew")
        self.canvas.pack()
        
        # Will hold the canvas for drawing

    def setup_window(self):
        
        #design  and X and Y axis for the histogram window
        
        #Ttile
        self.canvas.create_text(600,30, text=f"Histogram of vehicles frequancy per Hour ({self.date})" , font = ("Arial", 16, "bold"))
        #for X Axis
        self.canvas.create_line (100, 500, 900, 500, width = 2)
        #for Y Axis
        self.canvas.create_line (100, 500, 100,50, width = 2)
        
        
        # Y - axis labels
        max_count = max(max(self.hourly_counts_elm.values(), default =1),
                        max(self.hourly_counts_hanley.values(), default = 1))
        
        for i in range (11):
            y = 500 - (i *40)
            value = int((max_count /10) * i )
            self.canvas.create_text (80, y, text= str(value),font =("Arial",10) , anchor = tk.E)
    

        # X - axis labels
        for hour in range (24):
            #formattin hours for 2 digits
            hour_str = f"{hour:02}"
            
            #checks both dictionaries have keys for 24 hours
            hourly_counts_elm.setdefault(hour_str, 0)
            hourly_counts_hanley.setdefault(hour_str, 0)

            x = 150 + hour *30
            self.canvas.create_text(x, 520, text=f"{hour:02}", font = ("Arial", 8) , anchor = tk.N)

           
    def add_legend(self): #Adding legends to shoe the difference between two datesets of two junctions
        
        #Legends for Eml Avenue
        self.canvas.create_rectangle(950, 150, 970, 170, fill="lightgreen", outline="grey")
        self.canvas.create_text(980, 160, text="Elm Avenue/Rabbit Road", anchor=tk.W, font=("Arial", 10), fill="black")

        #Legends for Hanley Avenue
        self.canvas.create_rectangle(950, 180, 970, 200, fill="lightcoral", outline="grey")
        self.canvas.create_text(980, 190, text="Hanley Highway/Westway", anchor=tk.W, font=("Arial", 10), fill="black")
    
    def draw_histogram(self):
        
        bar_width =  10
        max_count = max(max(self.hourly_counts_elm.values(), default =1),
                        max(self.hourly_counts_hanley.values(), default = 1))
        
        for hour in range(24):
            x = 150 + hour * 30

            #Getting vehicle counts for the given junctions
            count_elm = self.hourly_counts_elm.get(f"{hour:02}", 0)
            count_hanley = self.hourly_counts_hanley.get(f"{hour:02}", 0)

            #Getting the heightd for 2 datasets
            height_elm = int((count_elm / max_count) * 450)
            height_hanley = int((count_hanley / max_count) * 450)
            

            #Draw the bar in Light green for the Elm Anenue
            self.canvas.create_rectangle(
                x - bar_width, 500, x, 500 - height_elm, fill="lightgreen", outline="black"
            )
            
            #Draw the bar in Lightcoral for the Hanley Highway
            self.canvas.create_rectangle(
                x, 500, x + bar_width, 500 - height_hanley, fill="lightcoral", outline="black"
            )

            #Displaying the vehicle counts top of each bar
            if count_elm > 0:
                self.canvas.create_text(x - bar_width / 2, 500 - height_elm, text=str(count_elm), fill="green", font=("Arial", 7), anchor=tk.S)
            if count_hanley > 0:
                self.canvas.create_text(x + bar_width / 2, 500 - height_hanley, text=str(count_hanley), fill="red", font=("Arial", 7), anchor=tk.S)

       
        #Defining main loop to display the Histogram
        self.root.mainloop()

# Task E: MultiCSVProcessor Integration

class MultiCSVProcessor:
    def __init__(self):
        self.processed_files = []
    
    def process_files(self,file_name):
        outcomes, hourly_counts_elm, hourly_counts_hanley = process_csv_data(file_name)
        if outcomes is None:
            print(f"Skipping invalid file:{file_name}")
            return
    
    def run(self):
        None

#main Block
if __name__ == "__main__":
    while True:
        try:
            #Getting validate data input
            file_name = validate_date_input()
            if not file_name:
                print("Invalid date provided. Please try again.")
                continue #if the provided date is not existed, skip and promts for another date input

            outcomes, hourly_counts_elm, hourly_counts_hanley = process_csv_data(file_name)
            if outcomes is None: #If the outcomes are None, the file was not found or invalid
                continue

            #Display the outcomes and save to the text file
            display_outcomes(outcomes)
            save_results_to_file(outcomes)

            #Run the histogram App
            histogram_app = HistogramApp(hourly_counts_elm, hourly_counts_hanley, file_name)
            histogram_app.setup_window()
            histogram_app.add_legend()
            histogram_app.draw_histogram()

        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        #Ask user for another input
        repeat = validate_continue_input()
        if repeat == "N":
            print("Exiting the program!")#if user inputs "N" print("Exiting the program!")
            break #break and exit the file


