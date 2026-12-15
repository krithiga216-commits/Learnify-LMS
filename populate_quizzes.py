
from django.db import transaction
from academy.models import Course, Quiz, Question

# Each question: question, option A, option B, option C, option D, answer

quiz_data = {

"Android App Development": [
("Which language is officially supported for Android development?", "Kotlin", "PHP", "Ruby", "C", "A"),
("What is an Activity in Android?", "A database", "A single screen of an app", "A programming language", "A server", "B"),
("Which file declares app permissions?", "build.gradle", "MainActivity.java", "AndroidManifest.xml", "settings.xml", "C"),
("Which toolkit is used to build modern Android UI with Kotlin?", "Django", "React", "Flutter only", "Jetpack Compose", "D"),
("What is an APK?", "Android application package", "Android programming key", "App permission kit", "Application process kernel", "A"),
],

"Artificial Intelligence": [
("What is Artificial Intelligence?", "Storing files", "Machines performing tasks that require human-like intelligence", "Creating websites only", "Connecting printers", "B"),
("Which is an example of AI?", "A basic calculator", "A keyboard", "A voice assistant", "A USB cable", "C"),
("What does NLP stand for?", "Natural Language Processing", "Network Learning Program", "Numeric Logic Process", "Natural Link Protocol", "A"),
("Which field helps computers recognize objects in images?", "Web design", "Accounting", "Word processing", "Computer vision", "D"),
("What is a dataset?", "A programming language", "A collection of data", "A computer component", "An operating system", "B"),
],

"C Programming": [
("Who developed the C programming language?", "James Gosling", "Dennis Ritchie", "Guido van Rossum", "Bjarne Stroustrup", "B"),
("Which symbol ends most C statements?", ":", ";", ".", ",", "B"),
("Which function is the usual entry point of a C program?", "start()", "run()", "main()", "execute()", "C"),
("Which format specifier is used to print an integer?", "%f", "%c", "%s", "%d", "D"),
("Which header is commonly used for printf() and scanf()?", "stdio.h", "math.h", "string.h", "stdlib_only.h", "A"),
],

"C++ Programming": [
("C++ was developed by whom?", "Dennis Ritchie", "Bjarne Stroustrup", "James Gosling", "Guido van Rossum", "B"),
("Which feature allows a class to inherit another class?", "Looping", "Compilation", "Inheritance", "Iteration", "C"),
("Which operator is used with cout?", ">>", "==", "&&", "<<", "D"),
("What is a constructor?", "A special member function used to initialize objects", "A loop", "A data type", "A header file", "A"),
("Which keyword creates an object dynamically in C++?", "class", "new", "this", "void", "B"),
],

"Cloud Computing": [
("What is cloud computing?", "Using remote computing resources over a network", "Repairing hardware", "Writing offline documents only", "Creating cables", "A"),
("Which is an example of cloud storage?", "RAM", "CPU cache", "Google Drive", "A monitor", "C"),
("What does SaaS stand for?", "Storage as a System", "Software as a Service", "Security as a Server", "System and Software", "B"),
("Which cloud model provides virtual machines and storage?", "SaaS", "DaaS", "FaaS", "IaaS", "D"),
("What is scalability in cloud computing?", "Changing screen brightness", "Removing all backups", "Adjusting resources to meet demand", "Turning off the internet", "C"),
],

"Computer Networks": [
("What does LAN stand for?", "Local Area Network", "Large Access Node", "Linked Application Network", "Long Area Number", "A"),
("Which device forwards data between different networks?", "Keyboard", "Router", "Printer", "Scanner", "B"),
("Which protocol is commonly used to access websites securely?", "FTP", "HTTP", "HTTPS", "SMTP", "C"),
("What does IP stand for?", "Internet Program", "Internal Port", "Information Process", "Internet Protocol", "D"),
("Which topology connects devices to a central switch?", "Bus", "Star", "Ring", "Mesh", "B"),
],

"Cyber Security": [
("What is phishing?", "A type of monitor", "A programming language", "A fraudulent attempt to obtain sensitive information", "A backup method", "C"),
("What makes a password stronger?", "A mix of letters, numbers and symbols", "Using your name only", "Using 123456", "Using the same password everywhere", "A"),
("What is malware?", "A computer accessory", "Malicious software", "A web browser", "A database table", "B"),
("What does a firewall do?", "Creates presentations", "Edits images", "Increases screen size", "Filters network traffic based on rules", "D"),
("Why are software updates important?", "They always delete files", "They disable security", "They can fix bugs and security weaknesses", "They replace the operating system every time", "C"),
],

"Data Science": [
("What is the main purpose of data science?", "Extracting useful insights from data", "Designing keyboards", "Repairing computers", "Creating cables", "A"),
("Which language is widely used in data science?", "HTML", "Python", "CSS", "XML", "B"),
("What is data cleaning?", "Deleting every record", "Printing a report", "Identifying and correcting data issues", "Changing the computer name", "C"),
("Which chart is useful for showing proportions of a whole?", "Line chart", "Scatter plot", "Histogram", "Pie chart", "D"),
("What is an outlier?", "A database column", "A value unusually far from other observations", "A programming loop", "A chart title", "B"),
],

"Data Structures & Algorithms": [
("Which data structure follows FIFO?", "Stack", "Tree", "Queue", "Graph", "C"),
("Which data structure follows LIFO?", "Stack", "Queue", "Array", "Linked list", "A"),
("What is the time complexity of binary search on a sorted array?", "O(n)", "O(log n)", "O(n²)", "O(1) always", "B"),
("Which data structure stores items in key-value pairs?", "Stack", "Queue", "Array only", "Hash table", "D"),
("Which algorithm repeatedly divides a problem into smaller parts and combines results?", "Linear search", "Bubble sort", "Merge sort", "Selection sort", "C"),
],

"Django Web Development": [
("Django is a framework written in which language?", "Python", "Java", "C#", "PHP", "A"),
("Which command creates a new Django project?", "python manage.py startapp", "django-admin startproject", "python manage.py runserver", "pip install project", "B"),
("Which file commonly defines database models?", "views.py", "urls.py", "models.py", "admin.py", "C"),
("Which template tag loads static files?", "{% load static %}", "{% load media %}", "{% static load %}", "{% files static %}", "A"),
("Which command applies database migrations?", "python manage.py check", "python manage.py shell", "python manage.py createsuperuser", "python manage.py migrate", "D"),
],

"Excel for Beginners": [
("Which symbol starts a formula in Excel?", "#", "=", "@", "&", "B"),
("Which function adds a range of numbers?", "COUNT", "AVERAGE", "SUM", "MAX", "C"),
("What is a cell?", "The intersection of a row and column", "A complete worksheet", "A chart", "A workbook", "A"),
("Which function calculates the mean?", "SUM", "MIN", "COUNT", "AVERAGE", "D"),
("What does sorting do?", "Deletes all records", "Arranges data in a chosen order", "Changes font only", "Hides formulas permanently", "B"),
],

"Git & GitHub": [
("What is Git?", "A database", "A web browser", "A version control system", "An operating system", "C"),
("Which command creates a local Git repository?", "git init", "git push", "git pull", "git clone", "A"),
("Which command records staged changes?", "git status", "git add", "git branch", "git commit", "D"),
("What is GitHub?", "A programming language", "A platform for hosting and collaborating on Git repositories", "A database engine", "A text editor", "B"),
("Which command sends local commits to a remote repository?", "git log", "git diff", "git push", "git init", "C"),
],

"HTML & CSS": [
("What does HTML stand for?", "HyperText Markup Language", "HighText Machine Language", "Hyper Transfer Main Link", "Home Tool Markup Language", "A"),
("Which tag creates a hyperlink?", "<img>", "<a>", "<p>", "<div>", "B"),
("Which CSS property changes text colour?", "font-size", "background", "color", "margin", "C"),
("Which symbol selects a class in CSS?", "#", "*", ".", "$", "C"),
("Which HTML element creates an unordered list?", "<ol>", "<li>", "<dl>", "<ul>", "D"),
],

"Java Programming": [
("Java source code is compiled into what?", "Bytecode", "HTML", "Machine instructions for one specific CPU only", "CSS", "A"),
("Which keyword is used to create a class in Java?", "define", "class", "struct", "object", "B"),
("Which method is the common entry point of a Java application?", "start()", "run()", "main()", "init()", "C"),
("Which keyword is used to inherit a class in Java?", "implements", "inherits", "extends", "superclass", "C"),
("Which type stores true or false values?", "int", "char", "String", "boolean", "D"),
],

"JavaScript": [
("Which keyword declares a block-scoped variable that can be reassigned?", "let", "const", "static", "fixed", "A"),
("Which method selects an element by its ID?", "document.queryAll()", "document.getElementById()", "window.getID()", "getElement()", "B"),
("Which symbol is used for strict equality?", "=", "==", "===", "!=", "C"),
("What is an array used for?", "Styling a webpage", "Creating a server only", "Storing one character only", "Storing an ordered collection of values", "D"),
("Which function converts a JSON string into a JavaScript value?", "JSON.parse()", "JSON.stringify()", "JSON.convert()", "parse.JSON()", "A"),
],

"Machine Learning": [
("What is machine learning?", "A type of hardware", "A method that enables systems to learn patterns from data", "A web design language", "A computer network cable", "B"),
("Which learning type uses labelled training data?", "Unsupervised learning", "Reinforcement learning", "Supervised learning", "Random learning", "C"),
("What is a feature in a dataset?", "An input variable used by a model", "The final report design", "A computer screen", "A database password", "A"),
("What is overfitting?", "A model learning too little", "A model refusing all data", "A model using no parameters", "A model fitting training data too closely and generalizing poorly", "D"),
("Why is data split into training and test sets?", "To make files smaller", "To evaluate performance on unseen data", "To remove all features", "To avoid using algorithms", "B"),
],

"MySQL Database": [
("What is MySQL?", "A programming language", "A web browser", "A relational database management system", "An operating system", "C"),
("Which SQL command retrieves data?", "SELECT", "INSERT", "UPDATE", "DELETE", "A"),
("Which key uniquely identifies a row in a table?", "Foreign key", "Primary key", "Duplicate key", "Sort key", "B"),
("Which clause filters rows in a query?", "ORDER BY", "GROUP BY", "JOIN", "WHERE", "D"),
("Which command adds a new row to a table?", "CREATE", "ALTER", "INSERT", "DROP", "C"),
],

"Operating Systems": [
("What is the main role of an operating system?", "Manage computer hardware and software resources", "Create websites", "Design images", "Write emails", "A"),
("Which of these is an operating system?", "MySQL", "Linux", "Python", "HTML", "B"),
("What is a process?", "A file extension", "A hardware cable", "A program in execution", "A database table", "C"),
("Which component manages memory allocation?", "Text editor", "Web browser", "Compiler only", "Operating system", "D"),
("What is multitasking?", "Running only one program ever", "Running multiple tasks seemingly at the same time", "Deleting background tasks", "Formatting a disk", "B"),
],

"Power BI": [
("What is Power BI mainly used for?", "Video editing", "Game development", "Data visualization and business intelligence", "Operating system management", "C"),
("Which language is used for measures in Power BI?", "DAX", "HTML", "CSS", "Bash", "A"),
("What is a dashboard in Power BI?", "A database server", "A collection of visual tiles presenting key information", "A programming compiler", "A file system", "B"),
("Which view is used to create relationships between tables?", "Report view", "Reading view", "Mobile view", "Model view", "D"),
("What does Power Query help with?", "Editing videos", "Creating passwords", "Connecting to and transforming data", "Managing computer drivers", "C"),
],

"Python for Data Science": [
("Which Python library is commonly used for numerical arrays?", "NumPy", "Django", "Flask", "Pygame", "A"),
("Which library is widely used for tabular data analysis?", "Turtle", "Pandas", "Tkinter", "Requests", "B"),
("Which library is commonly used for plotting in Python?", "BeautifulSoup", "Django", "Matplotlib", "Pytest", "C"),
("What does a DataFrame represent in Pandas?", "A web page", "A single number", "A programming function", "A two-dimensional labelled data structure", "D"),
("Which function reads a CSV file in Pandas?", "pd.read_csv()", "pd.open_excel()", "pd.load_text()", "pd.csv_read()", "A"),
],

"React JS": [
("React is primarily used to build what?", "Database servers", "User interfaces", "Operating systems", "Network routers", "B"),
("What is a React component?", "A reusable part of a user interface", "A database table", "A CSS file only", "A network protocol", "A"),
("Which syntax is commonly used to describe UI in React?", "SQL", "XML only", "JSX", "Bash", "C"),
("Which React hook manages local component state?", "useRoute", "useFile", "usePage", "useState", "D"),
("What are props in React?", "Inputs passed from a parent component to a child", "Database passwords", "CSS selectors", "Browser extensions", "A"),
],

"Software Engineering": [
("What is software engineering?", "Only writing code", "A systematic approach to developing and maintaining software", "Repairing computer monitors", "Creating spreadsheets", "B"),
("What is the purpose of software testing?", "To make code longer", "To remove documentation", "To find defects and verify behaviour", "To replace design", "C"),
("Which model follows sequential development phases?", "Waterfall model", "Random model", "Ad hoc model", "Circular model", "A"),
("What is version control used for?", "Increasing screen resolution", "Creating databases only", "Sending emails", "Tracking changes to files over time", "D"),
("What is a software requirement?", "A computer brand", "A documented need or capability of a system", "A programming symbol", "A file extension", "B"),
],

"UI/UX Design": [
("What does UI stand for?", "User Interaction", "Universal Internet", "User Interface", "Unified Input", "C"),
("What does UX focus on?", "The overall user experience", "Only the logo", "Only the font", "The computer hardware", "A"),
("What is a wireframe?", "A final animated video", "A database query", "A programming language", "A basic layout showing structure and content", "D"),
("Why is contrast important in interface design?", "To increase file size", "To improve readability and visual distinction", "To hide navigation", "To remove all colours", "B"),
("What is a prototype?", "A final production database", "A network cable", "An early interactive model of a design", "A computer virus", "C"),
],

"Web Development": [
("What does the frontend of a website refer to?", "The part users interact with in their browser", "The database server only", "The power supply", "The network cable", "A"),
("Which language is commonly used to style web pages?", "Python", "CSS", "SQL", "C", "B"),
("What does HTTP stand for?", "High Transfer Text Program", "Hyper Tool Transfer Process", "HyperText Transfer Protocol", "Home Text Technical Protocol", "C"),
("What is a backend responsible for?", "Only page colours", "Only images", "Only animations", "Server-side logic and data processing", "D"),
("Which HTML tag represents the main heading?", "<h1>", "<head>", "<title>", "<meta>", "A"),
],

}

