# lib/classes/many_to_many.py

class Band:
    def __init__(self, name, hometown):
        if not isinstance(name, str) or len(name.strip()) == 0:
            raise Exception("Band name must be a non-empty string")
        self._name = name.strip()

        if not isinstance(hometown, str) or len(hometown.strip()) == 0:
            raise Exception("Hometown must be a non-empty string")
        self._hometown = hometown.strip()

        self._concerts = []

    # Name property (read/write)
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise Exception("Band name must be a non-empty string")
        self._name = value.strip()

    # Hometown property (read-only)
    @property
    def hometown(self):
        return self._hometown

    # Concerts property
    @property
    def concerts(self):
        return self._concerts if self._concerts else []

    # Venues property
    @property
    def venues(self):
        unique_venues = list({concert.venue for concert in self._concerts})
        return unique_venues if unique_venues else []

    # Helper to add concert
    def add_concert(self, concert):
        self._concerts.append(concert)

    # Aggregate: play in a venue
    def play_in_venue(self, venue, date):
        concert = Concert(date, self, venue)
        self.add_concert(concert)
        venue.add_concert(concert)
        return concert

    # Aggregate: all introductions
    def all_introductions(self):
        if not self._concerts:
            return None
        return [concert.introduction() for concert in self._concerts]


class Venue:
    def __init__(self, name, city):
        if not isinstance(name, str) or len(name.strip()) == 0:
            raise Exception("Venue name must be a non-empty string")
        self._name = name.strip()

        if not isinstance(city, str) or len(city.strip()) == 0:
            raise Exception("City must be a non-empty string")
        self._city = city.strip()

        self._concerts = []

    # Name property (read/write)
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise Exception("Venue name must be a non-empty string")
        self._name = value.strip()

    # City property (read/write)
    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise Exception("City must be a non-empty string")
        self._city = value.strip()

    # Concerts property
    @property
    def concerts(self):
        return self._concerts if self._concerts else []

    # Bands property
    @property
    def bands(self):
        unique_bands = list({concert.band for concert in self._concerts})
        return unique_bands if unique_bands else []

    # Helper to add concert
    def add_concert(self, concert):
        self._concerts.append(concert)

    # Bonus: concert on a specific date
    def concert_on(self, date):
        for concert in self._concerts:
            if concert.date == date:
                return concert
        return None


class Concert:
    def __init__(self, date, band, venue):
        if not isinstance(date, str) or len(date.strip()) == 0:
            raise Exception("Concert date must be a non-empty string")
        if not isinstance(band, Band):
            raise Exception("Concert band must be a Band instance")
        if not isinstance(venue, Venue):
            raise Exception("Concert venue must be a Venue instance")

        self._date = date.strip()
        self._band = band
        self._venue = venue

        # register concert with band and venue
        band.add_concert(self)
        venue.add_concert(self)

    # Date property (read/write)
    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise Exception("Concert date must be a non-empty string")
        self._date = value.strip()

    # Band property (read/write)
    @property
    def band(self):
        return self._band

    @band.setter
    def band(self, value):
        if not isinstance(value, Band):
            raise Exception("Concert band must be a Band instance")
        self._band = value

    # Venue property (read/write)
    @property
    def venue(self):
        return self._venue

    @venue.setter
    def venue(self, value):
        if not isinstance(value, Venue):
            raise Exception("Concert venue must be a Venue instance")
        self._venue = value

    # Aggregate: hometown show?
    def hometown_show(self):
        return self._band.hometown == self._venue.city

    # Aggregate: concert introduction
    def introduction(self):
        return f"Hello {self._venue.city}!!!!! We are {self._band.name} and we're from {self._band.hometown}"