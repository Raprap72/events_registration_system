-- Events Registration System Database Schema

-- Events Table
CREATE TABLE Events (
    evCode INT PRIMARY KEY,
    evName VARCHAR(255) NOT NULL,
    evDate DATE NOT NULL,
    evVenue VARCHAR(255) NOT NULL,
    evRFee DECIMAL(10,2) NOT NULL
);

-- Participants Table
CREATE TABLE Participants (
    partID INT PRIMARY KEY,
    evCode INT NOT NULL,
    partFName VARCHAR(255) NOT NULL,
    partLName VARCHAR(255) NOT NULL,
    partDRate DECIMAL(5,2) NOT NULL,
    FOREIGN KEY (evCode) REFERENCES Events(evCode)
);

-- Registration Table
CREATE TABLE Registration (
    regCode INT PRIMARY KEY,
    partID INT NOT NULL,
    regDate DATE NOT NULL,
    regPaid DECIMAL(10,2) NOT NULL,
    regPMode VARCHAR(50) NOT NULL CHECK (regPMode IN ('Card', 'Cash')),
    FOREIGN KEY (partID) REFERENCES Participants(partID)
);

-- Sample Data (Optional - for testing)
-- INSERT INTO Events (evCode, evName, evDate, evVenue, evRFee) VALUES
-- (1, 'Tech Conference 2024', '2024-06-15', 'Convention Center', 299.99),
-- (2, 'Business Summit', '2024-07-20', 'Grand Hotel', 499.99),
-- (3, 'AI Workshop', '2024-08-10', 'Tech Hub', 199.99);

-- INSERT INTO Participants (partID, evCode, partFName, partLName, partDRate) VALUES
-- (1, 1, 'John', 'Doe', 10.00),
-- (2, 1, 'Jane', 'Smith', 15.00),
-- (3, 2, 'Mike', 'Johnson', 0.00);

-- INSERT INTO Registration (regCode, partID, regDate, regPaid, regPMode) VALUES
-- (1, 1, '2024-05-01', 269.99, 'Card'),
-- (2, 2, '2024-05-02', 254.99, 'Cash'),
-- (3, 3, '2024-06-01', 499.99, 'Card');
