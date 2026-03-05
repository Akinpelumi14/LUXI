
import requests

def getCountries():
    

    url = "https://country-state-city-search-rest-api.p.rapidapi.com/allcountries"

    headers = {
	"x-rapidapi-key": "7e140ea52emsh77bfc7145d22b90p17ab60jsnded386dab325",
	"x-rapidapi-host": "country-state-city-search-rest-api.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers)

    
    
    countries = [(country['isoCode'], country['name'] ) for country in response.json()]
    
    return countries
getCountries()