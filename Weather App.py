# Import all required functions from Tkinter
from tkinter import *
from tkinter import messagebox

# Import requests to fetch weather information from the API
import requests


# Function to fetch and display weather information
def tell_weather():

    # Replace this with your actual OpenWeatherMap API key
    api_key = "Your API key here"

    # API endpoint for current weather information
    base_url = "https://api.openweathermap.org/data/2.5/weather"

    # Get the city name entered by the user
    city_name = city_field.get().strip()

    # Check whether the city field is empty
    if not city_name:
        messagebox.showerror("Error", "Please enter a city name.")
        return

    # Parameters required by the weather API
    parameters = {
        "appid": api_key,
        "q": city_name,
        "units": "metric"
    }

    try:
        # Send a request to the weather API
        response = requests.get(
            base_url,
            params=parameters,
            timeout=10
        )

        # Convert API response into JSON format
        x = response.json()

        # Check whether the request was successful
        if response.status_code == 200:

            # Extract main weather information
            y = x["main"]

            # Get temperature in Celsius
            current_temperature = y["temp"]

            # Get atmospheric pressure
            current_pressure = y["pressure"]

            # Get humidity percentage
            current_humidity = y["humidity"]

            # Extract weather description
            z = x["weather"]
            weather_description = z[0]["description"]

            # Clear previous weather results
            temp_field.delete(0, END)
            atm_field.delete(0, END)
            humid_field.delete(0, END)
            desc_field.delete(0, END)

            # Display temperature
            temp_field.insert(
                0,
                str(current_temperature) + " °C"
            )

            # Display atmospheric pressure
            atm_field.insert(
                0,
                str(current_pressure) + " hPa"
            )

            # Display humidity
            humid_field.insert(
                0,
                str(current_humidity) + " %"
            )

            # Display weather description
            desc_field.insert(
                0,
                weather_description.capitalize()
            )

        # Handle invalid city names
        elif response.status_code == 404:

            messagebox.showerror(
                "Error",
                "City not found!\nPlease enter a valid city name."
            )

        # Handle invalid API keys
        elif response.status_code == 401:

            messagebox.showerror(
                "API Error",
                "Invalid API key. Please check your API key."
            )

        # Handle other API errors
        else:

            messagebox.showerror(
                "Error",
                x.get("message", "Unable to fetch weather data.")
            )

    # Handle internet connection errors
    except requests.exceptions.RequestException:

        messagebox.showerror(
            "Connection Error",
            "Unable to connect to the weather server."
        )

    # Handle unexpected or invalid API responses
    except (ValueError, KeyError, IndexError, TypeError):

        messagebox.showerror(
            "Error",
            "Unable to process weather information."
        )


# Function to clear all input and output fields
def clear_all():

    # Clear city name
    city_field.delete(0, END)

    # Clear temperature
    temp_field.delete(0, END)

    # Clear atmospheric pressure
    atm_field.delete(0, END)

    # Clear humidity
    humid_field.delete(0, END)

    # Clear weather description
    desc_field.delete(0, END)

    # Move cursor back to city input field
    city_field.focus_set()


# Main program
if __name__ == "__main__":

    # Create main Tkinter window
    root = Tk()

    # Set application title
    root.title("Weather Application")

    # Set background color
    root.configure(background="whitesmoke")

    # Set window dimensions
    root.geometry("450x350")

    # Prevent window from becoming too small
    root.minsize(450, 350)

    # Create application heading
    headlabel = Label(
        root,
        text="Weather GUI Application",
        fg="forestgreen",
        bg="snow",
        font=("Arial Black", 18, "bold"),
    )

    # Create labels
    label1 = Label(
        root,
        text="City Name:",
        fg="dodgerblue",
        bg="snow"
    )

    label2 = Label(
        root,
        text="Temperature:",
        fg="dodgerblue",
        bg="snow"
    )

    label3 = Label(
        root,
        text="Atmospheric Pressure:",
        fg="dodgerblue",
        bg="snow"
    )

    label4 = Label(
        root,
        text="Humidity:",
        fg="dodgerblue",
        bg="snow"
    )

    label5 = Label(
        root,
        text="Description:",
        fg="dodgerblue",
        bg="snow"
    )

    # Position heading
    headlabel.grid(
        row=0,
        column=0,
        columnspan=2,
        pady=15
    )
    
    # Position labels
    label1.grid(row=1, column=0, padx=10, pady=5, sticky="E")
    label2.grid(row=3, column=0, padx=10, pady=5, sticky="E")
    label3.grid(row=4, column=0, padx=10, pady=5, sticky="E")
    label4.grid(row=5, column=0, padx=10, pady=5, sticky="E")
    label5.grid(row=6, column=0, padx=10, pady=5, sticky="E")

    # Create entry fields
    city_field = Entry(root, width=30)
    temp_field = Entry(root, width=30)
    atm_field = Entry(root, width=30)
    humid_field = Entry(root, width=30)
    desc_field = Entry(root, width=30)

    # Position entry fields
    city_field.grid(row=1, column=1, padx=10, pady=5)
    temp_field.grid(row=3, column=1, padx=10, pady=5)
    atm_field.grid(row=4, column=1, padx=10, pady=5)
    humid_field.grid(row=5, column=1, padx=10, pady=5)
    desc_field.grid(row=6, column=1, padx=10, pady=5)

    # Create Submit button
    button1 = Button(
        root,
        text="Submit",
        bg="dodgerblue",
        fg="white",
        width=12,
        command=tell_weather
    )

    # Create Clear button
    button2 = Button(
        root,
        text="Clear",
        bg="dodgerblue",
        fg="white",
        width=12,
        command=clear_all
    )

    # Position buttons
    button1.grid(row=2, column=1, pady=10)
    button2.grid(row=7, column=1, pady=10)

    # Set focus on city field
    city_field.focus_set()

    # Start the GUI application
    root.mainloop()