def normalize(value):
    return " ".join(value.strip().lower().split())

created_quizzes = 0
created_questions = 0
existing_questions = 0
missing_courses = []

with transaction.atomic():
    courses = {
        normalize(course.title): course
        for course in Course.objects.all()
    }

    for course_title, question_list in quiz_data.items():
        course = courses.get(normalize(course_title))

        if course is None:
            missing_courses.append(course_title)
            continue

        # Reuse the dedicated assessment quiz if it already exists.
        quiz = Quiz.objects.filter(
            course=course,
            title="Course Assessment"
        ).order_by("id").first()

        if quiz is None:
            quiz = Quiz.objects.create(
                course=course,
                title="Course Assessment",
                description="Five multiple-choice questions to test your understanding."
            )
            created_quizzes += 1

        for item in question_list:
            question_text, a, b, c, d, correct = item

            question, created = Question.objects.get_or_create(
                quiz=quiz,
                question_text=question_text,
                defaults={
                    "option_a": a,
                    "option_b": b,
                    "option_c": c,
                    "option_d": d,
                    "correct_option": correct,
                }
            )

            if created:
                created_questions += 1
            else:
                existing_questions += 1

print("\nQUIZ POPULATION COMPLETED")
print("New quizzes:", created_quizzes)
print("New questions:", created_questions)
print("Already existing questions:", existing_questions)
print("Courses not found:", missing_courses)

print("\nFINAL QUIZ SUMMARY:")
for course in Course.objects.all().order_by("title"):
    quiz = Quiz.objects.filter(
        course=course,
        title="Course Assessment"
    ).first()

    if quiz:
        print(
            course.title,
            "| Assessment questions:",
            quiz.questions.count()
        )
