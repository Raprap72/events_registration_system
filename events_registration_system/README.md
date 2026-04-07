# Events Registration System

A Flask-based web application for managing events, participants, and registrations with monitoring capabilities.

## Features

### 1. Events Management (4 points)
- Add event records
- Search and update event records
- Search and delete event records
- View all event records

### 2. Participants Management (4 points)
- Add participant records
- Search and update participant records
- Search and delete participant records
- View all participant records

### 3. Participant Registration (3 points)
- Register participants to events
- Automatic fee calculation with discount application
- View registration transactions (latest to oldest)

### 4. Events Registration Monitoring (9 points)
- Filter registrations by event name
- Display registration records with specified columns
- Aggregate functions:
  - Count() for number of records
  - Sum() for total registration fees paid
  - Custom calculation for total discount amounts

## Database Schema

### Events Table
- `evCode` (PK): Event Code
- `evName`: Event Name
- `evDate`: Event Date
- `evVenue`: Event Venue
- `evRFee`: Registration Fee

### Participants Table
- `partID` (PK): Participant ID
- `evCode` (FK): Event Code
- `partFName`: First Name
- `partLName`: Last Name
- `partDRate`: Discount Rate

### Registration Table
- `regCode` (PK): Registration Code
- `partID` (FK): Participant ID
- `regDate`: Registration Date
- `regPaid`: Registration Fee Paid
- `regPMode`: Payment Mode (Card/Cash)

## Installation

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up the database:
   - Create MySQL database named `events_registration_system`
   - Import the schema from `database/schema.sql`
   - Update database credentials in `app.py` if needed

4. Run the application:
   ```bash
   python app.py
   ```

5. Open your browser and navigate to `http://127.0.0.1:5000`

## Usage

1. Start by adding events through the Events Management module
2. Add participants and assign them to events
3. Register participants for events (fees are calculated automatically)
4. Use the Monitoring module to view registration analytics

## File Structure

```
events_registration_system/
|-- app.py                 # Main Flask application
|-- requirements.txt        # Python dependencies
|-- README.md              # This file
|-- database/
|   |-- schema.sql        # Database schema
|-- templates/
|   |-- index.html        # Home page
|   |-- events.html       # Events list
|   |-- add_event.html    # Add event form
|   |-- search_event.html # Search event
|   |-- update_event.html # Update event form
|   |-- participants.html # Participants list
|   |-- add_participant.html    # Add participant form
|   |-- search_participant.html # Search participant
|   |-- update_participant.html # Update participant form
|   |-- registrations.html # Registration transactions
|   |-- register_participant.html # Register participant
|   |-- monitoring.html   # Registration monitoring
|-- static/               # Static files (CSS, JS, images)
```

## Notes

- The application uses MySQL database
- Database connection settings are in `app.py`
- All CRUD operations are implemented as specified
- Fee calculation: `regPaid = evRFee - (evRFee * partDRate / 100)`
- Registration monitoring includes aggregate functions for analytics
