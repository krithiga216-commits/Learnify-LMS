
from django.db import transaction
from academy.models import Course, CodingAssessment


# Format:
# (title, problem statement, sample input, sample output)

coding_data = {

"Android App Development": [
("Temperature Converter", "Create a program that converts Celsius to Fahrenheit. Formula: F = (C * 9/5) + 32.", "25", "77"),
("Even or Odd Checker", "Read an integer and determine whether it is even or odd.", "8", "Even"),
("Simple Interest Calculator", "Calculate simple interest using P * R * T / 100.", "1000 5 2", "100"),
("Largest of Three Numbers", "Read three integers and print the largest.", "12 45 23", "45"),
("Factorial Calculator", "Calculate the factorial of a non-negative integer.", "5", "120"),
],

"Artificial Intelligence": [
("Rule Based Chatbot", "Create a simple chatbot that responds to greetings. Print Hello when the input is hello, otherwise print I do not understand.", "hello", "Hello"),
("Sentiment Classification", "Classify a sentence as Positive if it contains the word happy, otherwise classify it as Neutral.", "I am happy today", "Positive"),
("Image Pixel Average", "Read three pixel intensity values and calculate their average.", "100 150 200", "150"),
("Prediction Threshold", "Read a confidence score. Print Positive if it is at least 0.5, otherwise print Negative.", "0.8", "Positive"),
("Pattern Recognition", "Read an integer and classify it as Small when below 10, Medium from 10 to 50, and Large above 50.", "25", "Medium"),
],

"C Programming": [
("Sum of Two Numbers", "Read two integers and print their sum.", "12 8", "20"),
("Prime Number Checker", "Check whether a given integer greater than 1 is prime.", "7", "Prime"),
("Reverse a Number", "Read an integer and print its digits in reverse order.", "1234", "4321"),
("Fibonacci Series", "Print the first N terms of the Fibonacci sequence, starting with 0 and 1.", "6", "0 1 1 2 3 5"),
("Array Maximum", "Read N integers and print the largest element.", "5 4 9 2 8 1", "9"),
],

"C++ Programming": [
("Palindrome Checker", "Read a word and determine whether it reads the same forward and backward.", "madam", "Palindrome"),
("Sort an Array", "Read N integers and print them in ascending order.", "5 5 2 8 1 4", "1 2 4 5 8"),
("GCD Calculator", "Find the greatest common divisor of two positive integers.", "24 36", "12"),
("Count Vowels", "Count the vowels in a given word. Treat uppercase and lowercase vowels equally.", "education", "5"),
("Matrix Addition", "Read two 2 by 2 matrices and print their sum.", "1 2 3 4 5 6 7 8", "6 8 10 12"),
],

"Cloud Computing": [
("Storage Calculator", "Calculate the total storage used by three files, given their sizes in MB.", "100 250 150", "500 MB"),
("Resource Scaling", "Read the current number of servers and an additional number required. Print the total.", "4 3", "7"),
("Cloud Cost Calculator", "Calculate the cost of cloud usage from hours and hourly rate.", "10 5", "50"),
("Availability Checker", "Read uptime and downtime in hours. Calculate availability percentage.", "99 1", "99%"),
("Backup Size", "Calculate the total size of N backup files given their sizes in GB.", "3 2 4 6", "12 GB"),
],

"Computer Networks": [
("IP Address Validator", "Read four integers representing IPv4 octets. Print Valid if each is between 0 and 255, inclusive.", "192 168 1 10", "Valid"),
("Data Transfer Time", "Calculate transfer time in seconds using file size in MB and speed in MB per second.", "100 10", "10"),
("Subnet Host Count", "Given a prefix length from 1 to 30, calculate the number of usable IPv4 hosts using 2^(32-prefix)-2.", "24", "254"),
("Packet Counter", "Read the total number of packets sent and received. Print their sum.", "120 115", "235"),
("Port Classifier", "Read a port number. Print Well-known for 0-1023, Registered for 1024-49151, otherwise Dynamic for 49152-65535.", "80", "Well-known"),
],

"Cyber Security": [
("Password Length Checker", "Read a password and print Strong Length if it has at least 8 characters, otherwise Weak Length.", "securepass", "Strong Length"),
("Login Attempt Counter", "Read the number of failed login attempts. Print Locked if it is 3 or more, otherwise Active.", "3", "Locked"),
("Access Control", "Read a user's role. Print Granted only for admin, otherwise Denied.", "admin", "Granted"),
("Suspicious Port Checker", "Read a port number. Print Review if it is 23 or 3389, otherwise Normal.", "23", "Review"),
("Hash Comparison", "Read two hash strings and print Match if they are identical, otherwise Mismatch.", "abc123 abc123", "Match"),
],

"Data Science": [
("Calculate Mean", "Read N numbers and calculate their arithmetic mean.", "4 10 20 30 40", "25"),
("Find Median", "Read N integers, sort them, and print the median. For an even count, average the two middle values.", "5 1 3 2 4 5", "3"),
("Find Minimum and Maximum", "Read N integers and print the minimum and maximum.", "5 8 2 9 1 6", "1 9"),
("Count Above Average", "Read N numbers and count how many are strictly greater than their mean.", "4 10 20 30 40", "2"),
("Normalize a Value", "Given x, minimum and maximum, calculate (x-min)/(max-min). Assume max is greater than min.", "15 10 20", "0.5"),
],

"Data Structures & Algorithms": [
("Stack Operations", "Simulate a stack. Read N values to push, then print the top value.", "4 10 20 30 40", "40"),
("Queue Front", "Read N integers representing a queue and print the front element.", "4 5 8 2 9", "5"),
("Linear Search", "Read N integers and a target. Print the zero-based index of the first match, or -1.", "5 4 8 2 9 8", "1"),
("Binary Search", "Read a sorted array and a target. Print its zero-based index, or -1 if absent.", "5 1 3 5 7 9 7", "3"),
("Bubble Sort", "Sort N integers in ascending order using bubble sort.", "5 5 1 4 2 8", "1 2 4 5 8"),
],

"Django Web Development": [
("Slug Generator", "Read a title and convert it to a simple lowercase slug by replacing spaces with hyphens.", "Learn Django Basics", "learn-django-basics"),
("Word Counter", "Read a sentence and count its words separated by spaces.", "Django makes web development easier", "5"),
("Form Validation", "Read a username. Print Valid if its length is at least 5, otherwise Invalid.", "student01", "Valid"),
("URL Parameter", "Read a page number. Print Next Page if it is greater than 1, otherwise First Page.", "3", "Next Page"),
("Student Record", "Read a student's name and mark. Print Pass if the mark is at least 40, otherwise Fail.", "Anu 75", "Anu Pass"),
],

"Excel for Beginners": [
("Total Marks", "Read five subject marks and print their total.", "80 75 90 85 70", "400"),
("Average Marks", "Read three marks and calculate their average.", "60 70 80", "70"),
("Grade Calculator", "Read a mark from 0 to 100. Print A for 90+, B for 75-89, C for 50-74, otherwise F.", "82", "B"),
("Sales Total", "Read the sales amounts for four days and calculate the total.", "100 200 150 250", "700"),
("Highest Sales", "Read N daily sales amounts and print the highest.", "4 120 250 180 90", "250"),
],

"Git & GitHub": [
("Commit Counter", "Read the number of commits made by three contributors and print the total.", "4 5 6", "15"),
("Branch Name Validator", "Read a branch name. Print Valid if it contains only letters, digits, hyphens or underscores.", "feature-login", "Valid"),
("File Extension Checker", "Read a filename and print its extension without the dot.", "index.html", "html"),
("Change Summary", "Read added and deleted line counts and print the net change.", "50 20", "30"),
("Repository Status", "Read the number of modified, added and deleted files and print the total.", "2 3 1", "6"),
],

"HTML & CSS": [
("HTML Tag Counter", "Read a sequence of HTML tags separated by spaces and count the number of tags.", "<p> <h1> <div>", "3"),
("CSS Pixel Converter", "Convert a pixel value to rem using a base size of 16 pixels.", "32", "2"),
("Hex Colour Checker", "Read a hexadecimal colour code without #. Print Valid if it has exactly 6 hexadecimal characters.", "A1B2C3", "Valid"),
("Responsive Width", "Read viewport width. Print Mobile below 768, Tablet from 768 to 1023, otherwise Desktop.", "900", "Tablet"),
("Character Counter", "Read a text string and print its character count, excluding spaces.", "Hello World", "10"),
],

"Java Programming": [
("Armstrong Number", "Check whether a three-digit number equals the sum of the cubes of its digits.", "153", "Armstrong"),
("Factorial Using Loop", "Calculate the factorial of a non-negative integer using iteration.", "6", "720"),
("Character Frequency", "Read a word and a character. Count how many times that character occurs.", "banana a", "3"),
("Student Grade", "Read a mark. Print Pass if it is 40 or above, otherwise Fail.", "35", "Fail"),
("Multiplication Table", "Read an integer and print its multiplication table from 1 to 5.", "3", "3 6 9 12 15"),
],

"JavaScript": [
("Array Sum", "Read N numbers and calculate their sum.", "4 2 4 6 8", "20"),
("String Reversal", "Read a string and print it in reverse order.", "hello", "olleh"),
("Object Property Counter", "Read N key-value pairs and print the number of pairs.", "3 name Anu age 20 city Erode", "3"),
("Remove Duplicates", "Read N integers and print unique values in their original order.", "6 1 2 1 3 2 4", "1 2 3 4"),
("Positive Number Filter", "Read N integers and count how many are positive.", "5 -2 3 0 5 -1", "2"),
],

"Machine Learning": [
("Prediction Error", "Read actual and predicted numeric values. Print the absolute error.", "100 92", "8"),
("Classification Accuracy", "Read total predictions and correct predictions. Print accuracy percentage.", "100 85", "85%"),
("Feature Scaling", "Calculate min-max scaling using (x-min)/(max-min). Assume max is greater than min.", "30 10 50", "0.5"),
("Binary Classifier", "Read a probability. Print Class 1 if it is at least 0.5, otherwise Class 0.", "0.72", "Class 1"),
("Mean Squared Error", "Read N actual values followed by N predicted values. Calculate the average squared error.", "2 1 2 3 2 2 4", "0.6667"),
],

"MySQL Database": [
("Student Table Query", "Given a list of student marks, calculate the number of students who scored at least 50.", "5 40 60 75 30 90", "3"),
("Duplicate Detector", "Read N integers and print Duplicate if any value occurs more than once, otherwise Unique.", "5 1 2 3 2 5", "Duplicate"),
("Database ID Generator", "Read the current maximum ID and print the next ID.", "105", "106"),
("Salary Average", "Read N employee salaries and calculate their average.", "3 20000 30000 40000", "30000"),
("Record Filter", "Read N marks and a threshold. Count marks greater than or equal to the threshold.", "5 45 60 80 35 70 60", "3"),
],

"Operating Systems": [
("Process Priority", "Read a process priority number. Print High for 1-3, Medium for 4-6, otherwise Low.", "2", "High"),
("CPU Burst Total", "Read N process burst times and calculate their total.", "4 5 3 8 2", "18"),
("Round Robin Turns", "Read the number of processes and time quantum. Calculate total time allocated for one complete round.", "4 3", "12"),
("Memory Usage", "Read total memory and used memory. Print remaining memory.", "16 10", "6"),
("File Permission", "Read a permission value. Print Readable if it contains the character r, otherwise Not Readable.", "rw", "Readable"),
],

"Power BI": [
("KPI Total", "Read three KPI values and calculate their total.", "120 150 130", "400"),
("Sales Growth", "Read previous and current sales. Calculate percentage growth.", "100 120", "20%"),
("Category Count", "Read N category names and count how many entries are present.", "4 A B A C", "4"),
("Target Achievement", "Read actual sales and target sales. Print Achieved if actual is at least target, otherwise Not Achieved.", "120 100", "Achieved"),
("Average Revenue", "Read N revenue values and calculate their average.", "4 100 200 300 400", "250"),
],

"Python for Data Science": [
("Pandas Style Mean", "Read N numeric values and calculate their mean.", "5 10 20 30 40 50", "30"),
("List Unique Values", "Read N integers and print unique values in their original order.", "6 2 3 2 4 3 5", "2 3 4 5"),
("Missing Value Counter", "Read N values where -1 represents a missing value. Count missing values.", "5 10 -1 20 -1 30", "2"),
("Data Range", "Read N numeric values and print maximum minus minimum.", "5 10 25 15 40 20", "30"),
("Column Sum", "Read a matrix with R rows and C columns and print the sum of all values.", "2 3 1 2 3 4 5 6", "21"),
],

"React JS": [
("Component Counter", "Read the number of components in three sections and calculate the total.", "3 4 5", "12"),
("Props Validator", "Read a name. Print Valid if it is not empty, otherwise Invalid.", "Learnify", "Valid"),
("State Update", "Read an initial counter and an increment value. Print the updated counter.", "5 3", "8"),
("List Key Checker", "Read N identifiers and print Unique if all identifiers are different, otherwise Duplicate.", "4 10 20 30 40", "Unique"),
("Conditional Rendering", "Read a boolean value as true or false. Print Visible for true and Hidden for false.", "true", "Visible"),
],

"Software Engineering": [
("Sprint Story Points", "Read N story point values and calculate the total.", "4 3 5 2 8", "18"),
("Defect Density", "Read defects and thousands of lines of code. Calculate defects per thousand lines.", "12 4", "3"),
("Test Pass Rate", "Read passed and failed test counts. Calculate pass percentage.", "80 20", "80%"),
("Project Duration", "Read the durations of four project phases and calculate total duration.", "3 5 4 2", "14"),
("Requirement Identifier", "Read a requirement number and print its identifier in the format REQ-number.", "25", "REQ-25"),
],

"UI/UX Design": [
("Contrast Category", "Read a contrast ratio. Print Good if it is at least 4.5, otherwise Review.", "5.2", "Good"),
("Layout Column Calculator", "Read viewport width. Print 1 column below 600, 2 columns from 600 to 999, otherwise 3 columns.", "800", "2"),
("Design Token Converter", "Read a spacing value in pixels and convert it to rem using 16 pixels as the base.", "24", "1.5"),
("Feedback Counter", "Read positive and negative feedback counts and print the total.", "18 7", "25"),
("Accessibility Font Size", "Read a font size. Print Acceptable if it is at least 16 pixels, otherwise Increase.", "18", "Acceptable"),
],

"Web Development": [
("URL Path Extractor", "Read a URL path and print the final path segment after the last slash.", "/courses/python", "python"),
("HTTP Status Checker", "Read an HTTP status code. Print Success for 200-299, Redirect for 300-399, Client Error for 400-499, otherwise Server Error.", "404", "Client Error"),
("Form Field Validator", "Read a name and email. Print Valid if neither field is empty, otherwise Invalid.", "Anu anu@example.com", "Valid"),
("Word Frequency", "Read a sentence and a word. Count how many times the word occurs, ignoring case.", "web development web", "2"),
("Pagination Calculator", "Read total records and page size. Calculate the number of pages, rounding up.", "45 10", "5"),
],

}


