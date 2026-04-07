from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = 'events_registration_system_secret_key'

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '22722243',
    'database': 'events_registration_system'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL Database: {e}")
        return None

# Routes
@app.route('/')
def index():
    return render_template('index.html')

# EVENTS MANAGEMENT
@app.route('/events')
def events():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Events ORDER BY evDate")
        events = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('events.html', events=events)
    return render_template('events.html', events=[])

@app.route('/add_event', methods=['GET', 'POST'])
def add_event():
    if request.method == 'POST':
        ev_code = request.form['evCode']
        ev_name = request.form['evName']
        ev_date = request.form['evDate']
        ev_venue = request.form['evVenue']
        ev_rfee = request.form['evRFee']
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO Events (evCode, evName, evDate, evVenue, evRFee) VALUES (%s, %s, %s, %s, %s)",
                             (ev_code, ev_name, ev_date, ev_venue, ev_rfee))
                conn.commit()
            except Error as e:
                print(f'Error adding event: {e}')
            finally:
                cursor.close()
                conn.close()
        return redirect(url_for('events'))
    return render_template('add_event.html')

@app.route('/search_event', methods=['GET', 'POST'])
def search_event():
    event = None
    if request.method == 'POST':
        search_term = request.form['search_term']
        search_type = request.form['search_type']
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            if search_type == 'code':
                cursor.execute("SELECT * FROM Events WHERE evCode = %s", (search_term,))
            else:
                cursor.execute("SELECT * FROM Events WHERE evName LIKE %s", 
                             (f'%{search_term}%',))
            event = cursor.fetchone()
            cursor.close()
            conn.close()
    
    return render_template('search_event.html', event=event)

@app.route('/update_event/<int:ev_code>', methods=['GET', 'POST'])
def update_event(ev_code):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        
        if request.method == 'POST':
            ev_name = request.form['evName']
            ev_date = request.form['evDate']
            ev_venue = request.form['evVenue']
            ev_rfee = request.form['evRFee']
            
            cursor.execute("UPDATE Events SET evName = %s, evDate = %s, evVenue = %s, evRFee = %s WHERE evCode = %s",
                         (ev_name, ev_date, ev_venue, ev_rfee, ev_code))
            conn.commit()
            cursor.close()
            conn.close()
            return redirect(url_for('events'))
        else:
            cursor.execute("SELECT * FROM Events WHERE evCode = %s", (ev_code,))
            event = cursor.fetchone()
            cursor.close()
            conn.close()
            return render_template('update_event.html', event=event)
    
    return redirect(url_for('events'))

@app.route('/delete_event/<int:ev_code>')
def delete_event(ev_code):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM Events WHERE evCode = %s", (ev_code,))
            conn.commit()
        except Error as e:
            print(f'Error deleting event: {e}')
        finally:
            cursor.close()
            conn.close()
    return redirect(url_for('events'))

# PARTICIPANTS MANAGEMENT
@app.route('/participants')
def participants():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.*, e.evName 
            FROM Participants p 
            JOIN Events e ON p.evCode = e.evCode 
            ORDER BY p.partLName, p.partFName
        """)
        participants = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('participants.html', participants=participants)
    return render_template('participants.html', participants=[])

@app.route('/add_participant', methods=['GET', 'POST'])
def add_participant():
    if request.method == 'POST':
        part_id = request.form['partID']
        ev_code = request.form['evCode']
        part_fname = request.form['partFName']
        part_lname = request.form['partLName']
        part_drate = request.form['partDRate']
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO Participants (partID, evCode, partFName, partLName, partDRate) VALUES (%s, %s, %s, %s, %s)",
                             (part_id, ev_code, part_fname, part_lname, part_drate))
                conn.commit()
            except Error as e:
                print(f'Error adding participant: {e}')
            finally:
                cursor.close()
                conn.close()
        return redirect(url_for('participants'))
    
    # Get events for dropdown
    conn = get_db_connection()
    events = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT evCode, evName FROM Events ORDER BY evName")
        events = cursor.fetchall()
        cursor.close()
        conn.close()
    
    return render_template('add_participant.html', events=events)

@app.route('/search_participant', methods=['GET', 'POST'])
def search_participant():
    participant = None
    if request.method == 'POST':
        search_term = request.form['search_term']
        search_type = request.form['search_type']
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            if search_type == 'id':
                cursor.execute("""
                    SELECT p.*, e.evName 
                    FROM Participants p 
                    JOIN Events e ON p.evCode = e.evCode 
                    WHERE p.partID = %s
                """, (search_term,))
            else:
                cursor.execute("""
                    SELECT p.*, e.evName 
                    FROM Participants p 
                    JOIN Events e ON p.evCode = e.evCode 
                    WHERE p.partFName LIKE %s OR p.partLName LIKE %s
                """, (f'%{search_term}%', f'%{search_term}%'))
            participant = cursor.fetchone()
            cursor.close()
            conn.close()
    
    return render_template('search_participant.html', participant=participant)

@app.route('/update_participant/<int:part_id>', methods=['GET', 'POST'])
def update_participant(part_id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        
        if request.method == 'POST':
            ev_code = request.form['evCode']
            part_fname = request.form['partFName']
            part_lname = request.form['partLName']
            part_drate = request.form['partDRate']
            
            cursor.execute("UPDATE Participants SET evCode = %s, partFName = %s, partLName = %s, partDRate = %s WHERE partID = %s",
                         (ev_code, part_fname, part_lname, part_drate, part_id))
            conn.commit()
            cursor.close()
            conn.close()
            return redirect(url_for('participants'))
        else:
            cursor.execute("""
                SELECT p.*, e.evName 
                FROM Participants p 
                JOIN Events e ON p.evCode = e.evCode 
                WHERE p.partID = %s
            """, (part_id,))
            participant = cursor.fetchone()
            
            # Get events for dropdown
            cursor.execute("SELECT evCode, evName FROM Events ORDER BY evName")
            events = cursor.fetchall()
            
            cursor.close()
            conn.close()
            return render_template('update_participant.html', participant=participant, events=events)
    
    return redirect(url_for('participants'))

@app.route('/delete_participant/<int:part_id>')
def delete_participant(part_id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM Participants WHERE partID = %s", (part_id,))
            conn.commit()
        except Error as e:
            print(f'Error deleting participant: {e}')
        finally:
            cursor.close()
            conn.close()
    return redirect(url_for('participants'))

# PARTICIPANT REGISTRATION
@app.route('/registrations')
def registrations():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT r.*, p.partFName, p.partLName, e.evName 
            FROM Registration r 
            JOIN Participants p ON r.partID = p.partID 
            JOIN Events e ON p.evCode = e.evCode 
            ORDER BY r.regDate DESC
        """)
        registrations = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('registrations.html', registrations=registrations)
    return render_template('registrations.html', registrations=[])

