from abc import ABC, abstractmethod

from flight import Flight


class CalendarEvent(ABC):
    @abstractmethod
    def flight_to_event(self, flight: Flight):
        raise NotImplementedError


class GoogleCalendarEvent(CalendarEvent):
    def flight_to_event(self, flight: Flight):
        text = f'{flight.airline_name}: {flight.departure_airport_iata} - {flight.arrival_airport_iata}'
        departure_time = flight.departure_time_utc.replace('-', '').replace(' ', 'T').replace(':', '').replace('Z', '00Z')
        arrival_time = flight.arrival_time_utc.replace('-', '').replace(' ', 'T').replace(':', '').replace('Z', '00Z')
        dates = f'{departure_time}/{arrival_time}'
        details = f'{flight.airline_name} ({flight.aircraft_model})+-+{flight.departure_airport_name}+to+{flight.arrival_airport_name}.'
        location = f'{flight.departure_airport_iata}+-+{flight.arrival_airport_iata}'

        return f'https://calendar.google.com/calendar/render?action=TEMPLATE&text={text}&dates={dates}&details={details}&location={location}'
