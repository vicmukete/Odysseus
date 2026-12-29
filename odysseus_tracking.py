from datetime import timedelta
import geocoder
import leafmap.foliumap as leafmap

'''
GUI - refer to openfreemap
'''

map = leafmap.Map(style="https://tiles.openfreemap.org/styles/fiord",
                   center=[0, 0], 
                   zoom=5)

location = geocoder.ip('me')


def current_location():
    curr_latlong = location.latlng
    curr_lo = location.city, location.state #tuple
    curr_lo = " ".join(curr_lo) #now string
    print(f"{curr_lo.upper()} | Latitude, Longitude: {curr_latlong} \n")

def request_location(city):
    d_location = geocoder.arcgis(city)
    if d_location.ok:
        latlng = lat, lng = d_location.latlng
        print(f"City: {city.upper()} | Latitude, Longitude: {latlng} \n")


if __name__ == "__main__":
    ans1 = input("Do you want to use current location? (yes/no): ").strip().lower()
    
    if ans1 == "yes":
        current_location()
    elif ans1 == "no":
        ans2 = input("Enter a desired location (Ex: {Paris, France}, {Richmond, VA}): ")
        request_location(ans2)
    else:
        print("Invalide input or location not found")
        

