# miniature project
a python project
Student Grade Assessment System
A simple Object-Oriented Python application for managing student grades, calculating averages, determining pass/fail status, and saving records to CSV files. This project was developed as part of the Computer Programming 2 course, demonstrating core OOP concepts and SOLID design principles.
📌 Project Overview
In educational settings, manually computing and tracking grades is time-consuming and error-prone. This system automates the entire workflow:

    Input student details and scores
    Calculate average grades instantly
    Determine pass/fail status based on a 75% passing mark
    Store and retrieve data from CSV files for persistence

It is designed to be simple, maintainable, and extendable — following professional software design practices.
🚀 Features

    Input Student Data: Enter student ID, name, and up to 3 scores (with validation: 0–100 only)
    Grade Calculation: Automatic average computation and status determination
    Data Persistence: Save all records to a CSV file; load data on demand
    View Records: Display all stored results in a clean, formatted table
    -Error Handling: Handles invalid inputs and missing files gracefully
    Modular Design: Built with separate classes for data, logic, and file handling

🧱 Design & Architecture
This project strictly follows SOLID Principles for clean, maintainable code:
1. Single Responsibility Principle

    Student: Manages only student data and score operations
    GradeProcessor: Handles only calculation logic
    CSVHandler: Exclusively manages reading/writing to files

2. Open/Closed Principle

    Core classes are stable; new features (e.g., weighted grades, letter grades) can be added via subclasses without modifying existing code

3. Liskov Substitution Principle

    GradeProcessor serves as a base class; any subclass can replace it without breaking functionality

4. Interface Segregation Principle

    Functionalities are split into small, focused interfaces to avoid unnecessary dependencies

5. Dependency Inversion Principle

    High-level logic depends on abstractions, not concrete implementations — making it easy to swap storage or calculation methods

Class Diagram
plaintext

+-------------------+        +-------------------+
|     Student       |        |   CSVHandler      |
+-------------------+        +-------------------+
| - studentID: str  |        | - filename: str   |
| - name: str       |        +-------------------+
| - scores: list    |        | + readData(): list|
+-------------------+        | + writeData(): bool|
| + addScore()      |        +-------------------+
| + getDetails()    |
+-------------------+
        ▲
        |
+-------------------+
| GradeProcessor    |
+-------------------+
| + computeAverage()|
| + computeStatus()  |
+-------------------+

🛠️ Technologies Used

    Language: Python 3.x
    Modules: csv (built-in, no external dependencies)
    Paradigm: Object-Oriented Programming (OOP)

📥 Installation & Usage
Prerequisites

    Python 3.6 or higher installed

Steps

    Clone the repository:

bash

git clone https://github.com/your-username/student-grade-assessment.git
cd student-grade-assessment

    Run the program:

bash

python grade_system.py

    Follow the menu options:

plaintext

==============================
STUDENT GRADE ASSESSMENT SYSTEM
==============================
1. Input Student Scores
2. Compute & Save Grades
3. Display All Results
4. Exit
Enter your choice: _

📂 File Structure
plaintext

📦student-grade-assessment
 ┣ 📜grade_system.py      # Main source code
 ┣ 📜student_grades.csv   # Auto-created data file
 ┣ 📜README.md            # This file
 ┗ 📜documentation.pdf    # Full project report (optional)

✅ Testing
The system was thoroughly tested using:

    Unit Testing: Validated individual methods (add_score, compute_average, etc.)
    Integration Testing: Verified interaction between all modules
    System Testing: Tested full workflow end-to-end
    User Acceptance Testing: Feedback-based improvements for usability

All test cases passed — see full test summary in the documentation.
📸 Sample Output
Input
plaintext

--- INPUT STUDENT SCORES ---
Student ID: 2023-01045
Full Name: Maria Santos
Enter score 1: 88
Enter score 2: 92
Enter score 3: 85
Scores saved successfully!

Result
plaintext

===============================
STUDENT RECORDS
===============================
ID          | Name           | Average | Status
------------|----------------|---------|--------
2023-01045  | Maria Santos   | 88.33   | PASSED

👩‍💻 Authors

    Jennica Ebuenga
    Cherry Dayto
    Rochelle-Ann Gregorio

Computer Programming 2 Students
📄 License
This project is for educational purposes. Feel free to use, modify, and distribute with credit.
📚 References

    Martin, R. C. (2000). Design Principles and Design Patterns
    Python Software Foundation. Python 3.12 Documentation — csv module
    Ambler, S. W. (2005). The Object Primer: Agile Model-Driven Development with UML 2.0