@app.route('/register_participant', methods=['GET', 'POST'])
def register_participant():
    if request.method == 'POST':
        reg_code = request.form['regCode']
        part_id = request.form['partID']
        reg_date = request.form['regDate']
        reg_pmode = request.form['regPMode']
        
        # Calculate registration fee with discount
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT p.partDRate, e.evRFee 
                FROM Participants p 
                JOIN Events e ON p.evCode = e.evCode 
                WHERE p.partID = %s
            """, (part_id,))
            result = cursor.fetchone()
            
            if result:
                ev_rfee = result['evRFee']
                part_drate = result['partDRate']
                reg_paid = ev_rfee - (ev_rfee * part_drate / 100)
                
                cursor.execute("INSERT INTO Registration (regCode, partID, regDate, regPaid, regPMode) VALUES (%s, %s, %s, %s, %s)",
                             (reg_code, part_id, reg_date, reg_paid, reg_pmode))
                conn.commit()
            
            cursor.close()
            conn.close()
        return redirect(url_for('registrations'))
    
    # Get participants for dropdown
    conn = get_db_connection()
    participants = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.partID, p.partFName, p.partLName, e.evName 
            FROM Participants p 
            JOIN Events e ON p.evCode = e.evCode 
            ORDER BY p.partLName, p.partFName
        """)
        participants = cursor.fetchall()
        cursor.close()
        conn.close()
    
    return render_template('register_participant.html', participants=participants)

# EVENTS REGISTRATION MONITORING
@app.route('/monitoring')
def monitoring():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT DISTINCT evName FROM Events ORDER BY evName")
        events = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('monitoring.html', events=events, results=None)
    return render_template('monitoring.html', events=[], results=None)

@app.route('/monitoring_results', methods=['POST'])
def monitoring_results():
    ev_name = request.form['evName']
    conn = get_db_connection()
    results = None
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        
        # Get registration records for the selected event
        cursor.execute("""
            SELECT e.evName AS 'Event Name', 
                   CONCAT(p.partFName, ' ', p.partLName) AS 'Participant Full Name',
                   r.regDate AS 'Registration Date',
                   r.regPaid AS 'Registration Fee Paid'
            FROM Registration r 
            JOIN Participants p ON r.partID = p.partID 
            JOIN Events e ON p.evCode = e.evCode 
            WHERE e.evName = %s
            ORDER BY r.regDate DESC
        """, (ev_name,))
        
        records = cursor.fetchall()
        
        # Calculate aggregate functions
        cursor.execute("""
            SELECT COUNT(*) as record_count,
                   SUM(r.regPaid) as total_fees_paid
            FROM Registration r 
            JOIN Participants p ON r.partID = p.partID 
            JOIN Events e ON p.evCode = e.evCode 
            WHERE e.evName = %s
        """, (ev_name,))
        
        aggregates = cursor.fetchone()
        
        # Calculate total discount amount
        cursor.execute("""
            SELECT SUM(e.evRFee * p.partDRate / 100) as total_discount
            FROM Registration r 
            JOIN Participants p ON r.partID = p.partID 
            JOIN Events e ON p.evCode = e.evCode 
            WHERE e.evName = %s
        """, (ev_name,))
        
        discount_result = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        results = {
            'records': records,
            'count': aggregates['record_count'] if aggregates else 0,
            'total_fees': aggregates['total_fees_paid'] if aggregates else 0,
            'total_discount': discount_result['total_discount'] if discount_result else 0
        }
    
    # Get events for dropdown
    conn = get_db_connection()
    events = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT DISTINCT evName FROM Events ORDER BY evName")
        events = cursor.fetchall()
        cursor.close()
        conn.close()
    
    return render_template('monitoring.html', events=events, results=results, selected_event=ev_name)

if __name__ == '__main__':
    app.run(debug=True)
