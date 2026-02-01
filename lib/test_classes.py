# lib/test_classes.py

from lib.classes.many_to_many import Band, Venue, Concert

# Helper function to get names from objects
def names_from_objects(obj_list):
    if obj_list is None:
        return None
    return [obj.name for obj in obj_list]

# Create some bands
band1 = Band("Coldplay", "London")
band2 = Band("Maroon 5", "Los Angeles")

# Create some venues
venue1 = Venue("Wembley", "London")
venue2 = Venue("Madison Square Garden", "New York")

# Create concerts
concert1 = Concert("2026-03-01", band1, venue1)
concert2 = Concert("2026-04-15", band1, venue2)
concert3 = Concert("2026-05-20", band2, venue2)

# Print Band info
for band in [band1, band2]:
    print(f"Band: {band.name} | Hometown: {band.hometown}")
    print(f"Band concerts: {[concert.date for concert in band.concerts]}")
    print(f"Band venues: {names_from_objects(band.venues)}\n")

# Print Venue info
for venue in [venue1, venue2]:
    print(f"Venue: {venue.name} | City: {venue.city}")
    print(f"Venue concerts: {[concert.date for concert in venue.concerts]}")
    print(f"Venue bands: {names_from_objects(venue.bands)}\n")

# Print Concert info
for concert in [concert1, concert2, concert3]:
    print(f"Concert Date: {concert.date} | Band: {concert.band.name} | Venue: {concert.venue.name}")
    print(f"Hometown show? {concert.hometown_show()}")
    print(f"Concert intro: {concert.introduction()}\n")

# All introductions per band
for band in [band1, band2]:
    print(f"All introductions for {band.name}: {band.all_introductions()}\n")