def normalize(value):
    return " ".join(value.strip().lower().split())


created = 0
existing = 0
missing_courses = []

with transaction.atomic():

    course_lookup = {
        normalize(course.title): course
        for course in Course.objects.all()
    }

    for course_title, challenges in coding_data.items():

        course = course_lookup.get(normalize(course_title))

        if course is None:
            missing_courses.append(course_title)
            continue

        for index, item in enumerate(challenges, start=1):

            title, statement, sample_input, sample_output = item

            assessment_title = f"Coding Challenge {index}: {title}"

            assessment, was_created = CodingAssessment.objects.get_or_create(
                course=course,
                title=assessment_title,
                defaults={
                    "problem_statement": statement,
                    "input_description": (
                        "Read the input values from standard input. "
                        "Follow the sample input format."
                    ),
                    "output_description": (
                        "Print the required result to standard output. "
                        "Follow the sample output format."
                    ),
                    "test_cases": [
                        {
                            "input": sample_input,
                            "output": sample_output
                        }
                    ],
                    "max_score": 100,
                }
            )

            if was_created:
                created += 1
            else:
                existing += 1


print("\nCODING ASSESSMENT POPULATION COMPLETED")
print("New assessments:", created)
print("Already existing assessments:", existing)
print("Courses not found:", missing_courses)

print("\nFINAL CODING ASSESSMENT SUMMARY:")

for course in Course.objects.all().order_by("title"):

    if normalize(course.title) == normalize("Python Programming"):
        print(course.title, "| Excluded as requested")
        continue

    assessments = course.coding_assessments.count()

    print(
        course.title,
        "| Assessments:",
        assessments
    )
